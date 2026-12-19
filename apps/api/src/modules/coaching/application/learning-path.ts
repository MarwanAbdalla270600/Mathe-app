import type { CompetenceProgress, LearningPath } from '@mmp/contracts';
import {
  LEARNING_STAGES,
  type LearningStage,
  isPassLevel,
  learningStage,
  levelForStage,
  pathOrder,
} from '@mmp/domain';
import type { CatalogCompetence } from '../../analytics/index.js';

/** Ab diesem Anteil (Grundkompetenzen auf Bestehens-Niveau) beginnt die Phase „tiefe“ */
export const DEPTH_PHASE_FROM = 0.8;

const rank = (s: LearningStage) => LEARNING_STAGES.indexOf(s);

const REASONS: Readonly<Record<LearningStage, string>> = {
  verstehen:
    'Neu für dich – lies die Theorie und das Musterbeispiel, dann starte mit leichten Aufgaben.',
  grundlagen: 'Du hast angefangen. Festige die Grundlagen mit leichten Aufgaben.',
  matura: 'Die Grundlagen sitzen. Jetzt Aufgaben auf Matura-Niveau.',
  anwenden:
    'Auf Matura-Niveau bist du sicher. Wende es in Textaufgaben an – das bringt die besseren Noten.',
  sicher: 'Sitzt. Kurze Wiederholungen halten es frisch.',
};

/**
 * Lernpfad mit der Strategie „erst Breite, dann Tiefe“ (ADR-0022): Für eine positive Note zählen
 * Grundkompetenzen auf Matura-Niveau in allen Bereichen. Deshalb bringen wir zuerst jede
 * Kompetenz dorthin (laufende vor neuen, Voraussetzungen zuerst). Danach folgen die Textaufgaben,
 * die für Gut und Sehr gut nötig sind.
 */
export const buildLearningPath = (
  exam: string,
  catalog: readonly CatalogCompetence[],
  progress: readonly CompetenceProgress[],
): LearningPath => {
  const byCode = new Map(progress.map((p) => [p.code, p]));
  const stageOf = (code: string): LearningStage => {
    const p = byCode.get(code);
    return p ? learningStage(p) : 'verstehen';
  };
  const ordered = pathOrder(catalog);
  const entries = ordered.map((c) => ({
    c,
    stage: stageOf(c.code),
    locked: c.requires.some((r) => byCode.has(r) && rank(stageOf(r)) < rank('matura')),
  }));

  const passed = entries.filter((e) => isPassLevel(e.stage)).length;
  const passCoverage = entries.length ? passed / entries.length : 0;
  const phase = passCoverage >= DEPTH_PHASE_FROM ? 'tiefe' : 'breite';

  const open = entries.filter((e) => !e.locked);
  const pick =
    phase === 'breite'
      ? (open.find((e) => e.stage === 'grundlagen' || e.stage === 'matura') ??
        open.find((e) => e.stage === 'verstehen'))
      : (open.find((e) => e.stage === 'anwenden') ?? open.find((e) => !isPassLevel(e.stage)));

  const areas = [...new Set(ordered.map((c) => c.area))].map((area) => ({
    area,
    competences: entries
      .filter((e) => e.c.area === area)
      .map((e) => ({
        code: e.c.code,
        description: e.c.description,
        chapter: e.c.chapter,
        stage: e.stage,
        mastery: byCode.get(e.c.code)?.mastery ?? null,
        locked: e.locked,
      })),
  }));

  return {
    exam,
    phase,
    passCoverage,
    next: pick
      ? {
          competence: pick.c.code,
          description: pick.c.description,
          chapter: pick.c.chapter,
          stage: pick.stage,
          level: levelForStage(pick.stage),
          reason: REASONS[pick.stage],
        }
      : null,
    areas,
  };
};
