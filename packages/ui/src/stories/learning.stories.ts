import { type Meta, type StoryObj, moduleMetadata } from '@storybook/angular';
import {
  Achievement,
  BarChart,
  Button,
  CompetenceHeatmap,
  DataTable,
  FunctionPlot,
  GapFill,
  HintBox,
  MarkdownMath,
  MathFormula,
  MathInput,
  Matching,
  MultipleChoice,
  ProgressChart,
  SolutionSteps,
  TaskCard,
  Timer,
} from '../index';

const meta: Meta = {
  title: 'Lernen',
  decorators: [
    moduleMetadata({
      imports: [
        Achievement,
        BarChart,
        Button,
        CompetenceHeatmap,
        DataTable,
        FunctionPlot,
        GapFill,
        HintBox,
        MarkdownMath,
        MathFormula,
        MathInput,
        Matching,
        MultipleChoice,
        ProgressChart,
        SolutionSteps,
        TaskCard,
        Timer,
      ],
    }),
  ],
};
export default meta;
type Story = StoryObj;

export const Aufgabenkarte: Story = {
  render: () => ({
    props: { answer: '' },
    template: `
      <mmp-task-card heading="Lineare Gleichung lösen" area="AG" [competences]="['AG 2.2']" [difficulty]="2" [minutes]="3" [aids]="['FORMELSAMMLUNG']">
        <mmp-markdown content="Gegeben ist die Gleichung $3x - 7 = 2(x + 4)$ mit $x \\in \\mathbb{R}$.\n\nBerechnen Sie die Lösung dieser Gleichung." />
        <mmp-math-input class="mt-4 max-w-sm" [(value)]="answer" hint="Gib nur den Wert von x ein." />
        <ng-container taskActions><button mmpButton>Antwort prüfen</button><button mmpButton variant="ghost">Überspringen</button></ng-container>
      </mmp-task-card>
      <p class="mt-4 text-sm text-fg-muted">LaTeX-Ausgabe: <code>{{ answer }}</code></p>`,
  }),
};

export const MultipleChoiceZweiAusFuenf: Story = {
  name: 'Multiple Choice („2 aus 5“)',
  render: () => ({
    props: {
      selected: [],
      options: [
        { id: 'A', text: 'Die Funktion $f$ ist im Intervall $[0; 2]$ streng monoton steigend.' },
        { id: 'B', text: 'Die Funktion $f$ hat an der Stelle $x = 1$ eine Nullstelle.' },
        { id: 'C', text: '$f(0) = 3$' },
        { id: 'D', text: 'Der Graph von $f$ ist eine Gerade.' },
        { id: 'E', text: 'Die Steigung von $f$ beträgt $-2$.' },
      ],
    },
    template: `<mmp-multiple-choice [options]="options" [select]="2" [(selected)]="selected" />`,
  }),
};

export const MultipleChoiceMitAuswertung: Story = {
  name: 'Multiple Choice mit Auswertung',
  render: () => ({
    props: {
      options: [
        { id: 'A', text: '$k = 2$' },
        { id: 'B', text: '$k = -2$' },
        { id: 'C', text: '$k = 0{,}5$' },
        { id: 'D', text: '$k = 3$' },
        { id: 'E', text: '$k = -0{,}5$' },
        { id: 'F', text: '$k = 1$' },
      ],
      feedback: { A: 'incorrect', B: 'missed' },
    },
    template: `<mmp-multiple-choice [options]="options" [select]="1" [selected]="['A']" [disabled]="true" [feedback]="feedback" />`,
  }),
};

export const Lueckentext: Story = {
  name: 'Lückentext (Satzergänzung)',
  render: () => ({
    props: {
      gaps: [
        {
          id: '1',
          options: [
            { id: 'a', text: 'positiv' },
            { id: 'b', text: 'negativ' },
            { id: 'c', text: 'null' },
          ],
        },
        {
          id: '2',
          options: [
            { id: 'a', text: 'einen Hochpunkt' },
            { id: 'b', text: 'einen Tiefpunkt' },
            { id: 'c', text: 'einen Wendepunkt' },
          ],
        },
      ],
    },
    template: `
      <mmp-markdown content="Wenn die zweite Ableitung an der Stelle $x_0$ __(1)__ ist und $f'(x_0) = 0$ gilt, dann hat $f$ an der Stelle $x_0$ __(2)__." />
      <mmp-gap-fill class="mt-4 block" [gaps]="gaps" />`,
  }),
};

export const Zuordnung: Story = {
  render: () => ({
    props: {
      left: [
        { id: '1', text: '$f(x) = 2x + 1$' },
        { id: '2', text: '$f(x) = x^2$' },
        { id: '3', text: '$f(x) = 2^x$' },
        { id: '4', text: '$f(x) = \\frac{1}{x}$' },
      ],
      right: [
        { id: 'A', text: 'lineare Funktion' },
        { id: 'B', text: 'quadratische Funktion' },
        { id: 'C', text: 'Exponentialfunktion' },
        { id: 'D', text: 'indirekte Proportionalität' },
        { id: 'E', text: 'Sinusfunktion' },
        { id: 'F', text: 'konstante Funktion' },
      ],
    },
    template: `<mmp-matching [left]="left" [right]="right" />`,
  }),
};

export const Funktionsgraph: Story = {
  name: 'Funktionsgraph mit Schiebereglern',
  render: () => ({
    props: {
      k: 1,
      d: 0,
      fns: (k: number, d: number) => [
        { label: 'f(x) = k·x + d', fn: (x: number) => k * x + d },
        { label: 'g(x) = x²', fn: (x: number) => x * x, dashed: true },
      ],
    },
    template: `
      <div class="grid max-w-xl gap-3">
        <label class="flex items-center gap-3 text-sm">k = {{ k }} <input type="range" min="-3" max="3" step="0.5" [value]="k" (input)="k = +$any($event.target).value" class="flex-1" /></label>
        <label class="flex items-center gap-3 text-sm">d = {{ d }} <input type="range" min="-3" max="3" step="0.5" [value]="d" (input)="d = +$any($event.target).value" class="flex-1" /></label>
        <mmp-function-plot [functions]="fns(k, d)" [points]="[{ x: 0, y: d, label: '(0 | d)' }]" [description]="'Gerade mit Steigung ' + k + ' und Achsenabschnitt ' + d + ' sowie Normalparabel'" />
      </div>`,
  }),
};

export const DiagrammUndTabelle: Story = {
  name: 'Diagramm und Tabelle',
  render: () => ({
    props: {
      data: [0, 1, 2, 3, 4, 5].map((k) => ({
        label: String(k),
        value: [0.168, 0.36, 0.309, 0.132, 0.028, 0.002][k] ?? 0,
      })),
    },
    template: `
      <mmp-bar-chart [data]="data" description="Binomialverteilung mit n = 5 und p = 0,3" caption="Binomialverteilung, n = 5, p = 0,3" />
      <mmp-data-table class="mt-4 block" caption="Wertetabelle" [columns]="['k', 'P(X = k)']" [rows]="[[0, 0.16807], [1, 0.36015], [2, 0.3087]]" />`,
  }),
};

export const HinweiseUndLoesungsweg: Story = {
  name: 'Hinweise und Lösungsweg',
  render: () => ({
    props: {
      hints: [
        'Lösen Sie zuerst die Klammer auf.',
        'Nach dem Ausmultiplizieren: $3x - 7 = 2x + 8$.',
      ],
      solution: '$$3x - 7 = 2x + 8 \\quad | -2x$$\n$$x - 7 = 8 \\quad | +7$$\n$$x = 15$$',
    },
    template: `
      <div class="grid max-w-xl gap-4">
        <mmp-hint-box [hints]="hints" />
        <mmp-solution-steps [solution]="solution" />
      </div>`,
  }),
};

export const PruefungsTimer: Story = {
  name: 'Timer',
  render: () => ({
    props: { deadline: new Date(Date.now() + 9 * 60 * 1000 + 5000) },
    template: `<mmp-timer [deadline]="deadline" />`,
  }),
};

export const KompetenzHeatmap: Story = {
  render: () => ({
    props: {
      cells: [
        ...['AG 1.1', 'AG 1.2', 'AG 2.1', 'AG 2.2', 'AG 2.3', 'AG 3.1', 'AG 3.2', 'AG 4.1'].map(
          (code, i) => ({
            code,
            area: 'AG',
            description: 'Grundkompetenz ' + code,
            mastery: [0.9, 0.8, 0.55, 0.3, null, 0.75, 0.62, 0.2][i] ?? null,
          }),
        ),
        ...['FA 1.1', 'FA 1.2', 'FA 2.1', 'FA 2.2', 'FA 3.1', 'FA 5.1'].map((code, i) => ({
          code,
          area: 'FA',
          description: 'Grundkompetenz ' + code,
          mastery: [0.85, 0.4, null, 0.66, 0.92, 0.18][i] ?? null,
        })),
        ...['AN 1.1', 'AN 1.3', 'AN 2.1', 'AN 3.3', 'AN 4.2'].map((code, i) => ({
          code,
          area: 'AN',
          description: 'Grundkompetenz ' + code,
          mastery: [0.5, null, 0.71, 0.33, 0.8][i] ?? null,
        })),
        ...['WS 1.1', 'WS 2.2', 'WS 3.2', 'WS 3.3'].map((code, i) => ({
          code,
          area: 'WS',
          description: 'Grundkompetenz ' + code,
          mastery: [0.95, 0.6, 0.25, null][i] ?? null,
        })),
      ],
    },
    template: `<mmp-competence-heatmap [cells]="cells" />`,
  }),
};

export const Verlauf: Story = {
  render: () => ({
    props: {
      series: [0.32, 0.38, 0.45, 0.43, 0.52, 0.58, 0.61].map((value, i) => ({
        date: new Date(2026, 9, 1 + i * 7).toISOString(),
        value,
      })),
    },
    template: `<mmp-progress-chart class="max-w-xl" [series]="series" description="Matura-Bereitschaft der letzten 7 Wochen, von 32 auf 61 Prozent gestiegen" />`,
  }),
};

export const Abzeichen: Story = {
  render: () => ({
    template: `
      <div class="grid max-w-md gap-4">
        <mmp-achievement heading="Erste Schritte" description="10 Aufgaben gelöst" icon="🎯" [earned]="true" />
        <mmp-achievement heading="Durchhalten" description="7 Tage in Folge gelernt" icon="🔥" [earned]="true" />
        <mmp-achievement heading="Generalprobe" description="Eine volle Matura-Simulation abgeschlossen" icon="🎓" />
      </div>`,
  }),
};
