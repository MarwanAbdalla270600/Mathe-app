import { readdir, readFile } from 'node:fs/promises';
import { join, relative } from 'node:path';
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

/** Lädt und validiert alle Aufgaben-Dateien unterhalb von `rootDir`. */
export const loadTasks = async (rootDir: string): Promise<LoadedTasks> => {
  const tasks: TaskTemplate[] = [];
  const errors: { file: string; issues: ValidationIssue[] }[] = [];
  const seenIds = new Map<string, string>();

  for await (const file of walk(rootDir)) {
    const rel = relative(rootDir, file);
    let raw: unknown;
    try {
      raw = yaml.load(await readFile(file, 'utf8'));
    } catch (error) {
      errors.push({ file: rel, issues: [{ path: '(yaml)', message: (error as Error).message }] });
      continue;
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
  return { tasks, errors };
};
