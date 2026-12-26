import type { z } from 'zod';
import { TaskSchema, TaskTemplateSchema, type Task, type TaskTemplate } from './task-schema.js';
import { instantiateTask, TemplateError } from './template/instantiate.js';

export interface ValidationIssue {
  readonly path: string;
  readonly message: string;
}

export type TaskValidation =
  | { readonly valid: true; readonly task: TaskTemplate; readonly issues: readonly [] }
  | { readonly valid: false; readonly issues: readonly ValidationIssue[] };

const formatPath = (path: readonly PropertyKey[]): string => path.map(String).join('.') || '(root)';

/** So viele Varianten erzeugt die Validierung probeweise (der Qualitätstest prüft deutlich mehr). */
export const VALIDATION_SEEDS = 8;

/** Text außerhalb von `$…$` bzw. `$$…$$` */
const outsideMath = (text: string) => text.replace(/\$\$[\s\S]*?\$\$|\$[^$]*\$/g, ' ');

/**
 * Felder, die schon im Mathemodus gesetzt werden (Kanten im Baumdiagramm, Beschriftungen in
 * Zeichnungen) – dort ist `{,}` richtig.
 */
const isMathField = (parent: object, key: string) =>
  key === 'edge' || ('type' in parent && (key === 'label' || key === 'text'));

const collectStrings = (node: unknown, skipMath = false, out: string[] = []): string[] => {
  if (typeof node === 'string') out.push(node);
  else if (Array.isArray(node)) node.forEach((n) => collectStrings(n, skipMath, out));
  else if (node && typeof node === 'object')
    for (const [key, value] of Object.entries(node))
      if (!skipMath || typeof value !== 'string' || !isMathField(node, key))
        collectStrings(value, skipMath, out);
  return out;
};

/** Prüft eine konkrete Variante: Schema, keine offenen Platzhalter, Zahlenformat, Achsen. */
export const checkInstance = (instance: Task): ValidationIssue[] => {
  const parsed = TaskSchema.safeParse(instance);
  if (!parsed.success)
    return parsed.error.issues.map((i: z.core.$ZodIssue) => ({
      path: formatPath(i.path),
      message: i.message,
    }));
  const issues: ValidationIssue[] = [];
  for (const text of collectStrings(instance))
    if (text.includes('[['))
      issues.push({ path: '(Text)', message: `Platzhalter nicht ersetzt: ${text.slice(0, 60)}` });
  for (const text of collectStrings(instance, true)) {
    if (outsideMath(text).includes('{,}'))
      issues.push({
        path: '(Text)',
        message: `Zahl mit {,} außerhalb von $…$ (txt() verwenden): ${text.slice(0, 60)}`,
      });
  }
  const figures = [...instance.contextFigures, ...instance.subtasks.flatMap((s) => s.figures)];
  for (const f of figures)
    if (f.kind === 'function' && (f.xRange[0] >= f.xRange[1] || f.yRange[0] >= f.yRange[1]))
      issues.push({
        path: '(Abbildung)',
        message: 'Achsenbereich: Anfang muss kleiner als Ende sein',
      });
  for (const s of instance.subtasks) {
    const r = s.response;
    const canvas = s.figures.find((f) => f.kind === 'function');
    if (r.kind !== 'construction' || canvas?.kind !== 'function') continue;
    const [xa, xb] = canvas.xRange;
    const [ya, yb] = canvas.yRange;
    for (const p of r.target)
      if (p.x < xa || p.x > xb || p.y < ya || p.y > yb)
        issues.push({
          path: `subtasks.${s.id}.response.target`,
          message: `Zielpunkt (${p.x} | ${p.y}) liegt außerhalb der Zeichenfläche`,
        });
    if (r.mode !== 'points' && r.target.length === 2) {
      const [p, q] = r.target as [{ x: number; y: number }, { x: number; y: number }];
      if (Math.hypot(p.x - q.x, p.y - q.y) < 4 * r.tolerance)
        issues.push({
          path: `subtasks.${s.id}.response.target`,
          message: 'Zielpunkte liegen zu nah beieinander (mindestens 4 × Toleranz Abstand)',
        });
    }
  }
  return issues;
};

/**
 * Schema-Validierung plus fachliche Regeln, die sich nicht als reines
 * Schema ausdrücken lassen (z. B. „richtige Antworten müssen existierende Optionen sein“).
 */
export const validateTask = (raw: unknown): TaskValidation => {
  const parsed = TaskTemplateSchema.safeParse(raw);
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
      if (r.draw === undefined && r.correct.length !== r.select) {
        issues.push({
          path: `${at}.response.correct`,
          message: `Erwartet ${r.select} richtige Optionen, gefunden ${r.correct.length}`,
        });
      }
      if (r.draw !== undefined) {
        if (r.correct.length < r.select)
          issues.push({
            path: `${at}.response.correct`,
            message: `Pool braucht mindestens ${r.select} richtige Optionen`,
          });
        if (r.options.length - r.correct.length < r.draw - r.select)
          issues.push({
            path: `${at}.response.draw`,
            message: `Pool braucht mindestens ${r.draw - r.select} falsche Optionen`,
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
    if (r.kind === 'construction' && r.mode !== 'points' && r.target.length !== 2)
      issues.push({
        path: `${at}.response.target`,
        message: `Modus „${r.mode}“ braucht genau zwei Zielpunkte`,
      });
    if (r.kind === 'construction' && !subtask.figures.some((f) => f.kind === 'function'))
      issues.push({
        path: `${at}.figures`,
        message: 'Konstruktionsaufgaben brauchen eine Funktionsabbildung als Zeichenfläche',
      });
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

  if (issues.length === 0) {
    for (let seed = 1; seed <= VALIDATION_SEEDS && issues.length === 0; seed++) {
      try {
        for (const issue of checkInstance(instantiateTask(task, seed)))
          issues.push({ ...issue, path: `(Variante ${seed}) ${issue.path}` });
      } catch (error) {
        if (!(error instanceof TemplateError)) throw error;
        issues.push({ path: 'parameters', message: error.message });
      }
    }
  }

  return issues.length === 0 ? { valid: true, task, issues: [] } : { valid: false, issues };
};
