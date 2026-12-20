/**
 * Lernpfad (ADR-0022): Jede Grundkompetenz durchläuft vier Stufen. Erst kommt das Verstehen
 * (Theorie und Musterbeispiel), dann leichte Grundlagenaufgaben, dann das Matura-Niveau
 * (Typ 1 / Teil A) und zuletzt das Anwenden in Textaufgaben (Typ 2 / Teil B).
 * Die Stufe folgt aus dem Kompetenzstand. Es wird nichts zusätzlich gespeichert.
 */

/** Aufgabenniveau, auf dem man übt */
export type LearningLevel = 'basis' | 'matura' | 'anwenden';

/** Stufe einer Grundkompetenz im Lernpfad */
export type LearningStage = 'verstehen' | 'grundlagen' | 'matura' | 'anwenden' | 'sicher';

export const LEARNING_STAGES: readonly LearningStage[] = [
  'verstehen',
  'grundlagen',
  'matura',
  'anwenden',
  'sicher',
];

export const LEARNING_STAGE_LABELS: Readonly<Record<LearningStage, string>> = {
  verstehen: 'Verstehen',
  grundlagen: 'Grundlagen',
  matura: 'Matura-Niveau',
  anwenden: 'Anwenden',
  sicher: 'Sicher',
};

/** Ab diesem Kompetenzstand gilt eine Stufe als geschafft */
export const STAGE_THRESHOLDS = { grundlagen: 0.5, matura: 0.75, anwenden: 0.9 } as const;
/** So viel Evidenz braucht es für „sicher“, damit ein Glückstreffer nicht reicht */
export const MIN_EVIDENCE_SICHER = 3;

const APPLICATION_FORMATS = new Set(['AHS_TYP_2', 'BHS_TEIL_B']);

/**
 * Niveau einer Aufgabe: eigens als Einstieg markierte Aufgaben (`level: basis`) → basis,
 * Textaufgaben → anwenden, Schwierigkeit 1–2 → basis, sonst matura.
 */
export const levelOfTask = (task: {
  format: string;
  difficulty: number;
  level?: 'basis' | 'matura' | undefined;
}): LearningLevel =>
  task.level === 'basis'
    ? 'basis'
    : APPLICATION_FORMATS.has(task.format)
      ? 'anwenden'
      : task.difficulty <= 2
        ? 'basis'
        : 'matura';

/** Stufe aus dem Kompetenzstand (`mastery` 0–1, `null` = noch nie geübt). */
export const learningStage = (p: { mastery: number | null; evidence: number }): LearningStage => {
  if (p.mastery === null) return 'verstehen';
  if (p.mastery < STAGE_THRESHOLDS.grundlagen) return 'grundlagen';
  if (p.mastery < STAGE_THRESHOLDS.matura) return 'matura';
  if (p.mastery < STAGE_THRESHOLDS.anwenden || p.evidence < MIN_EVIDENCE_SICHER) return 'anwenden';
  return 'sicher';
};

/** Auf welchem Niveau man in dieser Stufe übt */
export const levelForStage = (stage: LearningStage): LearningLevel =>
  stage === 'verstehen' || stage === 'grundlagen'
    ? 'basis'
    : stage === 'matura'
      ? 'matura'
      : 'anwenden';

/** Stufe erreicht, die für das Bestehen reicht (Matura-Niveau in Typ 1 / Teil A) */
export const isPassLevel = (stage: LearningStage): boolean =>
  LEARNING_STAGES.indexOf(stage) >= LEARNING_STAGES.indexOf('anwenden');

/**
 * Lernreihenfolge: Voraussetzungen vor den Kompetenzen, die darauf aufbauen. Sonst bleibt die
 * Katalogreihenfolge erhalten (stabile topologische Sortierung). Unbekannte Voraussetzungen
 * werden ignoriert.
 */
export const pathOrder = <T extends { code: string; requires: readonly string[] }>(
  competences: readonly T[],
): T[] => {
  const byCode = new Map(competences.map((c) => [c.code, c]));
  const done = new Set<string>();
  const visiting = new Set<string>();
  const out: T[] = [];
  const visit = (c: T) => {
    if (done.has(c.code) || visiting.has(c.code)) return;
    visiting.add(c.code);
    for (const r of c.requires) {
      const req = byCode.get(r);
      if (req) visit(req);
    }
    visiting.delete(c.code);
    done.add(c.code);
    out.push(c);
  };
  competences.forEach(visit);
  return out;
};
