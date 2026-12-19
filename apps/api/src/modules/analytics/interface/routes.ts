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

export const examOf = async (profiles: ProfileService, userId: string): Promise<string> =>
  (await scopeOf(profiles, userId)).exam;

/** Klausur und (bei BHS) Teil-B-Cluster einer Person. */
export const scopeOf = async (
  profiles: ProfileService,
  userId: string,
): Promise<{ exam: string; cluster: string | null }> => {
  const p = (await profiles.getMe(userId))?.profile;
  const st = p?.schoolType;
  const exam = st && isSchoolType(st) ? maturaExamFor(st) : 'AHS_MATHEMATIK';
  return {
    exam,
    cluster: exam === 'BHS_ANGEWANDTE_MATHEMATIK' ? (p?.bhsCluster ?? st ?? null) : null,
  };
};

export const analyticsRoutes = (analytics: AnalyticsService, profiles: ProfileService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/analytics/*', requireAuth, requireLearningAccess(profiles));
  return app.openapi(dashboardRoute, async (c) => {
    const userId = c.get('user')!.id;
    c.header('Cache-Control', 'private, no-store');
    const { exam, cluster } = await scopeOf(profiles, userId);
    return c.json(await analytics.dashboard(userId, exam, cluster), 200);
  });
};
