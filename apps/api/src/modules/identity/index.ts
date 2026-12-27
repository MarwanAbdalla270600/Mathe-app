// Öffentliche Schnittstelle des Identity-Moduls.
export { ProfileService } from './application/profile-service.js';
export { createAuth, type Auth, type AuthConfig } from './infrastructure/auth.js';
export { createDrizzleIdentityRepository } from './infrastructure/drizzle-identity-repository.js';
export { requireAuth, requirePermission, sessionMiddleware } from './interface/auth-middleware.js';
export { requireLearningAccess } from './interface/learning-access.js';
export { identityRoutes } from './interface/routes.js';
export { UserAdminService } from './application/user-admin-service.js';
export { createDrizzleUserAdminRepository } from './infrastructure/drizzle-user-admin-repository.js';
export { adminRoutes } from './interface/admin-routes.js';
