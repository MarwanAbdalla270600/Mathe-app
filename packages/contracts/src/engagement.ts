import { z } from 'zod';

export const EngagementDtoSchema = z
  .object({
    streak: z.object({
      current: z.number().int(),
      longest: z.number().int(),
      activeToday: z.boolean(),
    }),
    dailyGoal: z.number().int(),
    today: z.object({ answers: z.number().int() }),
    badges: z.array(
      z.object({
        id: z.string(),
        title: z.string(),
        description: z.string(),
        icon: z.string(),
        earnedAt: z.string().nullable(),
      }),
    ),
    remindersEnabled: z.boolean(),
  })
  .meta({ id: 'Engagement' });

export type EngagementDto = z.infer<typeof EngagementDtoSchema>;
