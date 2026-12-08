import type { z } from 'zod';
import { TaskSchema, type Task } from './task-schema.js';

export interface ValidationIssue {
  readonly path: string;
  readonly message: string;
}

export type TaskValidation =
  | { readonly valid: true; readonly task: Task; readonly issues: readonly [] }
  | { readonly valid: false; readonly issues: readonly ValidationIssue[] };

const formatPath = (path: readonly PropertyKey[]): string => path.map(String).join('.') || '(root)';

/**
 * Schema-Validierung plus fachliche Regeln, die sich nicht als reines
 * Schema ausdrücken lassen (z. B. „richtige Antworten müssen existierende Optionen sein“).
 */
export const validateTask = (raw: unknown): TaskValidation => {
  const parsed = TaskSchema.safeParse(raw);
  if (!parsed.success) {
    return {
      valid: false,
      issues: parsed.error.issues.map((i: z.core.$ZodIssue) => ({
        path: formatPath(i.path),
        message: i.message,
      })),
    };
  }
  const task = parsed.data;
  const issues: ValidationIssue[] = [];

  const subtaskIds = new Set<string>();
  task.subtasks.forEach((subtask, index) => {
    const at = `subtasks.${index}`;
    if (subtaskIds.has(subtask.id))
      issues.push({ path: `${at}.id`, message: `Doppelte Teilaufgaben-ID „${subtask.id}“` });
    subtaskIds.add(subtask.id);

    const r = subtask.response;
    if (r.kind === 'multiple_choice') {
      const ids = new Set(r.options.map((o) => o.id));
      if (ids.size !== r.options.length)
        issues.push({ path: `${at}.response.options`, message: 'Doppelte Options-IDs' });
      for (const c of r.correct) {
        if (!ids.has(c))
          issues.push({ path: `${at}.response.correct`, message: `Option „${c}“ existiert nicht` });
      }
      if (r.correct.length !== r.select) {
        issues.push({
          path: `${at}.response.correct`,
          message: `Erwartet ${r.select} richtige Optionen, gefunden ${r.correct.length}`,
        });
      }
    }
    if (r.kind === 'gap_fill') {
      r.gaps.forEach((gap, g) => {
        if (!gap.options.some((o) => o.id === gap.correct)) {
          issues.push({
            path: `${at}.response.gaps.${g}.correct`,
            message: `Option „${gap.correct}“ existiert nicht`,
          });
        }
      });
    }
    if (r.kind === 'matching') {
      const left = new Set(r.left.map((o) => o.id));
      const right = new Set(r.right.map((o) => o.id));
      for (const [l, rr] of Object.entries(r.correct)) {
        if (!left.has(l) || !right.has(rr))
          issues.push({
            path: `${at}.response.correct`,
            message: `Ungültige Zuordnung ${l} → ${rr}`,
          });
      }
    }
  });

  const totalMinutes = task.estimatedMinutes;
  if (task.format === 'AHS_TYP_1' && task.subtasks.length !== 1) {
    issues.push({ path: 'subtasks', message: 'Typ-1-Aufgaben haben genau eine Teilaufgabe' });
  }
  if (totalMinutes > 60)
    issues.push({
      path: 'estimatedMinutes',
      message: 'Unrealistisch lange Bearbeitungszeit (> 60 min)',
    });

  if (task.status === 'published' && task.reviewers.length === 0) {
    issues.push({
      path: 'reviewers',
      message: 'Veröffentlichte Aufgaben brauchen mindestens ein Review (Vier-Augen-Prinzip)',
    });
  }
  if (task.license.source !== 'original' && !task.license.url) {
    issues.push({
      path: 'license.url',
      message: 'Fremde Quellen brauchen einen Link auf das Original',
    });
  }

  return issues.length === 0 ? { valid: true, task, issues: [] } : { valid: false, issues };
};
