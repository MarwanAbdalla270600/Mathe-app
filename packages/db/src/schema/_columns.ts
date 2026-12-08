import { sql } from 'drizzle-orm';
import { timestamp, uuid } from 'drizzle-orm/pg-core';

/** UUID-Primärschlüssel; Postgres erzeugt ihn, wenn die Anwendung (z. B. offline im Client) keinen mitliefert. */
export const id = () =>
  uuid()
    .primaryKey()
    .default(sql`gen_random_uuid()`);

export const createdAt = () => timestamp({ withTimezone: true }).notNull().defaultNow();
export const updatedAt = () =>
  timestamp({ withTimezone: true })
    .notNull()
    .defaultNow()
    .$onUpdate(() => new Date());
export const deletedAt = () => timestamp({ withTimezone: true });

export const auditColumns = () => ({ createdAt: createdAt(), updatedAt: updatedAt() });
