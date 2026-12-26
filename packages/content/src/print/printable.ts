import type { Figure, Subtask, Task } from '../task-schema.js';

/** Eine aufgelistete Aussage bzw. ein Element, zu dem etwas anzugeben ist. */
export interface PrintableItem {
  readonly label: string;
  readonly text: string;
}

/**
 * Wie die Teilaufgabe auf Papier beantwortet wird:
 * - `free`: freie Antwort auf Linien
 * - `gaps`: je Lücke (1), (2), … eine Antwortzeile
 * - `list`: zu jedem aufgelisteten Element eine Antwortzeile (aus Zuordnungen)
 * - `statements`: Aussagen beurteilen und die Entscheidung begründen (aus Mehrfachauswahl)
 */
export type PrintLayout = 'free' | 'gaps' | 'list' | 'statements';

export interface PrintableSubtask {
  readonly id: string;
  readonly label: string;
  readonly prompt: string;
  readonly figures: readonly Figure[];
  readonly points: number;
  readonly layout: PrintLayout;
  readonly items: readonly PrintableItem[];
  /** Anzahl der Antwortlinien unter der Angabe (bei `gaps`/`list` je Element eine) */
  readonly answerLines: number;
  /** Lösung in Kurzform für das Lösungsblatt */
  readonly answer: readonly PrintableItem[];
  readonly solution: string;
  readonly scoring: string;
}

export interface PrintableTask {
  readonly title: string;
  readonly context: string | null;
  readonly contextFigures: readonly Figure[];
  readonly subtasks: readonly PrintableSubtask[];
}

const LETTERS = 'ABCDEFGHIJ';

/** Hinweise auf das Auswahlformat („[1 aus 5]“, „aus A bis F“) – auf Papier ohne Auswahl sinnlos. */
const stripFormatNotes = (s: string): string =>
  s
    .replace(/\s*\[\s*\d+\s*(aus|zu)\s*\d+\s*\]/g, '')
    .replace(/\s*\(?\baus [A-J] bis [A-J]\)?/g, '')
    .replace(/\s*durch Auswahl\b[^,.]*?(\s+so\b|(?=[,.]))/g, (_, so?: string) => (so ? ' so' : ''));

/** Adjektive, die nur zwischen Auswahlmöglichkeiten unterscheiden („die zutreffende Formel“ → „die Formel“). */
const stripChoiceAdjectives = (s: string): string =>
  s.replace(
    /\b(die|den|der|das|dem|des|diejenigen?|denjenigen|dasjenige)\s+(?:zutreffend|richtig)(?:e|en|er|es)?\s+/g,
    '$1 ',
  );

/** Gegenstände, die nur mit vorgegebenen Möglichkeiten Sinn ergeben („die Aussage“, „die Begründung“). */
const CHOICE_OBJECT =
  /\b(Aussagen?|Begründung|Interpretation|Beschreibungen?)\b|^(die|eine)\s+(Darstellung|Angabe)$/;

/** Kommt eine Option als Satz daher (Aussage) statt als Zahl, Term oder kurze Angabe? */
export const isStatement = (text: string): boolean => {
  const words = text
    .replace(/\$[^$]*\$/g, ' ')
    .split(/\s+/)
    .filter((w) => /\p{L}{2,}/u.test(w));
  return words.length >= 4;
};

/** Aufforderungen, die schon ohne Auswahl eine Antwort verlangen */
const IMPERATIVE =
  /\b(Berechnen|Geben|Ermitteln|Bestimmen|Begründen|Zeigen|Interpretieren|Beschreiben|Erklären|Stellen) Sie\b/;
const CROSS_SENTENCE = /\s*Kreuzen Sie\s+[^]*?\s+an\s*\./;

/** Gegenstand von „Kreuzen Sie … an.“ (ohne Auswahl-Adjektive), sonst `null`. */
const crossObject = (prompt: string): string | null => {
  const m = /Kreuzen Sie\s+([^]*?)\s+an\s*[,.]/.exec(prompt);
  return m ? stripChoiceAdjectives(m[1]!).trim() : null;
};

/** Ersetzt „Kreuzen Sie … an.“ durch eine Aufforderung ohne Auswahl. */
const rewriteCross = (prompt: string, justify: boolean): string | null => {
  const re = /Kreuzen Sie\s+([^]*?)\s+an(\s*[,.])/;
  const m = re.exec(prompt);
  if (m) {
    const object = justify ? m[1]! : stripChoiceAdjectives(m[1]!);
    const withReason = justify && !/Begründung/.test(object);
    const end = withReason
      ? ' und begründen Sie Ihre Entscheidung.'
      : m[2]!.trim() === ','
        ? ','
        : '.';
    // Ersetzung als Funktion: `$` in Formeln darf nicht als Muster gelten
    return prompt.replace(re, () => `Geben Sie ${object} an${end}`);
  }
  if (/Kreuzen Sie an\b/.test(prompt))
    return (
      prompt.replace(/Kreuzen Sie an\b/, () => 'Geben Sie an') +
      (justify ? ' Begründen Sie Ihre Entscheidung.' : '')
    );
  return null;
};

/** „Ordnen Sie den vier Größen jeweils den Wert zu.“ → „Geben Sie zu den vier Größen jeweils den Wert an.“ */
const rewriteMatching = (prompt: string): string => {
  const re = /Ordnen Sie\s+([^]*?)\s+zu(\s*[,.])/;
  return re.test(prompt)
    ? prompt.replace(
        re,
        (_, rest: string, end: string) =>
          `Geben Sie zu ${stripChoiceAdjectives(rest)} an${end.trim()}`,
      )
    : `${prompt}\n\nGeben Sie zu jedem der folgenden Elemente die passende Antwort an.`;
};

const pts = (p: number) => `${String(p).replace('.', ',')} ${p === 1 ? 'Punkt' : 'Punkte'}`;
/** Bewertung für die Papierfassung (der Originalschlüssel spricht vom Ankreuzen). */
const PAPER_SCORING: Record<'free' | 'statements' | 'gaps' | 'list', (p: number) => string> = {
  free: (p) => `${pts(p)} für die richtige Antwort mit nachvollziehbarem Lösungsweg.`,
  statements: (p) =>
    `${pts(p)}, wenn genau die zutreffenden Aussagen angegeben und nachvollziehbar begründet sind.`,
  gaps: (p) => `${pts(p)}, wenn alle Lücken richtig ergänzt sind.`,
  list: (p) => `${pts(p)}, wenn alle Angaben richtig sind.`,
};

const linesFor = (points: number) => Math.min(10, 3 + 2 * Math.ceil(points));

/**
 * Wandelt eine Teilaufgabe in eine Papierfassung mit freier Antwort um: Auswahlmöglichkeiten
 * entfallen. Nur wo die Möglichkeiten selbst die Frage sind (Aussagen beurteilen, „die beiden …“),
 * bleiben sie als Liste stehen – dann wird eine Begründung verlangt.
 */
export const toPrintableSubtask = (s: Subtask): PrintableSubtask => {
  const base = {
    id: s.id,
    label: s.label,
    figures: s.figures,
    points: s.points,
    solution: s.solution,
    scoring: s.scoring,
  };
  const prompt = stripFormatNotes(s.prompt);
  const r = s.response;
  switch (r.kind) {
    case 'multiple_choice': {
      const correct = r.options.filter((o) => r.correct.includes(o.id));
      const negated = /\*\*nicht\*\*|nicht zutreffend/.test(prompt);
      const object = crossObject(prompt);
      // „Berechnen/Begründen Sie … Kreuzen Sie das zutreffende Ergebnis an.“ → die Aufforderung
      // davor ist schon eine offene Frage; der Ankreuz-Satz entfällt.
      const redundant =
        r.select === 1 &&
        !negated &&
        object !== null &&
        /^(das|die) (Ergebnis|Antwort|Begründung)$/.test(object) &&
        IMPERATIVE.test(prompt.replace(CROSS_SENTENCE, ''));
      // Offene Frage ganz ohne „Kreuzen Sie …“
      const openQuestion =
        redundant || (object === null && !/Kreuzen Sie/.test(prompt) && IMPERATIVE.test(prompt));
      const statements =
        !openQuestion &&
        (r.select > 1 ||
          negated ||
          (object !== null && CHOICE_OBJECT.test(object)) ||
          r.options.filter((o) => isStatement(o.text)).length * 2 >= r.options.length);
      if (!statements) {
        const rewritten = redundant
          ? prompt.replace(CROSS_SENTENCE, '').trim()
          : rewriteCross(prompt, false);
        return {
          ...base,
          prompt: rewritten ?? (openQuestion ? prompt : `${prompt}\n\nGeben Sie das Ergebnis an.`),
          scoring: PAPER_SCORING.free(s.points),
          layout: 'free',
          items: [],
          answerLines: linesFor(s.points),
          answer: correct.map((o) => ({ label: '', text: o.text })),
        };
      }
      const label = (id: string) => LETTERS[r.options.findIndex((o) => o.id === id)] ?? id;
      return {
        ...base,
        prompt:
          rewriteCross(prompt, true) ??
          `${prompt}\n\nBeurteilen Sie die folgenden Aussagen und begründen Sie Ihre Entscheidung.`,
        layout: 'statements',
        scoring: PAPER_SCORING.statements(s.points),
        items: r.options.map((o, i) => ({ label: LETTERS[i] ?? String(i + 1), text: o.text })),
        answerLines: Math.max(3, linesFor(s.points) - 2),
        answer: correct.map((o) => ({ label: label(o.id), text: o.text })),
      };
    }
    case 'gap_fill':
      return {
        ...base,
        prompt,
        layout: 'gaps',
        scoring: PAPER_SCORING.gaps(s.points),
        items: r.gaps.map((_, i) => ({ label: `(${i + 1})`, text: '' })),
        answerLines: r.gaps.length,
        answer: r.gaps.map((g, i) => ({
          label: `(${i + 1})`,
          text: g.options.find((o) => o.id === g.correct)?.text ?? '',
        })),
      };
    case 'matching':
      return {
        ...base,
        prompt: rewriteMatching(prompt),
        layout: 'list',
        scoring: PAPER_SCORING.list(s.points),
        items: r.left.map((l, i) => ({ label: String(i + 1), text: l.text })),
        answerLines: r.left.length,
        answer: r.left.map((l, i) => ({
          label: String(i + 1),
          text: r.right.find((x) => x.id === r.correct[l.id])?.text ?? '',
        })),
      };
    case 'math_input':
      return {
        ...base,
        prompt,
        layout: 'free',
        items: [],
        answerLines: linesFor(s.points),
        answer: [{ label: '', text: `$${r.answer}${r.unit ? `\\,\\text{${r.unit}}` : ''}$` }],
      };
    case 'open':
      return {
        ...base,
        prompt,
        layout: 'free',
        items: [],
        answerLines: linesFor(s.points) + 2,
        answer: [{ label: '', text: r.sampleAnswer }],
      };
    case 'construction':
      return {
        ...base,
        prompt,
        layout: 'free',
        items: [],
        answerLines: 2,
        answer:
          r.mode === 'line'
            ? [
                {
                  label: '',
                  text: `Gerade durch ${r.target.map((p) => `$(${p.x} \\mid ${p.y})$`).join(' und ')}`,
                },
              ]
            : r.mode === 'interval'
              ? [
                  {
                    label: '',
                    text: `Bereich von $x = ${Math.min(...r.target.map((p) => p.x))}$ bis $x = ${Math.max(...r.target.map((p) => p.x))}$`,
                  },
                ]
              : r.target.map((p, i) => ({ label: `P${i + 1}`, text: `$(${p.x} \\mid ${p.y})$` })),
      };
  }
};

export const toPrintableTask = (t: Task): PrintableTask => ({
  title: t.title,
  context: t.context ? stripFormatNotes(t.context) : null,
  contextFigures: t.contextFigures,
  subtasks: t.subtasks.map(toPrintableSubtask),
});

/** Wie gut lässt sich die Aufgabe ohne Auswahl stellen? 1 = ganz frei, 0 = nur als Aussagenliste. */
export const openness = (t: Task): number => {
  const subs = t.subtasks.map(toPrintableSubtask);
  return subs.filter((s) => s.layout !== 'statements').length / subs.length;
};
