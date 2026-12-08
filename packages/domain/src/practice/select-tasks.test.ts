import { describe, expect, it } from 'vitest';
import { selectTasks } from './select-tasks.js';

describe('selectTasks', () => {
  const tasks = ['a', 'b', 'c', 'd'].map((id) => ({ id }));

  it('bevorzugt nie bearbeitete, dann am längsten nicht bearbeitete Aufgaben', () => {
    const last = new Map([
      ['a', new Date('2026-12-01')],
      ['b', new Date('2026-11-01')],
      ['c', new Date('2026-12-05')],
    ]);
    expect(selectTasks(tasks, last, 3, () => 0.5).map((t) => t.id)).toEqual(['d', 'b', 'a']);
  });

  it('liefert höchstens so viele Aufgaben wie vorhanden', () => {
    expect(selectTasks(tasks, new Map(), 10)).toHaveLength(4);
    expect(selectTasks(tasks, new Map(), 0)).toHaveLength(0);
  });
});
