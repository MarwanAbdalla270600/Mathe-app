import { interpolate } from './figure-view';

describe('interpolate', () => {
  const f = interpolate([0, 1, 4, null, 16], [0, 4]);

  it('liefert die Stützstellen exakt und interpoliert dazwischen linear', () => {
    expect(f(0)).toBe(0);
    expect(f(2)).toBe(4);
    expect(f(1.5)).toBeCloseTo(2.5);
  });

  it('ist außerhalb des Bereichs und an Definitionslücken nicht definiert', () => {
    expect(f(-1)).toBeNaN();
    expect(f(5)).toBeNaN();
    expect(f(3)).toBeNaN();
  });
});
