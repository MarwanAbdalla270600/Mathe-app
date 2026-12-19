import { describe, expect, it } from 'vitest';
import { markdownToPlainText, renderMarkdownWithMath } from './markdown';

describe('renderMarkdownWithMath', () => {
  it('rendert Inline- und abgesetzte Formeln mit KaTeX', () => {
    const html = renderMarkdownWithMath('Gegeben ist $f(x) = x^2$.\n\n$$\\int_0^1 x\\,dx$$');
    expect(html).toContain('class="katex"');
    expect(html).toContain('katex-display');
    expect(html).not.toContain('$');
  });

  it('lässt Markdown-Zeichen in Formeln unangetastet', () => {
    const html = renderMarkdownWithMath('$a_1 * a_2$ und **fett**');
    expect(html).toContain('<strong>fett</strong>');
    expect(html).not.toContain('<em>');
  });

  it('gibt Roh-HTML als Text aus (kein XSS über Inhalte)', () => {
    const html = renderMarkdownWithMath('<img src=x onerror="alert(1)">');
    expect(html).not.toContain('<img');
    expect(html).toContain('&lt;img');
  });
});

describe('markdownToPlainText', () => {
  it.each([
    ['$\\cos(120°) > 0$', 'cos(120°) > 0'],
    ['$h = \\frac{V}{\\pi r^2}$', 'h = (V)/(π r hoch 2)'],
    ['$U = \\sqrt{P \\cdot R}$', 'U = Wurzel aus (P mal R)'],
    ['$12{,}5\\,\\%$', '12,5 %'],
    ['$\\sqrt{9} \\in \\mathbb{Z}$', 'Wurzel aus (9) ∈ ℤ'],
    ['Preis $\\approx 0{,}130$ **gesamt**', 'Preis ≈ 0,130 gesamt'],
  ])('%s → %s', (input, expected) => {
    expect(markdownToPlainText(input)).toBe(expected);
  });
});
