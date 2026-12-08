// Öffentliche Schnittstelle des Assessment-Moduls.
export { AssessmentService, type AssessmentError } from './application/assessment-service.js';
export { gradeSimulation } from './application/grade-simulation.js';
export { createDrizzleAssessmentRepository } from './infrastructure/drizzle-assessment-repository.js';
export { assessmentRoutes } from './interface/routes.js';
