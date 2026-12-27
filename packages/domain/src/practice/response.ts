/**
 * Antwortformate (Spezifikation aus dem Aufgaben-Dokument) und die zugehörigen
 * Eingaben der Schüler:innen. Strukturell identisch mit dem Content-Schema (`@mmp/content`).
 */
export interface Option {
  readonly id: string;
  readonly text: string;
}

export interface Point {
  readonly x: number;
  readonly y: number;
}

export type ResponseSpec =
  | {
      readonly kind: 'multiple_choice';
      readonly select: number;
      readonly options: readonly Option[];
      readonly correct: readonly string[];
    }
  | {
      readonly kind: 'gap_fill';
      readonly gaps: readonly {
        readonly id: string;
        readonly options: readonly Option[];
        readonly correct: string;
      }[];
    }
  | {
      readonly kind: 'matching';
      readonly left: readonly Option[];
      readonly right: readonly Option[];
      readonly correct: Readonly<Record<string, string>>;
    }
  | {
      readonly kind: 'math_input';
      readonly answer: string;
      readonly alsoAccepted: readonly string[];
      readonly tolerance?: number | undefined;
      readonly unit?: string | undefined;
    }
  | { readonly kind: 'open'; readonly sampleAnswer: string }
  | {
      readonly kind: 'construction';
      /** points: Punkte setzen · line: Gerade durch zwei Punkte · interval: Bereich auf der x-Achse */
      readonly mode?: 'points' | 'line' | 'interval' | undefined;
      readonly target: readonly Point[];
      readonly tolerance: number;
      readonly snap?: number | undefined;
      /** Eigene Toleranz bzw. eigenes Raster für y, wenn die Achsen verschieden skaliert sind */
      readonly toleranceY?: number | undefined;
      readonly snapY?: number | undefined;
      readonly from?: Point | undefined;
      readonly alternatives?: readonly (readonly Point[])[] | undefined;
    };

export type AnswerInput =
  | { readonly kind: 'multiple_choice'; readonly selected: readonly string[] }
  | { readonly kind: 'gap_fill'; readonly selected: Readonly<Record<string, string>> }
  | { readonly kind: 'matching'; readonly assignment: Readonly<Record<string, string>> }
  | { readonly kind: 'math_input'; readonly latex: string }
  | {
      readonly kind: 'open';
      readonly text: string;
      readonly selfAssessment?: 'correct' | 'partial' | 'incorrect' | undefined;
    }
  | { readonly kind: 'construction'; readonly points: readonly Point[] };

export interface TypicalMistake {
  readonly match?: string | undefined;
  readonly description: string;
  readonly hint: string;
}
