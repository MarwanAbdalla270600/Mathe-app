// Öffentliche Schnittstelle des Analytics-Moduls.
export type { AnalyticsReadModel, MasteryRow } from './application/ports.js';
export { AnalyticsService, type CatalogCompetence } from './application/analytics-service.js';
export { createAnalyticsProjector, viennaDay } from './infrastructure/analytics-projector.js';
export { createDrizzleAnalyticsReadModel } from './infrastructure/drizzle-analytics-read-model.js';
export { analyticsRoutes, examOf, scopeOf } from './interface/routes.js';
