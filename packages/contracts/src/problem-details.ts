import { z } from 'zod';

/** Fehlerformat nach RFC 9457 („Problem Details for HTTP APIs“). */
export const ProblemDetailsSchema = z
  .object({
    type: z.string().describe('URI, die den Fehlertyp identifiziert'),
    title: z.string(),
    status: z.number().int(),
    detail: z.string().optional(),
    instance: z.string().optional(),
    /** Feldbezogene Validierungsfehler (Erweiterungsfeld). */
    errors: z.array(z.object({ path: z.string(), message: z.string() })).optional(),
  })
  .meta({ id: 'ProblemDetails' });

export type ProblemDetails = z.infer<typeof ProblemDetailsSchema>;
