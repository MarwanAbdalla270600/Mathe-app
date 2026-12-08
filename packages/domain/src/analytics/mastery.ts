/**
 * Elo-/Rasch-artiges Kompetenzmodell (ADR-0008).
 * θ = Fähigkeit pro Person und Grundkompetenz, β = Schwierigkeit pro Teilaufgabe.
 */
export interface MasteryState {
  readonly theta: number;
  /** Anzahl der Belege (gewichtet) – steuert die Lernrate und die „wenig Daten“-Anzeige */
  readonly evidence: number;
}

export const MASTERY_CONFIG = {
  /** Abzug pro benutztem Hinweis vom Ergebnis */
  hintPenalty: 0.25,
  /** Gewicht von Antworten aus Prüfungssimulationen */
  examWeight: 1.5,
  kThetaMax: 0.8,
  kThetaMin: 0.15,
  kBeta: 0.05,
  /** Belege, ab denen eine Kompetenz als „abgedeckt“ gilt */
  coverageEvidence: 3,
} as const;

export const INITIAL_MASTERY: MasteryState = { theta: 0, evidence: 0 };

const sigmoid = (x: number) => 1 / (1 + Math.exp(-x));

/** Startwert für β aus der redaktionellen Schwierigkeit 1–5. */
export const initialBeta = (difficulty: number): number => (difficulty - 3) * 0.6;

export const expectedScore = (theta: number, beta: number): number => sigmoid(theta - beta);

/** Angezeigte Beherrschung: Lösungswahrscheinlichkeit für eine mittelschwere Aufgabe (β = 0). */
export const masteryProbability = (state: MasteryState): number => expectedScore(state.theta, 0);

export interface Observation {
  /** Ergebnis 0–1 (Anteil der Punkte) */
  readonly score: number;
  readonly hintsUsed: number;
  readonly beta: number;
  /** 1 = Üben, 1,5 = Prüfungssimulation */
  readonly weight: number;
  /** Anteil, wenn eine Teilaufgabe mehrere Kompetenzen prüft (1 / Anzahl) */
  readonly share: number;
}

export const effectiveScore = (score: number, hintsUsed: number): number =>
  Math.max(0, Math.min(1, score) * (1 - MASTERY_CONFIG.hintPenalty * hintsUsed));

/** Aktualisiert θ einer Kompetenz und β der Teilaufgabe nach einer Antwort. */
export const updateMastery = (
  state: MasteryState,
  obs: Observation,
): { state: MasteryState; beta: number } => {
  const s = effectiveScore(obs.score, obs.hintsUsed);
  const p = expectedScore(state.theta, obs.beta);
  const kTheta = Math.max(
    MASTERY_CONFIG.kThetaMin,
    MASTERY_CONFIG.kThetaMax / (1 + 0.2 * state.evidence),
  );
  const delta = s - p;
  return {
    state: {
      theta: clamp(state.theta + kTheta * obs.weight * obs.share * delta, -4, 4),
      evidence: state.evidence + obs.weight * obs.share,
    },
    beta: clamp(obs.beta - MASTERY_CONFIG.kBeta * delta, -4, 4),
  };
};

const clamp = (x: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, x));
