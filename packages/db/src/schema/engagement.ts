import { date, primaryKey, text, timestamp, uuid } from 'drizzle-orm/pg-core';
import { engagement } from './contexts.js';
import { users } from './identity.js';

export const badges = engagement.table(
  'badges',
  {
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    badgeId: text().notNull(),
    earnedAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
  },
  (t) => [primaryKey({ columns: [t.userId, t.badgeId] })],
);

/** Höchstens eine Erinnerung pro Person und Tag. */
export const remindersSent = engagement.table(
  'reminders_sent',
  {
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    day: date({ mode: 'string' }).notNull(),
    sentAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
  },
  (t) => [primaryKey({ columns: [t.userId, t.day] })],
);
