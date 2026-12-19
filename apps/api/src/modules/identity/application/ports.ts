import type { Profile, UpdateProfile } from '@mmp/contracts';
import type { Role } from '@mmp/domain';

export interface UserWithProfile {
  readonly user: { id: string; name: string; email: string; emailVerified: boolean; role: Role };
  readonly profile: Profile;
}

export interface IdentityRepository {
  findUserWithProfile(userId: string): Promise<UserWithProfile | null>;
  updateProfile(userId: string, input: UpdateProfile, now: Date): Promise<void>;
}
