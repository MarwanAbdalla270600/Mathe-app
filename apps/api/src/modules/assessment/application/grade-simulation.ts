import type { Task } from '@mmp/content';
import type { SimulationItemResult, SimulationResultDto } from '@mmp/contracts';
import {
  AUSTRIAN_GRADE_LABELS,
  type AnswerInput,
  type EquivalenceChecker,
  type GradingScheme,
  type PartPoints,
  evaluateAnswer,
  gradeExam,
  isCompensationExamPossible,
} from '@mmp/domain';
import type { Blueprint } from '@mmp/content';
import { revealSolution } from '../../content/index.js';

export interface GradableItem {
  readonly taskId: string;
  readonly part: string;
  readonly task: Task;
}

type SelfAssessment = 'correct' | 'partial' | 'incorrect';

/**
 * Bewertet alle Teilaufgaben einer Simulation nach SRDP-Logik. Offene Antworten werden erst
 * durch die Selbsteinschätzung bepunktet – bis dahin ist die Note vorläufig.
 */
export const gradeSimulation = (
  blueprint: Blueprint,
  scheme: GradingScheme,
  items: readonly GradableItem[],
  answers: Readonly<Record<string, AnswerInput>>,
  checker: EquivalenceChecker,
  selfAssessments: Readonly<Record<string, SelfAssessment>> = {},
): Omit<SimulationResultDto, 'previous'> => {
  const results: SimulationItemResult[] = [];
  for (const item of items) {
    for (const sub of item.task.subtasks) {
      const key = `${item.taskId}/${sub.id}`;
      const answer = answers[key];
      const reveal = revealSolution(sub);
      const base = {
        key,
        taskId: item.taskId,
        subtaskId: sub.id,
        part: item.part,
        competences: sub.competences,
        maxScore: sub.points,
        solution: reveal.solution,
        correctAnswer: reveal.correctAnswer,
        correctOptions: reveal.correctOptions,
        sampleAnswer: reveal.sampleAnswer,
        correctConstruction: reveal.correctConstruction,
        selfAssessment: selfAssessments[key] ?? null,
      };
      if (!answer) {
        results.push({
          ...base,
          status: 'unanswered',
          score: 0,
          optionFeedback: {},
          mistake: null,
        });
        continue;
      }
      if (sub.response.kind === 'open') {
        const self = selfAssessments[key];
        const score = self === 'correct' ? sub.points : self === 'partial' ? sub.points / 2 : 0;
        const status = !self
          ? 'needs_self_assessment'
          : self === 'correct'
            ? 'correct'
            : self === 'partial'
              ? 'partially_correct'
              : 'incorrect';
        results.push({ ...base, status, score, optionFeedback: {}, mistake: null });
        continue;
      }
      const ev = evaluateAnswer(sub.response, answer, sub.points, sub.typicalMistakes, checker);
      const status =
        ev.status === 'correct'
          ? 'correct'
          : ev.status === 'partially_correct'
            ? 'partially_correct'
            : 'incorrect';
      results.push({
        ...base,
        status,
        score: ev.score,
        optionFeedback: { ...ev.optionFeedback },
        mistake: ev.mistake ? { description: ev.mistake.description, hint: ev.mistake.hint } : null,
      });
    }
  }

  const parts: Record<string, PartPoints> = {};
  for (const p of blueprint.parts) parts[p.id] = { points: 0, max: 0 };
  const byArea = new Map<string, { points: number; max: number }>();
  for (const r of results) {
    const part = parts[r.part] ?? { points: 0, max: 0 };
    parts[r.part] = { points: part.points + r.score, max: part.max + r.maxScore };
    const area = r.competences[0]?.split(' ')[0] ?? '?';
    const a = byArea.get(area) ?? { points: 0, max: 0 };
    byArea.set(area, { points: a.points + r.score, max: a.max + r.maxScore });
  }
  const graded = gradeExam(scheme, parts);
  return {
    grade: graded.grade,
    gradeLabel: AUSTRIAN_GRADE_LABELS[graded.grade],
    points: graded.points,
    maxPoints: graded.maxPoints,
    share: graded.share,
    explanation: [...graded.explanation],
    scheme: { label: scheme.label, official: scheme.official, validFromYear: scheme.validFromYear },
    compensationExamPossible: isCompensationExamPossible(graded.grade),
    provisional: results.some((r) => r.status === 'needs_self_assessment'),
    parts: blueprint.parts.map((p) => ({
      id: p.id,
      label: p.label,
      points: parts[p.id]!.points,
      max: parts[p.id]!.max,
    })),
    byArea: [...byArea].map(([area, v]) => ({ area, ...v })),
    items: results,
  };
};
