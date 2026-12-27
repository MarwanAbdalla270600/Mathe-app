import { z } from 'zod';

/** Art der Rückmeldung aus der App */
export const FeedbackCategorySchema = z
  .enum(['task', 'usability', 'idea', 'other'])
  .meta({ id: 'FeedbackCategory' });
export const FeedbackStatusSchema = z.enum(['new', 'done']).meta({ id: 'FeedbackStatus' });

/** Rückmeldung absenden; Seite, Aufgabe und Gerät hängt die App automatisch an. */
export const CreateFeedbackSchema = z
  .object({
    category: FeedbackCategorySchema,
    message: z.string().trim().min(3).max(4000),
    path: z.string().max(500),
    taskId: z.uuid().nullable().optional(),
    variant: z.number().int().min(0).nullable().optional(),
    viewport: z.string().max(40).nullable().optional(),
  })
  .meta({ id: 'CreateFeedback' });

/** Rückmeldung in der Administration */
export const FeedbackSchema = z
  .object({
    id: z.uuid(),
    category: FeedbackCategorySchema,
    message: z.string(),
    path: z.string(),
    taskId: z.uuid().nullable(),
    /** Titel der Aufgabe (falls eine Aufgabe betroffen ist) */
    taskTitle: z.string().nullable(),
    variant: z.number().int().nullable(),
    userAgent: z.string().nullable(),
    viewport: z.string().nullable(),
    status: FeedbackStatusSchema,
    createdAt: z.iso.datetime(),
    user: z.object({ id: z.uuid(), name: z.string(), email: z.string() }),
  })
  .meta({ id: 'Feedback' });

export const UpdateFeedbackSchema = z
  .object({ status: FeedbackStatusSchema })
  .meta({ id: 'UpdateFeedback' });

export type FeedbackCategory = z.infer<typeof FeedbackCategorySchema>;
export type FeedbackStatus = z.infer<typeof FeedbackStatusSchema>;
export type CreateFeedback = z.infer<typeof CreateFeedbackSchema>;
export type FeedbackDto = z.infer<typeof FeedbackSchema>;
