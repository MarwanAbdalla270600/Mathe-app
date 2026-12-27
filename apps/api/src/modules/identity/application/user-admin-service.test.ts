import type { AdminUserDto } from '@mmp/contracts';
import { describe, expect, it } from 'vitest';
import { type UserAdminRepository, UserAdminService } from './user-admin-service.js';

const user = (id: string, role: AdminUserDto['role']): AdminUserDto => ({
  id,
  name: id,
  email: `${id}@example.at`,
  emailVerified: false,
  role,
  schoolType: null,
  providers: ['credential'],
  createdAt: '2026-12-01T00:00:00.000Z',
  lastSeenAt: null,
});

const fakeRepo = (initial: AdminUserDto[]): UserAdminRepository => {
  const rows = new Map(initial.map((u) => [u.id, u]));
  return {
    list: async () => [...rows.values()],
    find: async (id) => rows.get(id) ?? null,
    update: async (id, input) => {
      rows.set(id, { ...rows.get(id)!, ...input });
    },
    delete: async (id) => {
      rows.delete(id);
    },
    countAdmins: async () => [...rows.values()].filter((u) => u.role === 'admin').length,
  };
};

describe('UserAdminService', () => {
  it('vergibt Rollen und bestätigt E-Mail-Adressen', async () => {
    const svc = new UserAdminService(fakeRepo([user('a', 'admin'), user('s', 'student')]));
    const r = await svc.update('a', 's', { role: 'editor', emailVerified: true });
    expect(r.ok && r.value).toMatchObject({ role: 'editor', emailVerified: true });
  });

  it('das eigene Konto lässt sich weder herabstufen noch löschen', async () => {
    const svc = new UserAdminService(fakeRepo([user('a', 'admin'), user('b', 'admin')]));
    const demote = await svc.update('a', 'a', { role: 'student' });
    expect(!demote.ok && demote.error.code).toBe('SELF');
    const del = await svc.delete('a', 'a');
    expect(!del.ok && del.error.code).toBe('SELF');
  });

  it('das letzte Admin-Konto bleibt erhalten', async () => {
    const svc = new UserAdminService(fakeRepo([user('a', 'admin'), user('e', 'editor')]));
    const r = await svc.update('e', 'a', { role: 'student' });
    expect(!r.ok && r.error.code).toBe('LAST_ADMIN');
  });

  it('löscht fremde Konten, unbekannte ergeben NOT_FOUND', async () => {
    const svc = new UserAdminService(fakeRepo([user('a', 'admin'), user('s', 'student')]));
    expect((await svc.delete('a', 's')).ok).toBe(true);
    const missing = await svc.delete('a', 's');
    expect(!missing.ok && missing.error.code).toBe('NOT_FOUND');
  });
});
