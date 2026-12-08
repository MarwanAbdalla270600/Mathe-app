import { describe, expect, it } from 'vitest';
import { createMemoryMailer } from '../../../shared/mail/mailer.js';
import type { IdentityRepository, UserWithProfile } from './ports.js';
import { ProfileService } from './profile-service.js';

const now = new Date('2026-12-08T10:00:00Z');
const clock = { now: () => now };

const fakeRepo = (birthYear: number | null): IdentityRepository & { requests: unknown[] } => {
  const state: UserWithProfile = {
    user: { id: 'u1', name: 'Mia', email: 'mia@example.at', emailVerified: true, role: 'student' },
    profile: {
      schoolType: 'AHS',
      schoolGrade: 7,
      bhsCluster: null,
      maturaDate: null,
      birthYear,
      goals: {},
      settings: {},
      timezone: 'Europe/Vienna',
    },
    hasGuardianConsent: false,
    guardianRequestPending: false,
  };
  const requests: unknown[] = [];
  return {
    requests,
    findUserWithProfile: async () => state,
    updateProfile: async (_id, input) => {
      Object.assign(state.profile, input);
    },
    createGuardianRequest: async (r) => void requests.push(r),
    confirmGuardianRequest: async () => null,
  };
};

describe('ProfileService', () => {
  it('verlangt bei 12-Jährigen die Elternzustimmung und verschickt den Link', async () => {
    const repo = fakeRepo(2014);
    const mailer = createMemoryMailer();
    const service = new ProfileService(repo, mailer, clock, 'https://app.example');
    expect((await service.getMe('u1'))?.guardianConsent).toBe('required');

    const result = await service.requestGuardianConsent('u1', 'mama@example.at');
    expect(result.ok).toBe(true);
    expect(mailer.sent[0]?.to).toBe('mama@example.at');
    expect(mailer.sent[0]?.text).toContain('https://app.example/zustimmung?token=');
    // Token wird nur gehasht gespeichert
    expect(JSON.stringify(repo.requests)).not.toContain(
      mailer.sent[0]!.text.split('token=')[1]!.trim().split('\n')[0],
    );
  });

  it('lehnt die eigene Adresse als Eltern-Adresse ab', async () => {
    const service = new ProfileService(fakeRepo(2014), createMemoryMailer(), clock, '');
    const result = await service.requestGuardianConsent('u1', 'MIA@example.at');
    expect(result.ok || result.error.code).toBe('SAME_EMAIL');
  });

  it('weist eine AHS-Schulstufe über 12 zurück', async () => {
    const service = new ProfileService(fakeRepo(2008), createMemoryMailer(), clock, '');
    const result = await service.updateProfile('u1', { schoolType: 'AHS', schoolGrade: 13 });
    expect(result.ok).toBe(false);
  });

  it('weist einen Maturatermin in der Vergangenheit zurück', async () => {
    const service = new ProfileService(fakeRepo(2008), createMemoryMailer(), clock, '');
    const result = await service.updateProfile('u1', { maturaDate: '2025-05-01' });
    expect(result.ok).toBe(false);
  });
});
