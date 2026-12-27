import type { AnswerInput, ResponseSpec, TypicalMistake } from './response.js';

/** Port: mathematische Gleichwertigkeit (Adapter: @mmp/math mit Compute Engine). */
export interface EquivalenceChecker {
  check(
    expected: string,
    actual: string,
    options: { tolerance?: number | undefined; unit?: string | undefined },
  ): 'equivalent' | 'not_equivalent' | 'invalid';
}

export type OptionFeedback = 'correct' | 'incorrect' | 'missed';

export interface Evaluation {
  /** `invalid`: Eingabe nicht auswertbar (z. B. unvollständiger Term) – zählt nicht als Versuch */
  readonly status: 'correct' | 'partially_correct' | 'incorrect' | 'invalid' | 'self_assessed';
  readonly score: number;
  readonly maxScore: number;
  /** Rückmeldung pro Option (MC: optionId, Lückentext: gapId:optionId, Zuordnung: leftId) */
  readonly optionFeedback: Readonly<Record<string, OptionFeedback>>;
  readonly mistake: TypicalMistake | null;
  readonly message: string | null;
}

const result = (
  status: Evaluation['status'],
  maxScore: number,
  extra: Partial<Pick<Evaluation, 'optionFeedback' | 'mistake' | 'message' | 'score'>> = {},
): Evaluation => ({
  status,
  maxScore,
  score: extra.score ?? (status === 'correct' ? maxScore : 0),
  optionFeedback: extra.optionFeedback ?? {},
  mistake: extra.mistake ?? null,
  message: extra.message ?? null,
});

const sameSet = (a: readonly string[], b: readonly string[]) =>
  a.length === b.length && a.every((x) => b.includes(x));

/**
 * Bewertet eine Teilaufgabe nach SRDP-Logik: Geschlossene Formate (Multiple Choice, Lückentext,
 * Zuordnung) sind nur bei vollständig richtiger Lösung gelöst – wie bei der Matura gibt es keine Teilpunkte.
 */
export const evaluateAnswer = (
  spec: ResponseSpec,
  answer: AnswerInput,
  points: number,
  mistakes: readonly TypicalMistake[],
  checker: EquivalenceChecker,
): Evaluation => {
  if (spec.kind !== answer.kind)
    return result('invalid', points, { message: 'Das Antwortformat passt nicht zur Aufgabe.' });

  switch (spec.kind) {
    case 'multiple_choice': {
      const selected = (answer as Extract<AnswerInput, { kind: 'multiple_choice' }>).selected;
      if (selected.length === 0)
        return result('invalid', points, { message: 'Bitte kreuze eine Antwort an.' });
      if (selected.length > spec.select)
        return result('invalid', points, {
          message: `Bitte kreuze höchstens ${spec.select} Antworten an.`,
        });
      const feedback: Record<string, OptionFeedback> = {};
      for (const id of selected) feedback[id] = spec.correct.includes(id) ? 'correct' : 'incorrect';
      for (const id of spec.correct) if (!selected.includes(id)) feedback[id] = 'missed';
      const correct = sameSet(selected, spec.correct);
      const mistake = correct
        ? null
        : (mistakes.find((m) => m.match && selected.includes(m.match)) ?? null);
      return result(correct ? 'correct' : 'incorrect', points, {
        optionFeedback: feedback,
        mistake,
      });
    }

    case 'gap_fill': {
      const selected = (answer as Extract<AnswerInput, { kind: 'gap_fill' }>).selected;
      if (spec.gaps.some((g) => !selected[g.id]))
        return result('invalid', points, { message: 'Bitte fülle alle Lücken aus.' });
      const feedback: Record<string, OptionFeedback> = {};
      let allCorrect = true;
      for (const gap of spec.gaps) {
        const chosen = selected[gap.id]!;
        const ok = chosen === gap.correct;
        allCorrect &&= ok;
        feedback[`${gap.id}:${chosen}`] = ok ? 'correct' : 'incorrect';
        if (!ok) feedback[`${gap.id}:${gap.correct}`] = 'missed';
      }
      const keys = spec.gaps.map((g) => `${g.id}:${selected[g.id]}`);
      const mistake = allCorrect
        ? null
        : (mistakes.find((m) => m.match && keys.includes(m.match)) ?? null);
      return result(allCorrect ? 'correct' : 'incorrect', points, {
        optionFeedback: feedback,
        mistake,
      });
    }

    case 'matching': {
      const assignment = (answer as Extract<AnswerInput, { kind: 'matching' }>).assignment;
      if (spec.left.some((l) => !assignment[l.id]))
        return result('invalid', points, { message: 'Bitte ordne jedem Element etwas zu.' });
      const feedback: Record<string, OptionFeedback> = {};
      for (const l of spec.left)
        feedback[l.id] = assignment[l.id] === spec.correct[l.id] ? 'correct' : 'incorrect';
      const correct = Object.values(feedback).every((f) => f === 'correct');
      return result(correct ? 'correct' : 'incorrect', points, { optionFeedback: feedback });
    }

    case 'math_input': {
      const latex = (answer as Extract<AnswerInput, { kind: 'math_input' }>).latex.trim();
      if (!latex) return result('invalid', points, { message: 'Bitte gib eine Antwort ein.' });
      const opts = { tolerance: spec.tolerance, unit: spec.unit };
      let sawValid = false;
      for (const expected of [spec.answer, ...spec.alsoAccepted]) {
        const verdict = checker.check(expected, latex, opts);
        if (verdict === 'equivalent') return result('correct', points);
        if (verdict === 'not_equivalent') sawValid = true;
      }
      if (!sawValid)
        return result('invalid', points, {
          message: 'Die Eingabe ist kein vollständiger mathematischer Ausdruck.',
        });
      const mistake =
        mistakes.find((m) => m.match && checker.check(m.match, latex, opts) === 'equivalent') ??
        null;
      return result('incorrect', points, { mistake });
    }

    case 'open': {
      const a = answer as Extract<AnswerInput, { kind: 'open' }>;
      if (!a.text.trim())
        return result('invalid', points, { message: 'Bitte schreib deine Antwort auf.' });
      // Offene Antworten bewerten Schüler:innen selbst anhand der Musterlösung.
      if (!a.selfAssessment)
        return result('self_assessed', points, {
          message: 'Vergleiche deine Antwort mit der Musterlösung.',
        });
      const score =
        a.selfAssessment === 'correct' ? points : a.selfAssessment === 'partial' ? points / 2 : 0;
      const status =
        a.selfAssessment === 'correct'
          ? 'correct'
          : a.selfAssessment === 'partial'
            ? 'partially_correct'
            : 'incorrect';
      return result(status, points, { score });
    }

    case 'construction': {
      const placed = (answer as Extract<AnswerInput, { kind: 'construction' }>).points;
      if (placed.length < spec.target.length)
        return result('invalid', points, {
          message:
            spec.mode === 'line'
              ? 'Bitte setze zwei Punkte, durch die die Gerade verläuft.'
              : spec.mode === 'interval'
                ? 'Bitte markiere beide Grenzen des Bereichs.'
                : `Bitte setze ${spec.target.length} Punkt(e).`,
        });
      const hit = [spec.target, ...(spec.alternatives ?? [])].some((target) =>
        constructionHit({ ...spec, target }, placed),
      );
      return result(hit ? 'correct' : 'incorrect', points);
    }
  }
};

interface Pt {
  readonly x: number;
  readonly y: number;
}

/** Abstand eines Punkts zur Geraden durch a und b (a ≠ b). */
export const distanceToLine = (p: Pt, a: Pt, b: Pt): number => {
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const len = Math.hypot(dx, dy);
  if (len === 0) return Math.hypot(p.x - a.x, p.y - a.y);
  return Math.abs(dy * (p.x - a.x) - dx * (p.y - a.y)) / len;
};

/** Prüft gesetzte Punkte gegen das Ziel einer Konstruktionsaufgabe. */
export const constructionHit = (
  spec: Extract<ResponseSpec, { kind: 'construction' }>,
  placed: readonly Pt[],
): boolean => {
  const tol = spec.tolerance + 1e-9;
  // Verschieden skalierte Achsen: y so strecken, dass die y-Toleranz der x-Toleranz entspricht
  if (spec.toleranceY !== undefined && spec.toleranceY > 0 && spec.toleranceY !== spec.tolerance) {
    const k = spec.tolerance / spec.toleranceY;
    const scale = (p: Pt): Pt => ({ x: p.x, y: p.y * k });
    return constructionHit(
      {
        ...spec,
        toleranceY: undefined,
        target: spec.target.map(scale),
        ...(spec.alternatives ? { alternatives: spec.alternatives.map((a) => a.map(scale)) } : {}),
      },
      placed.map(scale),
    );
  }
  if (spec.mode === 'line') {
    const [a, b] = placed.slice(-2) as [Pt, Pt];
    if (!a || !b || Math.hypot(a.x - b.x, a.y - b.y) < 1e-9) return false;
    return spec.target.every((t) => distanceToLine(t, a, b) <= tol);
  }
  if (spec.mode === 'interval') {
    const got = placed
      .slice(-2)
      .map((p) => p.x)
      .sort((u, v) => u - v);
    const want = spec.target.map((p) => p.x).sort((u, v) => u - v);
    return got.length === want.length && want.every((w, i) => Math.abs(w - got[i]!) <= tol);
  }
  const remaining = [...placed];
  return spec.target.every((t) => {
    const idx = remaining.findIndex((p) => Math.hypot(p.x - t.x, p.y - t.y) <= tol);
    if (idx < 0) return false;
    remaining.splice(idx, 1);
    return true;
  });
};
