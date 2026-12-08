// Öffentliche Schnittstelle des Classroom-Moduls.
export { ClassroomService, type ClassroomError } from './application/classroom-service.js';
export { analyticsInsights } from './infrastructure/analytics-insights.js';
export { createAssignmentConsumer } from './infrastructure/assignment-consumer.js';
export { createDrizzleClassroomRepository } from './infrastructure/drizzle-classroom-repository.js';
export { classroomRoutes } from './interface/routes.js';
