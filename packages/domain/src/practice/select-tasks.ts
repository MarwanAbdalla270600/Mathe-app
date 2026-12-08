/**
 * Wählt Aufgaben für eine Übungseinheit: zuerst nie bearbeitete, dann die am längsten
 * nicht bearbeiteten. Innerhalb gleicher Priorität zufällig, damit Wiederholungen variieren.
 */
export const selectTasks = <T extends { readonly id: string }>(
  candidates: readonly T[],
  lastAnswered: ReadonlyMap<string, Date>,
  count: number,
  random: () => number = Math.random,
): T[] => {
  const keyed = candidates.map((task) => ({
    task,
    last: lastAnswered.get(task.id)?.getTime() ?? -Infinity,
    tie: random(),
  }));
  keyed.sort((a, b) => a.last - b.last || a.tie - b.tie);
  return keyed.slice(0, Math.max(0, count)).map((k) => k.task);
};
