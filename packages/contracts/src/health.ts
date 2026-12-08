import { z } from 'zod';

export const HealthCheckStatusSchema = z.enum(['ok', 'degraded', 'down']);

export const HealthResponseSchema = z
  .object({
    status: HealthCheckStatusSchema,
    version: z.string(),
    uptimeSeconds: z.number(),
    checks: z.record(z.string(), HealthCheckStatusSchema),
  })
  .meta({ id: 'HealthResponse' });

export type HealthResponse = z.infer<typeof HealthResponseSchema>;
