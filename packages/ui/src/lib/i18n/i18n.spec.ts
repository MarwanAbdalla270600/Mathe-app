import { describe, expect, it } from 'vitest';
import { translate } from './i18n';

const dicts = {
  de: {
    nav: { practice: 'Üben' },
    tasks: { one: '{count} Aufgabe', other: '{count} Aufgaben', zero: 'Keine Aufgaben' },
    hello: 'Servus, {name}!',
  },
  en: { nav: { practice: 'Practice' }, hello: 'Hi {name}!' },
};

describe('translate', () => {
  it('übersetzt, setzt Platzhalter ein und wählt Pluralformen', () => {
    expect(translate(dicts, 'de', 'nav.practice')).toBe('Üben');
    expect(translate(dicts, 'de', 'hello', { name: 'Lena' })).toBe('Servus, Lena!');
    expect(translate(dicts, 'de', 'tasks', { count: 1 })).toBe('1 Aufgabe');
    expect(translate(dicts, 'de', 'tasks', { count: 4 })).toBe('4 Aufgaben');
    expect(translate(dicts, 'de', 'tasks', { count: 0 })).toBe('Keine Aufgaben');
  });

  it('nimmt die gewählte Sprache und fällt bei fehlenden Texten auf Deutsch zurück', () => {
    expect(translate(dicts, 'en', 'nav.practice')).toBe('Practice');
    expect(translate(dicts, 'en', 'hello', { name: 'Lena' })).toBe('Hi Lena!');
    expect(translate(dicts, 'en', 'tasks', { count: 2 })).toBe('2 Aufgaben');
    expect(translate(dicts, 'en', 'gibt.es.nicht')).toBe('gibt.es.nicht');
  });
});
