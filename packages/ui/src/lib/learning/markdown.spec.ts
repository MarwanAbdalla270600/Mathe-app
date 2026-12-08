import { describe, expect, it } from 'vitest';
import { renderMarkdownWithMath } from './markdown';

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
