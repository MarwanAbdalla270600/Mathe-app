import { pino } from 'pino';
import { describe, expect, it } from 'vitest';
import type { MailMessage } from '../../../shared/mail/mailer.js';
import { EXPORT_FORMAT, type PrivacyRepository, PrivacyService } from './privacy-service.js';

const setup = (passwordHash: string | null) => {
  const deleted: string[] = [];
  const sent: MailMessage[] = [];
  const repo: PrivacyRepository = {
    collect: async () => ({ konto: { id: 'u1' } }),
    contact: async (id) =>
      deleted.includes(id) ? null : { email: 'lena@example.at', name: 'Lena' },
    passwordHash: async () => passwordHash,
    deleteUser: async (id) => void deleted.push(id),
  };
  const svc = new PrivacyService(
    repo,
    async (hash, pw) => hash === `hash:${pw}`,
    { send: async (m) => void sent.push(m) },
    { now: () => new Date('2026-12-19T10:00:00Z') },
    pino({ level: 'silent' }),
  );
  return { svc, deleted, sent };
};

describe('PrivacyService', () => {
  it('exportiert mit Formatkennung und Zeitstempel', async () => {
    const data = await setup(null).svc.exportData('u1');
    expect(data).toMatchObject({
      format: EXPORT_FORMAT,
      exportedAt: '2026-12-19T10:00:00.000Z',
      konto: { id: 'u1' },
    });
  });

  it('löscht Passwort-Konten nur mit richtigem Passwort und bestätigt per Mail', async () => {
    const { svc, deleted, sent } = setup('hash:geheim-123');
    expect((await svc.deleteAccount('u1')).ok).toBe(false);
    const wrong = await svc.deleteAccount('u1', 'falsch');
    expect(wrong.ok ? null : wrong.error.code).toBe('passwort-falsch');
    expect(deleted).toEqual([]);
    expect((await svc.deleteAccount('u1', 'geheim-123')).ok).toBe(true);
    expect(deleted).toEqual(['u1']);
    expect(sent[0]?.to).toBe('lena@example.at');
  });

  it('löscht Konten ohne Passwort (z. B. Google) nach Bestätigung', async () => {
    const { svc, deleted } = setup(null);
    expect((await svc.deleteAccount('u1')).ok).toBe(true);
    expect(deleted).toEqual(['u1']);
  });
});
