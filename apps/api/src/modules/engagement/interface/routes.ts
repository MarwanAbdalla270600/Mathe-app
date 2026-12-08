import { createRoute, OpenAPIHono } from '@hono/zod-openapi';
import { EngagementDtoSchema } from '@mmp/contracts';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { type ProfileService, requireAuth, requireLearningAccess } from '../../identity/index.js';
import type { EngagementService } from '../application/engagement-service.js';

const route = createRoute({
  method: 'get',
  path: '/api/v1/engagement',
  tags: ['Engagement'],
  summary: 'Lernserie, Tagesziel und Abzeichen',
  responses: {
    200: {
      description: 'Engagement',
      content: { 'application/json': { schema: EngagementDtoSchema } },
    },
  },
});

export const engagementRoutes = (
  engagement: EngagementService,
  profiles: ProfileService,
  totalAreasFor: (userId: string) => Promise<number>,
) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/engagement', requireAuth, requireLearningAccess(profiles));
  return app.openapi(route, async (c) => {
    const userId = c.get('user')!.id;
    const me = await profiles.getMe(userId);
    const totalAreas = await totalAreasFor(userId);
    // Nachholen (idempotent): z. B. für Lernstände aus der Zeit vor den Abzeichen
    await engagement.evaluateBadges(userId, totalAreas);
    return c.json(
      await engagement.overview(userId, {
        dailyGoal: me?.profile.goals.dailyGoal ?? null,
        remindersEnabled: me?.profile.settings.emailReminders ?? false,
        totalAreas,
      }),
      200,
    );
  });
};
