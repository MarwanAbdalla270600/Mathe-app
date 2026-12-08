import { sql } from 'drizzle-orm';
import { bigserial, index, jsonb, pgSchema, text, timestamp, uuid } from 'drizzle-orm/pg-core';

/** Technische Querschnittstabellen (kein Bounded Context). */
export const platform = pgSchema('platform');

/**
 * Transactional Outbox (ADR-0010): Domain Events werden in derselben Transaktion wie
 * die fachliche Änderung geschrieben und danach asynchron an Konsumenten verteilt.
 */
export const outbox = platform.table(
  'outbox',
  {
    position: bigserial({ mode: 'number' }).primaryKey(),
    eventId: uuid().notNull().unique(),
    type: text().notNull(),
    aggregateId: uuid().notNull(),
    payload: jsonb().notNull(),
    occurredAt: timestamp({ withTimezone: true }).notNull(),
    publishedAt: timestamp({ withTimezone: true }),
  },
  (t) => [
    index('outbox_unpublished_idx')
      .on(t.position)
      .where(sql`published_at is null`),
  ],
);
