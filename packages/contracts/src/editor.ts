import { z } from 'zod';
import { TaskSummaryDtoSchema } from './practice.js';

export const EditorTaskSummarySchema = TaskSummaryDtoSchema.extend({
  licenseSource: z.string(),
  reviewers: z.array(z.string()),
  answers: z.number().int(),
  /** Geschätzte Lösungsquote einer durchschnittlichen Person (aus kalibriertem β) */
  estimatedSolveRate: z.number().nullable(),
}).meta({ id: 'EditorTaskSummary' });

export const EditorTaskDetailSchema = z
  .object({ summary: EditorTaskSummarySchema, document: z.record(z.string(), z.unknown()) })
  .meta({ id: 'EditorTaskDetail' });

export type EditorTaskSummary = z.infer<typeof EditorTaskSummarySchema>;
export type EditorTaskDetail = z.infer<typeof EditorTaskDetailSchema>;
