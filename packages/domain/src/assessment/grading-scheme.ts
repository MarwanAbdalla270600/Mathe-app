import type { AustrianGrade } from './austrian-grade.js';

/**
 * Notenschlüssel als Daten (ADR-0014). Grenzen sind **Anteile** der erreichbaren Punkte,
 * damit auch verkürzte Simulationen fair bewertet werden.
 */
export interface GradingScheme {
  readonly id: string;
  readonly exam: string;
  readonly label: string;
  readonly validFromYear: number;
  /** `false` = Demo-/Annahmewerte, in der UI deutlich gekennzeichnet */
  readonly official: boolean;
  readonly source: string;
  /** Mindestanteil der Gesamtpunkte je positiver Note, absteigend sortiert nicht nötig */
  readonly thresholds: readonly {
    readonly grade: Exclude<AustrianGrade, 5>;
    readonly minShare: number;
  }[];
  /**
   * Optionale Bedingung für eine positive Note: In `part` muss ein Mindestanteil erreicht sein.
   * Punkte aus `creditFrom` können angerechnet werden (z. B. Teil 2 → Teil 1).
   */
  readonly passRule?: {
    readonly part: string;
    readonly minShare: number;
    readonly creditFrom?: string;
  };
}

export interface PartPoints {
  readonly points: number;
  readonly max: number;
}

export interface GradeResult {
  readonly grade: AustrianGrade;
  readonly points: number;
  readonly maxPoints: number;
  readonly share: number;
  /** Nachvollziehbare Begründung in Alltagssprache */
  readonly explanation: readonly string[];
}

const pct = (x: number) => `${Math.round(x * 1000) / 10} %`;

/** Bewertet eine Klausur nach einem Notenschlüssel. */
export const gradeExam = (
  scheme: GradingScheme,
  parts: Readonly<Record<string, PartPoints>>,
): GradeResult => {
  const values = Object.values(parts);
  const points = values.reduce((s, p) => s + p.points, 0);
  const maxPoints = values.reduce((s, p) => s + p.max, 0);
  const share = maxPoints > 0 ? points / maxPoints : 0;
  const explanation: string[] = [
    `Gesamt: ${fmt(points)} von ${fmt(maxPoints)} Punkten (${pct(share)}).`,
  ];

  if (scheme.passRule) {
    const rule = scheme.passRule;
    const part = parts[rule.part];
    if (part && part.max > 0) {
      const needed = rule.minShare * part.max;
      let have = part.points;
      if (have < needed && rule.creditFrom) {
        const donor = parts[rule.creditFrom];
        if (donor) {
          const credit = Math.min(needed - have, donor.points);
          have += credit;
          if (credit > 0)
            explanation.push(
              `${fmt(credit)} Punkte aus ${rule.creditFrom} werden auf ${rule.part} angerechnet.`,
            );
        }
      }
      if (have + 1e-9 < needed) {
        explanation.push(
          `In ${rule.part} wurden ${fmt(have)} statt der nötigen ${fmt(needed)} Punkte (${pct(rule.minShare)}) erreicht.`,
        );
        return { grade: 5, points, maxPoints, share, explanation };
      }
    }
  }

  const sorted = [...scheme.thresholds].sort((a, b) => a.grade - b.grade);
  const hit = sorted.find((t) => share + 1e-9 >= t.minShare);
  if (hit) {
    explanation.push(`Ab ${pct(hit.minShare)} gibt es die Note ${hit.grade}.`);
    return { grade: hit.grade, points, maxPoints, share, explanation };
  }
  const lowest = sorted[sorted.length - 1];
  if (lowest) explanation.push(`Für ein „Genügend“ sind mindestens ${pct(lowest.minShare)} nötig.`);
  return { grade: 5, points, maxPoints, share, explanation };
};

const fmt = (n: number) => (Math.round(n * 100) / 100).toLocaleString('de-AT');
