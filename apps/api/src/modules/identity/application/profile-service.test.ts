import type { Profile } from '@mmp/contracts';
import { describe, expect, it } from 'vitest';
import type { IdentityRepository } from './ports.js';
import { ProfileService } from './profile-service.js';

const now = new Date('2026-12-08T10:00:00Z');

const fakeRepo = (schoolType: Profile['schoolType']): IdentityRepository => {
  let profile: Profile = {
    schoolType,
    maturaDate: null,
    goals: {},
    settings: {},
    timezone: 'Europe/Vienna',
  };
  return {
    findUserWithProfile: async () => ({
      user: {
        id: 'u1',
        name: 'Mia',
        email: 'mia@example.at',
        emailVerified: true,
        role: 'student',
      },
      profile,
    }),
    updateProfile: async (_id, input) => {
      profile = {
        ...profile,
        ...input,
        goals: { ...profile.goals },
        settings: { ...profile.settings },
      };
    },
  };
};

describe('ProfileService', () => {
  it('Onboarding ist mit dem Schultyp abgeschlossen (ADR-0021)', async () => {
    const service = new ProfileService(fakeRepo(null), { now: () => now });
    expect((await service.getMe('u1'))?.onboarded).toBe(false);
    const result = await service.updateProfile('u1', { schoolType: 'HTL' });
    expect(result.ok && result.value.onboarded).toBe(true);
  });

  it('lehnt einen Maturatermin in der Vergangenheit ab', async () => {
    const service = new ProfileService(fakeRepo('AHS'), { now: () => now });
    const result = await service.updateProfile('u1', { maturaDate: '2025-05-01' });
    expect(!result.ok && result.error.code).toBe('INVALID_PROFILE');
  });
});
