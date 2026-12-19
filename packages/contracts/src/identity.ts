import { z } from 'zod';

export const SchoolTypeSchema = z.enum(['AHS', 'HTL', 'HAK', 'HUM', 'BAFEP']);
export const RoleSchema = z.enum(['student', 'teacher', 'editor', 'admin', 'guardian']);
export const ThemeSchema = z.enum(['system', 'light', 'dark']);

export const ProfileSchema = z
  .object({
    schoolType: SchoolTypeSchema.nullable(),
    schoolGrade: z.number().int().min(5).max(13).nullable(),
    bhsCluster: z.string().nullable(),
    maturaDate: z.iso.date().nullable(),
    birthYear: z.number().int().min(1900).max(2100).nullable(),
    goals: z.object({
      targetGrade: z.number().int().min(1).max(5).optional(),
      weeklyMinutes: z.number().int().min(0).max(3000).optional(),
      note: z.string().max(500).optional(),
      /** Tagesziel: beantwortete Teilaufgaben pro Tag */
      dailyGoal: z.number().int().min(1).max(100).optional(),
    }),
    settings: z.object({
      theme: ThemeSchema.optional(),
      emailReminders: z.boolean().optional(),
      pushReminders: z.boolean().optional(),
    }),
    timezone: z.string(),
  })
  .meta({ id: 'Profile' });

export const UpdateProfileSchema = ProfileSchema.omit({ timezone: true })
  .partial()
  .extend({ name: z.string().trim().min(1).max(80).optional() })
  .meta({ id: 'UpdateProfile' });

export const GuardianConsentStatusSchema = z.enum(['not_required', 'required', 'granted']);

export const MeSchema = z
  .object({
    id: z.uuid(),
    name: z.string(),
    email: z.email(),
    emailVerified: z.boolean(),
    role: RoleSchema,
    profile: ProfileSchema,
    onboarded: z.boolean(),
    guardianConsent: GuardianConsentStatusSchema,
    guardianRequestPending: z.boolean(),
  })
  .meta({ id: 'Me' });

export const RequestGuardianConsentSchema = z
  .object({ guardianEmail: z.email() })
  .meta({ id: 'RequestGuardianConsent' });
export const ConfirmGuardianConsentSchema = z
  .object({ token: z.string().min(20) })
  .meta({ id: 'ConfirmGuardianConsent' });

export type Profile = z.infer<typeof ProfileSchema>;
export type UpdateProfile = z.infer<typeof UpdateProfileSchema>;
export type Me = z.infer<typeof MeSchema>;
export type SchoolTypeDto = z.infer<typeof SchoolTypeSchema>;

/** Bestätigung für die Kontolöschung (Art. 17 DSGVO) */
/** Entspricht ACCOUNT_DELETION_PHRASE in @mmp/domain */
export const ACCOUNT_DELETION_PHRASE = 'KONTO LÖSCHEN';
export const DeleteAccountSchema = z
  .object({
    confirmation: z.literal(ACCOUNT_DELETION_PHRASE),
    /** Pflicht bei Konten mit Passwort */
    password: z.string().max(200).optional(),
  })
  .meta({ id: 'DeleteAccount' });
export type DeleteAccount = z.infer<typeof DeleteAccountSchema>;
