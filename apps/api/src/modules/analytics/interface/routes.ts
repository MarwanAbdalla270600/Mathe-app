import { createRoute, OpenAPIHono } from '@hono/zod-openapi';
import { DashboardDtoSchema } from '@mmp/contracts';
import { isSchoolType, maturaExamFor } from '@mmp/domain';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { type ProfileService, requireAuth, requireLearningAccess } from '../../identity/index.js';
import type { AnalyticsService } from '../application/analytics-service.js';

const dashboardRoute = createRoute({
  method: 'get',
  path: '/api/v1/analytics/dashboard',
  tags: ['Analytics'],
  summary: 'Fortschritt: Matura-Bereitschaft, Kompetenzen, Aktivität der letzten 30 Tage',
  responses: {
    200: {
      description: 'Dashboard',
      content: { 'application/json': { schema: DashboardDtoSchema } },
    },
  },
});

export const examOf = async (profiles: ProfileService, userId: string): Promise<string> => {
  const st = (await profiles.getMe(userId))?.profile.schoolType;
  return st && isSchoolType(st) ? maturaExamFor(st) : 'AHS_MATHEMATIK';
};

export const analyticsRoutes = (analytics: AnalyticsService, profiles: ProfileService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/analytics/*', requireAuth, requireLearningAccess(profiles));
  return app.openapi(dashboardRoute, async (c) => {
    const userId = c.get('user')!.id;
    c.header('Cache-Control', 'private, no-store');
    return c.json(await analytics.dashboard(userId, await examOf(profiles, userId)), 200);
  });
};
