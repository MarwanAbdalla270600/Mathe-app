import type { Role } from '@mmp/domain';
import type { RequestIdVariables } from 'hono/request-id';

export interface AuthUser {
  readonly id: string;
  readonly email: string;
  readonly name: string;
  readonly role: Role;
  readonly emailVerified: boolean;
}

/** Hono-Kontextvariablen aller Routen. */
export interface AppEnv {
  Variables: RequestIdVariables & { user: AuthUser | null };
}
