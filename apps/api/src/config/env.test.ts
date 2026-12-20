import { describe, expect, it } from 'vitest';
import { loadEnv } from './env.js';

const base = {
  DATABASE_URL: 'postgres://x',
  AUTH_SECRET: 'a'.repeat(40),
};

describe('loadEnv', () => {
  it('nimmt in der Entwicklung Standardwerte und zeigt review-Aufgaben', () => {
    const env = loadEnv(base);
    expect(env.NODE_ENV).toBe('development');
    expect(env.CONTENT_VISIBLE_STATUSES).toEqual(['published', 'review']);
  });

  it('verlangt in Produktion https, echtes Geheimnis und Betreiberangaben', () => {
    expect(() =>
      loadEnv({ ...base, NODE_ENV: 'production', AUTH_SECRET: 'change-me-' + 'x'.repeat(30) }),
    ).toThrow(/AUTH_SECRET[\s\S]*API_PUBLIC_URL[\s\S]*LEGAL_OPERATOR/);
  });

  it('startet in Produktion mit vollständiger Konfiguration', () => {
    const env = loadEnv({
      ...base,
      NODE_ENV: 'production',
      API_PUBLIC_URL: 'https://lernen.example.at',
      WEB_PUBLIC_URL: 'https://lernen.example.at',
      LEGAL_OPERATOR: 'Muster GmbH',
      LEGAL_ADDRESS: 'Musterstraße 1, 1010 Wien',
      LEGAL_EMAIL: 'kontakt@example.at',
    });
    expect(env.CONTENT_VISIBLE_STATUSES).toEqual(['published']);
  });
});
