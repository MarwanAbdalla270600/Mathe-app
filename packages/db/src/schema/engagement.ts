import { date, index, integer, primaryKey, text, timestamp, uuid } from 'drizzle-orm/pg-core';
import { id } from './_columns.js';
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

/**
 * Rückmeldungen aus der App (Testphase): Fehler in Aufgaben, Bedienung, Ideen.
 * Der Kontext (Seite, Aufgabe, Variante, Gerät) wird beim Absenden mitgeschickt, damit sich
 * gemeldete Fehler nachvollziehen lassen. Wird mit dem Konto gelöscht.
 */
export const feedback = engagement.table(
  'feedback',
  {
    id: id(),
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    category: text().notNull(),
    message: text().notNull(),
    path: text().notNull(),
    taskId: uuid(),
    variant: integer(),
    userAgent: text(),
    viewport: text(),
    status: text().notNull().default('new'),
    createdAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
  },
  (t) => [index('feedback_created_idx').on(t.createdAt)],
);
