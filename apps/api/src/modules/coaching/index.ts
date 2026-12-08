// Öffentliche Schnittstelle des Coaching-Moduls.
export { buildStudyPlan, recommend } from './application/recommend.js';
export { disabledTutor, type TutorPort } from './application/tutor.js';
export { createAnthropicTutor } from './infrastructure/anthropic-tutor.js';
export { coachingRoutes } from './interface/routes.js';
