import { MASTERY_CONFIG, type MasteryState, masteryProbability } from './mastery.js';

export interface CompetenceWeight {
  readonly code: string;
  readonly area: string;
  readonly weight: number;
}

export interface ReadinessPart {
  readonly value: number;
  readonly practiced: number;
  readonly total: number;
}

export interface Readiness {
  readonly overall: number;
  readonly practiced: number;
  readonly total: number;
  readonly byArea: readonly (ReadinessPart & { readonly area: string })[];
  /** Anteil der Simulationen der letzten 30 Tage, falls vorhanden */
  readonly simulationShare: number | null;
  readonly explanation: readonly string[];
}

const coverage = (s: MasteryState | undefined) =>
  Math.min(1, (s?.evidence ?? 0) / MASTERY_CONFIG.coverageEvidence);

const compute = (
  comps: readonly CompetenceWeight[],
  mastery: ReadonlyMap<string, MasteryState>,
): ReadinessPart => {
  let num = 0;
  let den = 0;
  let practiced = 0;
  for (const c of comps) {
    const s = mastery.get(c.code);
    if (s && s.evidence > 0) practiced++;
    num += c.weight * (s ? masteryProbability(s) : 0) * coverage(s);
    den += c.weight;
  }
  return { value: den > 0 ? num / den : 0, practiced, total: comps.length };
};

/**
 * Matura-Bereitschaft nach ADR-0008: gewichtete Beherrschung × Abdeckung.
 * Simulationen der letzten 30 Tage fließen mit 30 % ein.
 */
export const computeReadiness = (
  comps: readonly CompetenceWeight[],
  mastery: ReadonlyMap<string, MasteryState>,
  recentSimulationShare: number | null,
): Readiness => {
  const overall = compute(comps, mastery);
  const areas = [...new Set(comps.map((c) => c.area))];
  const byArea = areas.map((area) => ({
    area,
    ...compute(
      comps.filter((c) => c.area === area),
      mastery,
    ),
  }));
  const value =
    recentSimulationShare === null
      ? overall.value
      : 0.7 * overall.value + 0.3 * recentSimulationShare;

  const explanation = [`Du hast ${overall.practiced} von ${overall.total} Grundkompetenzen geübt.`];
  const weakest = [...byArea].sort((a, b) => a.value - b.value)[0];
  if (weakest && overall.practiced > 0) {
    explanation.push(
      `Am meisten Luft nach oben hast du in ${weakest.area} (${weakest.practiced} von ${weakest.total} Kompetenzen geübt).`,
    );
  }
  if (recentSimulationShare !== null)
    explanation.push(
      `Deine Simulationen der letzten 30 Tage (Ø ${Math.round(recentSimulationShare * 100)} %) zählen zu 30 %.`,
    );
  explanation.push('Der Wert ist eine Orientierung, keine Notenprognose.');
  return {
    overall: value,
    practiced: overall.practiced,
    total: overall.total,
    byArea,
    simulationShare: recentSimulationShare,
    explanation,
  };
};
