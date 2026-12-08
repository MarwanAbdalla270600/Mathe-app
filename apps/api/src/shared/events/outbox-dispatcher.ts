import { type Database, outbox } from '@mmp/db';
import { and, asc, inArray, isNull, sql } from 'drizzle-orm';
import type { Logger } from '../logging/logger.js';

export interface PublishedEvent {
  readonly eventId: string;
  readonly type: string;
  readonly aggregateId: string;
  readonly payload: unknown;
  readonly occurredAt: Date;
}

/** Konsument eines Event-Typs. Muss idempotent sein (At-least-once, ADR-0010). */
export interface EventConsumer {
  readonly name: string;
  readonly types: readonly string[];
  handle(event: PublishedEvent): Promise<void>;
}

const pgCode = (e: unknown): string | undefined => {
  const err = e as { code?: string; cause?: { code?: string } } | null;
  return err?.code ?? err?.cause?.code;
};
/** Fremdschlüsselverletzung = Bezug gelöscht; Wiederholen hilft nicht. */
const isPermanent = (e: unknown) => pgCode(e) === '23503';

/**
 * Verteilt Outbox-Einträge an die Konsumenten. `FOR UPDATE SKIP LOCKED` erlaubt mehrere
 * API-/Worker-Instanzen ohne Doppelverarbeitung derselben Zeilen.
 */
export const createOutboxDispatcher = (
  db: Database,
  consumers: readonly EventConsumer[],
  logger: Logger,
) => {
  const dispatchOnce = async (batchSize = 50): Promise<number> =>
    db.transaction(async (tx) => {
      const rows = await tx
        .select()
        .from(outbox)
        .where(isNull(outbox.publishedAt))
        .orderBy(asc(outbox.position))
        .limit(batchSize)
        .for('update', { skipLocked: true });
      const done: number[] = [];
      for (const row of rows) {
        const event: PublishedEvent = {
          eventId: row.eventId,
          type: row.type,
          aggregateId: row.aggregateId,
          payload: row.payload,
          occurredAt: row.occurredAt,
        };
        try {
          for (const c of consumers) if (c.types.includes(row.type)) await c.handle(event);
          done.push(row.position);
        } catch (error) {
          if (isPermanent(error)) {
            // z. B. Konto inzwischen gelöscht (DSGVO) → Event verwerfen statt endlos zu wiederholen
            logger.warn(
              { eventId: row.eventId, type: row.type },
              'Event verworfen (Bezug existiert nicht mehr)',
            );
            done.push(row.position);
            continue;
          }
          logger.error(
            { err: error, eventId: row.eventId, type: row.type },
            'Event-Verarbeitung fehlgeschlagen – neuer Versuch folgt',
          );
          break; // Reihenfolge pro Person wahren: beim nächsten Durchlauf erneut
        }
      }
      if (done.length)
        await tx
          .update(outbox)
          .set({ publishedAt: sql`now()` })
          .where(and(inArray(outbox.position, done)));
      return done.length;
    });

  let timer: ReturnType<typeof setTimeout> | null = null;
  let stopped = false;
  const loop = async () => {
    if (stopped) return;
    let processed = 0;
    try {
      processed = await dispatchOnce();
    } catch (error) {
      logger.error({ err: error }, 'Outbox-Dispatcher-Fehler');
    }
    timer = setTimeout(() => void loop(), processed > 0 ? 50 : 1000);
  };

  return {
    dispatchOnce,
    start() {
      stopped = false;
      void loop();
    },
    stop() {
      stopped = true;
      if (timer) clearTimeout(timer);
    },
  };
};
