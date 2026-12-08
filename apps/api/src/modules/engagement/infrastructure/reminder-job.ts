import { type Database, remindersSent } from '@mmp/db';
import { computeStreak } from '@mmp/domain';
import { sql } from 'drizzle-orm';
import type { Clock } from '../../../shared/clock.js';
import type { Logger } from '../../../shared/logging/logger.js';
import type { Mailer } from '../../../shared/mail/mailer.js';
import { streakReminderMail } from '../../../shared/mail/templates.js';
import { viennaDay } from '../../analytics/index.js';

const REMIND_FROM_HOUR = 18;

/**
 * Freundliche Erinnerung am Abend, wenn eine Serie zu reißen droht. Nur mit ausdrücklicher
 * Zustimmung (Profil: E-Mail-Erinnerungen), höchstens einmal pro Tag, nie vor 18 Uhr.
 */
export const createReminderJob = (deps: {
  db: Database;
  mailer: Mailer;
  clock: Clock;
  logger: Logger;
  webUrl: string;
}) => {
  const runOnce = async (): Promise<number> => {
    const now = deps.clock.now();
    const hour = Number(
      now.toLocaleString('en-GB', { timeZone: 'Europe/Vienna', hour: '2-digit', hour12: false }),
    );
    if (hour < REMIND_FROM_HOUR || hour >= 22) return 0;
    const today = viennaDay(now);
    const yesterday = viennaDay(new Date(now.getTime() - 24 * 3600 * 1000));
    const candidates = await deps.db.execute<{
      id: string;
      email: string;
      name: string;
      days: string[];
    }>(sql`
      select u.id, u.email, u.name,
        array(select to_char(d.day, 'YYYY-MM-DD') from analytics.daily_activity d
              where d.user_id = u.id and d.day > ${yesterday}::date - 60) as days
      from identity.users u
      join identity.profiles p on p.user_id = u.id
      where u.email_verified and u.deleted_at is null
        and coalesce((p.settings->>'emailReminders')::boolean, false)
        and exists (select 1 from analytics.daily_activity d where d.user_id = u.id and d.day = ${yesterday}::date)
        and not exists (select 1 from analytics.daily_activity d where d.user_id = u.id and d.day = ${today}::date)
        and not exists (select 1 from engagement.reminders_sent r where r.user_id = u.id and r.day = ${today}::date)
      limit 500`);
    let sent = 0;
    for (const c of candidates.rows) {
      const claimed = await deps.db
        .insert(remindersSent)
        .values({ userId: c.id, day: today })
        .onConflictDoNothing()
        .returning();
      if (claimed.length === 0) continue;
      try {
        await deps.mailer.send(
          streakReminderMail(
            c.email,
            c.name,
            computeStreak(c.days, today).current,
            `${deps.webUrl}/ueben`,
            `${deps.webUrl}/profil`,
          ),
        );
        sent++;
      } catch (error) {
        deps.logger.warn({ err: error }, 'Erinnerung konnte nicht gesendet werden');
      }
    }
    return sent;
  };

  let timer: ReturnType<typeof setInterval> | null = null;
  return {
    runOnce,
    start(intervalMs = 15 * 60 * 1000) {
      timer = setInterval(
        () =>
          void runOnce().catch((e: unknown) =>
            deps.logger.error({ err: e }, 'Erinnerungs-Job fehlgeschlagen'),
          ),
        intervalMs,
      );
    },
    stop() {
      if (timer) clearInterval(timer);
    },
  };
};
