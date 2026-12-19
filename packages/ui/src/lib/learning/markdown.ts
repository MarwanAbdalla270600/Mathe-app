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
