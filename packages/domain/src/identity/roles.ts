/**
 * Rollen (ADR-0021): Die Plattform richtet sich nur an Schüler:innen vor der Zentralmatura.
 * `editor` und `admin` sind interne Rollen ohne Registrierungsweg (Inhalte prüfen, Betrieb).
 */
export const ROLES = ['student', 'editor', 'admin'] as const;
export type Role = (typeof ROLES)[number];

export const ROLE_LABELS: Readonly<Record<Role, string>> = {
  student: 'Schüler:in',
  editor: 'Redaktion',
  admin: 'Administration',
};

export type Permission =
  | 'practice:use'
  | 'exam:use'
  | 'progress:read-own'
  | 'content:read-drafts'
  | 'content:review'
  | 'content:statistics'
  | 'users:manage';

const LEARNER: readonly Permission[] = ['practice:use', 'exam:use', 'progress:read-own'];
const MATRIX: Readonly<Record<Role, readonly Permission[]>> = {
  student: LEARNER,
  editor: [...LEARNER, 'content:read-drafts', 'content:review', 'content:statistics'],
  admin: [
    ...LEARNER,
    'content:read-drafts',
    'content:review',
    'content:statistics',
    'users:manage',
  ],
};

export const hasPermission = (role: Role, permission: Permission): boolean =>
  MATRIX[role].includes(permission);

export const isRole = (value: unknown): value is Role =>
  typeof value === 'string' && (ROLES as readonly string[]).includes(value);
