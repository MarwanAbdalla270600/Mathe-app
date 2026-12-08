import type { Profile, UpdateProfile } from '@mmp/contracts';
import type { Role } from '@mmp/domain';

export interface UserWithProfile {
  readonly user: { id: string; name: string; email: string; emailVerified: boolean; role: Role };
  readonly profile: Profile;
  readonly hasGuardianConsent: boolean;
  readonly guardianRequestPending: boolean;
}

export interface IdentityRepository {
  findUserWithProfile(userId: string): Promise<UserWithProfile | null>;
  updateProfile(userId: string, input: UpdateProfile, now: Date): Promise<void>;
  createGuardianRequest(input: {
    userId: string;
    guardianEmail: string;
    tokenHash: string;
    expiresAt: Date;
  }): Promise<void>;
  /** Bestätigt atomar und protokolliert die Einwilligung; `null`, wenn ungültig/abgelaufen. */
  confirmGuardianRequest(tokenHash: string, now: Date): Promise<{ childName: string } | null>;
}
