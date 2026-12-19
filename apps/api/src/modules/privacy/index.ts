// Öffentliche Schnittstelle des Datenschutz-Moduls (Betroffenenrechte).
export {
  EXPORT_FORMAT,
  PrivacyService,
  type PasswordCheck,
  type PrivacyRepository,
} from './application/privacy-service.js';
export { createDrizzlePrivacyRepository } from './infrastructure/drizzle-privacy-repository.js';
export { privacyRoutes } from './interface/routes.js';
