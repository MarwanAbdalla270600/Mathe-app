import { z } from 'zod';
import { RoleSchema, SchoolTypeSchema } from './identity.js';

/** Konto in der Kontoverwaltung (nur Administration, Berechtigung `users:manage`). */
export const AdminUserSchema = z
  .object({
    id: z.uuid(),
    name: z.string(),
    email: z.string(),
    emailVerified: z.boolean(),
    role: RoleSchema,
    schoolType: SchoolTypeSchema.nullable(),
    /** Anmeldewege, z. B. „credential“, „google“ */
    providers: z.array(z.string()),
    createdAt: z.iso.datetime(),
    /** Letzte Aktivität laut Sitzung (null = nie angemeldet) */
    lastSeenAt: z.iso.datetime().nullable(),
  })
  .meta({ id: 'AdminUser' });

export const UpdateAdminUserSchema = z
  .object({ role: RoleSchema.optional(), emailVerified: z.boolean().optional() })
  .refine((v) => v.role !== undefined || v.emailVerified !== undefined, {
    message: 'Mindestens ein Feld angeben',
  })
  .meta({ id: 'UpdateAdminUser' });

export type AdminUserDto = z.infer<typeof AdminUserSchema>;
export type UpdateAdminUser = z.infer<typeof UpdateAdminUserSchema>;
