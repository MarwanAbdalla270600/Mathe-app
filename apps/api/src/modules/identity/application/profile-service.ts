import type { Me, UpdateProfile } from '@mmp/contracts';
import {
  domainError,
  err,
  isProfileComplete,
  ok,
  type DomainError,
  type Result,
} from '@mmp/domain';
import type { Clock } from '../../../shared/clock.js';
import type { IdentityRepository } from './ports.js';

/** Konto und Lernprofil (ADR-0021: nur Schultyp und optional Maturatermin). */
export class ProfileService {
  constructor(
    private readonly repo: IdentityRepository,
    private readonly clock: Clock,
  ) {}

  async getMe(userId: string): Promise<Me | null> {
    const snapshot = await this.repo.findUserWithProfile(userId);
    if (!snapshot) return null;
    const { user, profile } = snapshot;
    return {
      id: user.id,
      name: user.name,
      email: user.email,
      emailVerified: user.emailVerified,
      role: user.role,
      profile,
      onboarded: isProfileComplete(profile),
    };
  }

  async updateProfile(
    userId: string,
    input: UpdateProfile,
  ): Promise<Result<Me, DomainError<'INVALID_PROFILE' | 'NOT_FOUND'>>> {
    const current = await this.repo.findUserWithProfile(userId);
    if (!current) return err(domainError('NOT_FOUND', 'Konto nicht gefunden.'));
    if (
      input.maturaDate &&
      new Date(input.maturaDate) < new Date(this.clock.now().toDateString())
    ) {
      return err(domainError('INVALID_PROFILE', 'Der Maturatermin liegt in der Vergangenheit.'));
    }
    await this.repo.updateProfile(userId, input, this.clock.now());
    const me = await this.getMe(userId);
    return me ? ok(me) : err(domainError('NOT_FOUND', 'Konto nicht gefunden.'));
  }
}
