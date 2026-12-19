import { type Meta, type StoryObj, moduleMetadata } from '@storybook/angular';
import { BoxPlot, Diagram, FunctionPlot, Histogram, TreeDiagram } from '../index';

const meta: Meta = {
  title: 'Lernen/Abbildungen',
  decorators: [
    moduleMetadata({ imports: [BoxPlot, Diagram, FunctionPlot, Histogram, TreeDiagram] }),
  ],
};
export default meta;
type Story = StoryObj;

export const Baumdiagramm: Story = {
  render: () => ({
    props: {
      root: {
        children: [
          {
            label: 'rot',
            edge: '\\frac{6}{n}',
            children: [
              { label: 'rot', edge: '\\frac{5}{n-1}' },
              { label: 'weiß', edge: '\\frac{n-6}{n-1}' },
            ],
          },
          {
            label: 'weiß',
            edge: '\\frac{n-6}{n}',
            children: [
              { label: 'rot', edge: '\\frac{6}{n-1}' },
              { label: 'weiß', edge: '\\frac{n-7}{n-1}' },
            ],
          },
        ],
      },
    },
    template: `<mmp-tree-diagram class="max-w-lg" [root]="root" description="Zweistufiges Baumdiagramm: rot mit 6/n, weiß mit (n−6)/n, danach ohne Zurücklegen." />`,
  }),
};

export const Boxplots: Story = {
  render: () => ({
    props: {
      boxes: [
        { label: 'Klasse A', min: 12, q1: 18, median: 23, q3: 27, max: 38 },
        { label: 'Klasse B', min: 9, q1: 15, median: 20, q3: 30, max: 34 },
      ],
    },
    template: `<mmp-box-plot [boxes]="boxes" [range]="[5, 40]" [step]="5" unit="Minuten" description="Zwei Boxplots der Schulwegdauer: Klasse A Median 23, Klasse B Median 20 Minuten." />`,
  }),
};

export const Dreieck: Story = {
  render: () => ({
    props: {
      elements: [
        {
          type: 'polygon',
          points: [
            [0, 0],
            [6, 0],
            [6, 3.5],
          ],
          fill: true,
        },
        { type: 'angle', at: [6, 0], from: [6, 3.5], to: [0, 0], right: true },
        { type: 'angle', at: [0, 0], from: [6, 0], to: [6, 3.5], label: '\\alpha', tone: 1 },
        { type: 'segment', from: [0, 0], to: [6, 0], label: 'b = 6\\,\\text{m}', pos: 's' },
        { type: 'segment', from: [6, 0], to: [6, 3.5], label: 'a', pos: 'e' },
        { type: 'segment', from: [0, 0], to: [6, 3.5], label: 'c', pos: 'nw' },
        { type: 'point', at: [0, 0], label: 'A', pos: 'sw' },
        { type: 'point', at: [6, 0], label: 'C', pos: 'se' },
        { type: 'point', at: [6, 3.5], label: 'B', pos: 'ne' },
      ],
    },
    template: `<mmp-diagram [elements]="elements" [xRange]="[-1, 7.5]" [yRange]="[-1, 4.5]" description="Rechtwinkeliges Dreieck ABC mit rechtem Winkel bei C, Kathete b = 6 m, Winkel alpha bei A." />`,
  }),
};

export const VektorenImKoordinatensystem: Story = {
  render: () => ({
    props: {
      elements: [
        { type: 'segment', from: [0, 0], to: [3, 2], arrow: true, label: '\\vec{a}', tone: 1 },
        {
          type: 'segment',
          from: [3, 2],
          to: [1, 4],
          arrow: true,
          label: '\\vec{b}',
          tone: 2,
          pos: 'ne',
        },
        {
          type: 'segment',
          from: [0, 0],
          to: [1, 4],
          arrow: true,
          dashed: true,
          label: '\\vec{a}+\\vec{b}',
          pos: 'w',
        },
        { type: 'point', at: [3, 2], label: 'P', pos: 'e' },
      ],
    },
    template: `<mmp-diagram [elements]="elements" [axes]="true" [xRange]="[-2, 5]" [yRange]="[-1, 5]" description="Vektoren a = (3, 2) und b = (−2, 2) im Koordinatensystem, Summe (1, 4) strichliert." />`,
  }),
};

export const VennDiagramm: Story = {
  render: () => ({
    props: {
      elements: [
        {
          type: 'polygon',
          points: [
            [0, 0],
            [10, 0],
            [10, 6],
            [0, 6],
          ],
        },
        { type: 'circle', center: [3.8, 3], r: 2.2, fill: true, tone: 1 },
        { type: 'circle', center: [6.2, 3], r: 2.2, fill: true, tone: 4 },
        { type: 'text', at: [2.6, 3], text: '12' },
        { type: 'text', at: [5, 3], text: '5' },
        { type: 'text', at: [7.4, 3], text: '8' },
        { type: 'text', at: [8.8, 0.8], text: '3' },
        { type: 'text', at: [2.2, 5.4], text: 'A' },
        { type: 'text', at: [7.8, 5.4], text: 'B' },
        { type: 'text', at: [0.5, 5.5], text: 'G' },
      ],
    },
    template: `<mmp-diagram [elements]="elements" [xRange]="[-0.5, 10.5]" [yRange]="[-0.5, 6.5]" description="Venn-Diagramm: nur A 12, A und B 5, nur B 8, weder noch 3." />`,
  }),
};

export const NormalverteilungMitFlaeche: Story = {
  render: () => ({
    props: {
      functions: [
        {
          fn: (x: number) =>
            Math.exp(-((x - 100) ** 2) / (2 * 15 ** 2)) / (15 * Math.sqrt(2 * Math.PI)),
          label: 'f',
          fill: [85, 115] as const,
        },
      ],
    },
    template: `<mmp-function-plot [functions]="functions" [xRange]="[40, 160]" [yRange]="[0, 0.03]" yLabel="f(x)" description="Glockenkurve mit μ = 100 und σ = 15; die Fläche zwischen 85 und 115 ist schraffiert." />`,
  }),
};

export const HistogrammUngleicheKlassen: Story = {
  render: () => ({
    props: {
      classes: [
        { from: 80, to: 90, height: 0.5 },
        { from: 90, to: 100, height: 1.5 },
        { from: 100, to: 120, height: 1.5 },
      ],
    },
    template: `<mmp-histogram [classes]="classes" xLabel="mg Vitamin C pro 100 g" description="Histogramm mit Klassen 80–90 (Höhe 0,5), 90–100 (Höhe 1,5) und 100–120 (Höhe 1,5)." />`,
  }),
};
