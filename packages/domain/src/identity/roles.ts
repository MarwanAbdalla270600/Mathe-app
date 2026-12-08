export const ROLES = ['student', 'teacher', 'editor', 'admin', 'guardian'] as const;
export type Role = (typeof ROLES)[number];

export const ROLE_LABELS: Readonly<Record<Role, string>> = {
  student: 'Schüler:in',
  teacher: 'Lehrkraft',
  editor: 'Redaktion',
  admin: 'Administration',
  guardian: 'Erziehungsberechtigte:r',
};

export type Permission =
  | 'practice:use'
  | 'exam:use'
  | 'progress:read-own'
  | 'classroom:manage'
  | 'classroom:join'
  | 'content:read-drafts'
  | 'content:review'
  | 'content:statistics'
  | 'users:manage';

/**
 * Rollen → Berechtigungen. Ressourcenbezogene Prüfungen („ist Lehrkraft *dieser* Klasse“)
 * erfolgen zusätzlich im jeweiligen Use Case.
 */
const MATRIX: Readonly<Record<Role, readonly Permission[]>> = {
  student: ['practice:use', 'exam:use', 'progress:read-own', 'classroom:join'],
  teacher: ['practice:use', 'exam:use', 'progress:read-own', 'classroom:manage'],
  editor: [
    'practice:use',
    'exam:use',
    'content:read-drafts',
    'content:review',
    'content:statistics',
  ],
  admin: [
    'practice:use',
    'exam:use',
    'progress:read-own',
    'content:read-drafts',
    'content:review',
    'content:statistics',
    'users:manage',
    'classroom:manage',
  ],
  guardian: ['progress:read-own'],
};

export const hasPermission = (role: Role, permission: Permission): boolean =>
  MATRIX[role].includes(permission);

export const isRole = (value: unknown): value is Role =>
  typeof value === 'string' && (ROLES as readonly string[]).includes(value);
