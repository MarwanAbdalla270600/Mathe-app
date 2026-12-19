import type { CompetenceProgress, Recommendation, StudyPlan } from '@mmp/contracts';
import type { CatalogCompetence } from '../../analytics/index.js';

const DAY_MS = 24 * 3600 * 1000;

export interface RecommendationInput {
  readonly progress: readonly CompetenceProgress[];
  readonly catalog: readonly CatalogCompetence[];
  readonly lastSimulationAt: Date | null;
  readonly now: Date;
}

/**
 * Regelbasierte, erklärbare Empfehlungen (keine Blackbox):
 * 1. fällige Wiederholungen, 2. Schwächen festigen, 3. nächste Kompetenz mit erfüllten Voraussetzungen,
 * 4. Simulation, wenn länger keine gemacht wurde.
 */
export const recommend = (input: RecommendationInput, limit = 5): Recommendation[] => {
  const { progress, now } = input;
  const byCode = new Map(progress.map((p) => [p.code, p]));
  const out: Recommendation[] = [];
  const practiced = progress.filter((p) => p.mastery !== null);

  if (practiced.length === 0) {
    out.push({
      kind: 'start',
      title: 'Starte mit einer gemischten Übung',
      reason: 'So lernen wir deinen Stand kennen und können dir gezielte Vorschläge machen.',
      competence: null,
      action: { type: 'practice', competence: null },
    });
  }

  const due = progress
    .filter((p) => p.due && new Date(p.due) <= now)
    .sort((a, b) => a.due!.localeCompare(b.due!));
  if (due.length) {
    out.push({
      kind: 'review',
      title: `${due.length} Wiederholung${due.length === 1 ? '' : 'en'} fällig`,
      reason: `Damit ${due
        .slice(0, 3)
        .map((d) => d.code)
        .join(
          ', ',
        )} nicht in Vergessenheit gerät – kurze Wiederholungen festigen das Gelernte am besten.`,
      competence: null,
      action: { type: 'review', competence: null },
    });
  }

  const weak = practiced
    .filter((p) => p.evidence >= 1 && p.mastery! < 0.5)
    .sort((a, b) => a.mastery! - b.mastery!);
  for (const w of weak.slice(0, 2)) {
    out.push({
      kind: 'weakness',
      title: `${w.code} festigen`,
      reason: `${w.description} – hier hast du ${w.correct} von ${w.attempts} Aufgaben gelöst.`,
      competence: w.code,
      action: { type: 'practice', competence: w.code },
    });
  }

  const ready = (c: CatalogCompetence) =>
    c.requires.every((r) => (byCode.get(r)?.mastery ?? 0) >= 0.6);
  // Noch nicht begonnene Kompetenzen in Lehrplan-Reihenfolge (frühe Schulstufen zuerst)
  const next = input.catalog
    .filter((c) => byCode.get(c.code)?.mastery === null && ready(c))
    .sort((a, b) => a.minGrade - b.minGrade);
  for (const n of next.slice(0, 2)) {
    out.push({
      kind: 'next',
      title: `Neu: ${n.code}`,
      reason: n.requires.length
        ? `Die Voraussetzungen (${n.requires.join(', ')}) beherrschst du schon – ${n.description}.`
        : `${n.description}.`,
      competence: n.code,
      // Neues zuerst verstehen: Theorie und Musterbeispiel, dann leichte Aufgaben (ADR-0022)
      action: { type: 'learn', competence: n.code },
    });
  }

  const sinceSim = input.lastSimulationAt
    ? (now.getTime() - input.lastSimulationAt.getTime()) / DAY_MS
    : Infinity;
  if (practiced.length >= 8 && sinceSim > 14) {
    out.push({
      kind: 'simulation',
      title: 'Zeit für eine Mini-Klausur',
      reason: input.lastSimulationAt
        ? `Deine letzte Simulation ist ${Math.floor(sinceSim)} Tage her. Unter Zeitdruck zeigt sich, was wirklich sitzt.`
        : 'Unter Zeitdruck zeigt sich, was wirklich sitzt – und du lernst das Prüfungsformat kennen.',
      competence: null,
      action: { type: 'simulation', competence: null },
    });
  }
  return out.slice(0, limit);
};

const MINUTES_PER_COMPETENCE = 40;

/**
 * Lernplan bis zur Matura: noch nicht sichere Kompetenzen werden – unter Beachtung der
 * Voraussetzungen und abwechselnd nach Inhaltsbereich – auf die Wochen verteilt. Die letzten
 * zwei Wochen sind für Simulationen und Wiederholung reserviert.
 */
export const buildStudyPlan = (input: {
  readonly progress: readonly CompetenceProgress[];
  readonly catalog: readonly CatalogCompetence[];
  readonly maturaDate: string | null;
  readonly weeklyMinutes: number | null;
  readonly now: Date;
}): StudyPlan => {
  const assumptions: string[] = [];
  const weeklyMinutes = input.weeklyMinutes && input.weeklyMinutes > 0 ? input.weeklyMinutes : 120;
  if (!input.weeklyMinutes)
    assumptions.push('Ohne Angabe im Profil planen wir mit 120 Minuten pro Woche.');
  const monday = startOfWeek(input.now);
  let weeksTotal = 12;
  if (input.maturaDate) {
    weeksTotal = Math.max(
      1,
      Math.ceil((new Date(input.maturaDate).getTime() - monday.getTime()) / (7 * DAY_MS)),
    );
  } else assumptions.push('Ohne Maturatermin im Profil zeigen wir die nächsten 12 Wochen.');
  weeksTotal = Math.min(weeksTotal, 52);

  const mastery = new Map(input.progress.map((p) => [p.code, p]));
  const open = input.catalog.filter((c) => {
    const p = mastery.get(c.code);
    return !p || p.mastery === null || p.mastery < 0.75 || p.uncertain;
  });
  // Reihenfolge: Voraussetzungen zuerst (Katalogreihenfolge respektiert sie), Bereiche abwechselnd
  const areas = [...new Set(open.map((c) => c.area))];
  const queues = areas.map((a) => open.filter((c) => c.area === a));
  const ordered: CatalogCompetence[] = [];
  while (queues.some((q) => q.length))
    for (const q of queues) if (q.length) ordered.push(q.shift()!);

  const learningWeeks = Math.max(1, weeksTotal - (weeksTotal > 3 ? 2 : 0));
  const perWeek = Math.max(1, Math.floor(weeklyMinutes / MINUTES_PER_COMPETENCE));
  if (ordered.length > perWeek * learningWeeks)
    assumptions.push(
      `Für alle offenen Kompetenzen bräuchtest du etwa ${Math.ceil((ordered.length * MINUTES_PER_COMPETENCE) / learningWeeks)} Minuten pro Woche – der Plan priorisiert daher.`,
    );

  const descriptions = new Map(input.catalog.map((c) => [c.code, c.description]));
  const weeks: StudyPlan['weeks'] = [];
  for (let w = 0; w < weeksTotal; w++) {
    const start = new Date(monday.getTime() + w * 7 * DAY_MS);
    const finalPhase = w >= learningWeeks;
    const focus = finalPhase ? [] : ordered.slice(w * perWeek, (w + 1) * perWeek);
    const activities = finalPhase
      ? [
          'Vollständige Klausur simulieren',
          'Fällige Wiederholungen erledigen',
          'Schwächen aus der Simulation gezielt üben',
        ]
      : [
          ...focus.map((f) => `${f.code} üben`),
          'Fällige Wiederholungen erledigen',
          ...((w + 1) % 4 === 0 ? ['Mini-Klausur (45 min) schreiben'] : []),
        ];
    weeks.push({
      weekStart: start.toISOString().slice(0, 10),
      label: `Woche ${w + 1}`,
      minutes: weeklyMinutes,
      focus: focus.map((f) => ({ code: f.code, description: descriptions.get(f.code) ?? '' })),
      activities,
    });
  }
  return { maturaDate: input.maturaDate, weeklyMinutes, assumptions, weeks };
};

const startOfWeek = (d: Date): Date => {
  const x = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()));
  const dow = (x.getUTCDay() + 6) % 7;
  return new Date(x.getTime() - dow * DAY_MS);
};
