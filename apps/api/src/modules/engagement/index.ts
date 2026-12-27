// Öffentliche Schnittstelle des Engagement-Moduls.
export { EngagementService, type EngagementRepository } from './application/engagement-service.js';
export { createBadgeConsumer } from './infrastructure/badge-consumer.js';
export { createDrizzleEngagementRepository } from './infrastructure/drizzle-engagement-repository.js';
export { createReminderJob } from './infrastructure/reminder-job.js';
export { engagementRoutes } from './interface/routes.js';
export { FeedbackService, type FeedbackRepository } from './application/feedback-service.js';
export { createDrizzleFeedbackRepository } from './infrastructure/drizzle-feedback-repository.js';
export { feedbackRoutes } from './interface/feedback-routes.js';
