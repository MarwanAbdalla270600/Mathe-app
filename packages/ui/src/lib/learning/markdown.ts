import katex from 'katex';
import { Marked } from 'marked';

const escapeHtml = (s: string): string =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export const renderTex = (tex: string, displayMode: boolean): string =>
  katex.renderToString(tex, {
    displayMode,
    throwOnError: false,
    strict: 'ignore',
    output: 'htmlAndMathml',
  });

/**
 * Markdown ohne Roh-HTML: HTML im Quelltext wird als Text ausgegeben. Dadurch ist die Ausgabe
 * sicher, obwohl wir sie für KaTeX (Inline-Styles) am Angular-Sanitizer vorbeiführen müssen.
 */
let markdownInstance: Marked | undefined;
const markdown = (): Marked =>
  (markdownInstance ??= new Marked({
    gfm: true,
    breaks: false,
    renderer: {
      html: ({ text }) => escapeHtml(text),
    },
  }));

/**
 * Rendert Markdown mit LaTeX: `$$…$$` (abgesetzt) und `$…$` (im Text).
 * Formeln werden vor dem Markdown-Parsing durch Platzhalter ersetzt, damit Markdown
 * Zeichen wie `_` oder `*` in Formeln nicht verändert.
 */
export const renderMarkdownWithMath = (source: string): string => {
  const formulas: string[] = [];
  const stash = (html: string) => `@@MATH${formulas.push(html) - 1}@@`;
  const withPlaceholders = source
    .replace(
      /\$\$([\s\S]+?)\$\$/g,
      (_, tex: string) => `\n\n${stash(renderTex(tex.trim(), true))}\n\n`,
    )
    .replace(/(?<![\\$])\$([^$\n]+?)\$/g, (_, tex: string) => stash(renderTex(tex.trim(), false)));
  const html = markdown().parse(withPlaceholders, { async: false });
  return html
    .replace(/<p>@@MATH(\d+)@@<\/p>/g, (_, i: string) => formulas[Number(i)] ?? '')
    .replace(/@@MATH(\d+)@@/g, (_, i: string) => formulas[Number(i)] ?? '');
};

const TEX_WORDS: [RegExp, string][] = [
  [/\\(?:left|right|displaystyle|,|;|!|quad|qquad)/g, ' '],
  [/\\text\{([^}]*)\}/g, '$1'],
  [/\\mathrm\{([^}]*)\}/g, '$1'],
  [/\\mathbb\{N\}/g, 'ℕ'],
  [/\\mathbb\{Z\}/g, 'ℤ'],
  [/\\mathbb\{Q\}/g, 'ℚ'],
  [/\\mathbb\{R\}/g, 'ℝ'],
  [/\\mathbb\{C\}/g, 'ℂ'],
  [/\\d?frac\{([^{}]*)\}\{([^{}]*)\}/g, '($1)/($2)'],
  [/\\sqrt\{([^{}]*)\}/g, 'Wurzel aus ($1)'],
  [/\\overrightarrow\{([^{}]*)\}/g, 'Vektor $1'],
  [/\\vec\{([^{}]*)\}/g, 'Vektor $1'],
  [/\\overline\{([^{}]*)\}/g, 'Strecke $1'],
  [/\\begin\{pmatrix\}([^]*?)\\end\{pmatrix\}/g, '($1)'],
  [/\\\\/g, ' | '],
  [/\\cdot/g, ' mal '],
  [/\\times/g, ' mal '],
  [/\\le(?:q)?\b/g, ' ≤ '],
  [/\\ge(?:q)?\b/g, ' ≥ '],
  [/\\neq\b/g, ' ≠ '],
  [/\\approx\b/g, ' ≈ '],
  [/\\in\b/g, ' ∈ '],
  [/\\notin\b/g, ' ∉ '],
  [/\\infty\b/g, 'unendlich'],
  [/\\pi\b/g, 'π'],
  [/\\alpha\b/g, 'α'],
  [/\\beta\b/g, 'β'],
  [/\\gamma\b/g, 'γ'],
  [/\\sigma\b/g, 'σ'],
  [/\\mu\b/g, 'μ'],
  [/\\mid\b/g, ' | '],
  [/\\%/g, ' %'],
  [/\{,\}/g, ','],
  [/\^\{([^{}]*)\}/g, ' hoch ($1)'],
  [/\^(\w)/g, ' hoch $1'],
  [/_\{([^{}]*)\}/g, ' $1'],
  [/\\([a-zA-Z]+)/g, '$1'],
  [/[{}]/g, ''],
];

/** Sprechbare Textfassung einer Formel (für zugängliche Namen, wo MathML nicht ausgewertet wird). */
export const texToSpeech = (tex: string): string => {
  let s = tex;
  for (let i = 0; i < 3; i++) for (const [re, to] of TEX_WORDS) s = s.replace(re, to);
  return s.replace(/\s+/g, ' ').trim();
};

/** Klartext aus Markdown mit Formeln, z. B. für `aria-label`. */
export const markdownToPlainText = (source: string): string =>
  source
    .replace(/\$\$([^$]+)\$\$|\$([^$]+)\$/g, (_m, block: string, inline: string) =>
      texToSpeech(block ?? inline),
    )
    .replace(/(^|\n)\s*[>#]+/g, '$1')
    .replace(/[*_`]/g, '')
    .replace(/\s+/g, ' ')
    .trim();

/**
 * Zerlegt einen Lösungsweg in Schritte: Absätze und abgesetzte Formeln (`$$…$$`).
 * Formelblöcke bleiben dabei immer ganz, auch wenn sie Zeilenumbrüche enthalten.
 */
export const solutionSteps = (solution: string): string[] => {
  const steps: string[] = [];
  const block = /\$\$[\s\S]*?\$\$/g;
  let last = 0;
  const pushText = (text: string) =>
    steps.push(
      ...text
        .split(/\n\s*\n/)
        .map((s) => s.trim())
        .filter(Boolean),
    );
  for (const m of solution.matchAll(block)) {
    pushText(solution.slice(last, m.index));
    steps.push(m[0].trim());
    last = m.index + m[0].length;
  }
  pushText(solution.slice(last));
  return steps;
};
