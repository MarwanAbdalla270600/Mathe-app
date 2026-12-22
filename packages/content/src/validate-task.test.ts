import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import yaml from 'js-yaml';
import { describe, expect, it } from 'vitest';
import { validateTask } from './validate-task.js';

const example = fileURLToPath(
  new URL(
    '../tasks/srdp/ahs/ag/srdp-ag-apfelsaft-orangensaft-gleichungssystem.yaml',
    import.meta.url,
  ),
);
const load = async () => yaml.load(await readFile(example, 'utf8')) as Record<string, unknown>;

describe('validateTask', () => {
  it('akzeptiert die Beispielaufgabe', async () => {
    const result = validateTask(await load());
    expect(result.issues).toEqual([]);
  });

  it('verlangt ein Review für veröffentlichte Aufgaben', async () => {
    const result = validateTask({ ...(await load()), status: 'published' });
    expect(result.valid).toBe(false);
    expect(result.issues.map((i) => i.path)).toContain('reviewers');
  });

  it('erkennt ungültige Grundkompetenz-Codes', async () => {
    const task = await load();
    const [subtask] = task['subtasks'] as Record<string, unknown>[];
    const result = validateTask({ ...task, subtasks: [{ ...subtask, competences: ['XY 9.9'] }] });
    expect(result.valid).toBe(false);
  });

  it('prüft Multiple-Choice-Konsistenz („2 aus 5“)', async () => {
    const task = await load();
    const [subtask] = task['subtasks'] as Record<string, unknown>[];
    const result = validateTask({
      ...task,
      subtasks: [
        {
          ...subtask,
          response: {
            kind: 'multiple_choice',
            select: 2,
            options: ['A', 'B', 'C', 'D', 'E'].map((id) => ({ id, text: id })),
            correct: ['A', 'F'],
          },
        },
      ],
    });
    expect(result.valid).toBe(false);
    if (!result.valid) expect(result.issues.some((i) => i.message.includes('„F“'))).toBe(true);
  });
});
