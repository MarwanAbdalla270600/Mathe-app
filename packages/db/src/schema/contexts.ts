import { pgSchema } from 'drizzle-orm/pg-core';

/**
 * Ein Postgres-Schema pro Bounded Context (ADR-0005). Fremdschlüssel über
 * Context-Grenzen hinweg sind nur auf `identity.users` und auf Inhalts-IDs erlaubt;
 * alles andere läuft über IDs + Domain Events.
 */
export const identity = pgSchema('identity');
export const curriculum = pgSchema('curriculum');
export const content = pgSchema('content');
export const practice = pgSchema('practice');
export const assessment = pgSchema('assessment');
export const analytics = pgSchema('analytics');
export const coaching = pgSchema('coaching');
export const engagement = pgSchema('engagement');
export const classroom = pgSchema('classroom');
