import { readdir, readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import yaml from 'js-yaml';
import { validateTask, type ValidationIssue } from './validate-task.js';
import type { TaskTemplate } from './task-schema.js';

export interface LoadedTasks {
  readonly tasks: readonly TaskTemplate[];
  readonly errors: readonly {
    readonly file: string;
    readonly issues: readonly ValidationIssue[];
  }[];
}

async function* walk(dir: string): AsyncGenerator<string> {
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) yield* walk(path);
    else if (/\.ya?ml$/.test(entry.name)) yield path;
  }
}

/**
 * Lösungswege und gestufte Hinweise liegen getrennt von den Aufgaben unter `solutions/` (eine Datei
 * je Aufgabe, gleiche ID). So überschreiben die Import-Generatoren, die `tasks/` neu erzeugen, nie die
 * redaktionell geschriebenen Lösungswege.
 *
 *   id: <Aufgaben-ID>
 *   subtasks:
 *     <Teilaufgaben-ID>: { hints: [...], solution: '...' }
 */
interface SolutionOverlay {
  readonly id: string;
  readonly subtasks: Record<string, { hints?: string[]; solution?: string }>;
}

const loadOverlays = async (
  dir: string,
  errors: { file: string; issues: ValidationIssue[] }[],
): Promise<Map<string, { file: string; overlay: SolutionOverlay }>> => {
  const overlays = new Map<string, { file: string; overlay: SolutionOverlay }>();
  if (!existsSync(dir)) return overlays;
  for await (const file of walk(dir)) {
    const rel = `solutions/${relative(dir, file)}`;
    try {
      const o = yaml.load(await readFile(file, 'utf8')) as SolutionOverlay;
      if (!o?.id || typeof o.subtasks !== 'object') throw new Error('id und subtasks erforderlich');
      if (overlays.has(o.id)) throw new Error(`Lösungsweg für „${o.id}“ doppelt`);
      overlays.set(o.id, { file: rel, overlay: o });
    } catch (error) {
      errors.push({
        file: rel,
        issues: [{ path: '(solution)', message: (error as Error).message }],
      });
    }
  }
  return overlays;
};

const applyOverlay = (raw: unknown, overlay: SolutionOverlay): string[] => {
  const subs = (raw as { subtasks?: { id: string; hints?: string[]; solution?: string }[] })
    .subtasks;
  const problems: string[] = [];
  for (const [id, patch] of Object.entries(overlay.subtasks)) {
    const sub = subs?.find((s) => s.id === id);
    if (!sub) {
      problems.push(`Teilaufgabe „${id}“ gibt es nicht`);
      continue;
    }
    if (patch.hints) sub.hints = patch.hints;
    if (patch.solution) sub.solution = patch.solution;
  }
  return problems;
};

/** Lädt und validiert alle Aufgaben-Dateien unterhalb von `rootDir` (samt Lösungswegen aus `solutions/`). */
export const loadTasks = async (
  rootDir: string,
  solutionsDir = join(dirname(rootDir), 'solutions'),
): Promise<LoadedTasks> => {
  const tasks: TaskTemplate[] = [];
  const errors: { file: string; issues: ValidationIssue[] }[] = [];
  const seenIds = new Map<string, string>();
  const overlays = await loadOverlays(solutionsDir, errors);

  for await (const file of walk(rootDir)) {
    const rel = relative(rootDir, file);
    let raw: unknown;
    try {
      raw = yaml.load(await readFile(file, 'utf8'));
    } catch (error) {
      errors.push({ file: rel, issues: [{ path: '(yaml)', message: (error as Error).message }] });
      continue;
    }
    const ov = overlays.get((raw as { id?: string })?.id ?? '');
    if (ov) {
      overlays.delete((raw as { id: string }).id);
      const problems = applyOverlay(raw, ov.overlay);
      if (problems.length) {
        errors.push({
          file: ov.file,
          issues: problems.map((message) => ({ path: 'subtasks', message })),
        });
        continue;
      }
    }
    const result = validateTask(raw);
    if (!result.valid) {
      errors.push({ file: rel, issues: [...result.issues] });
      continue;
    }
    const duplicate = seenIds.get(result.task.id);
    if (duplicate) {
      errors.push({
        file: rel,
        issues: [{ path: 'id', message: `ID „${result.task.id}“ bereits in ${duplicate}` }],
      });
      continue;
    }
    seenIds.set(result.task.id, rel);
    tasks.push(result.task);
  }
  for (const { file, overlay } of overlays.values())
    errors.push({
      file,
      issues: [{ path: 'id', message: `Aufgabe „${overlay.id}“ gibt es nicht` }],
    });
  return { tasks, errors };
};
