// Öffentliche Schnittstelle des Practice-Moduls.
export type { AttemptRecord, PracticeRepository, SessionRecord } from './application/ports.js';
export {
  PracticeService,
  type AssignmentSource,
  type PracticeError,
  type ReviewSource,
} from './application/practice-service.js';
export { createDrizzlePracticeRepository } from './infrastructure/drizzle-practice-repository.js';
export { mathEquivalenceChecker } from './infrastructure/math-equivalence-checker.js';
export { practiceRoutes } from './interface/routes.js';
