import { createHash, randomBytes } from 'node:crypto';
import type { Me, UpdateProfile } from '@mmp/contracts';
import {
  domainError,
  err,
  guardianConsentStatus,
  isProfileComplete,
  ok,
  type DomainError,
  type Result,
} from '@mmp/domain';
import type { Clock } from '../../../shared/clock.js';
import type { Mailer } from '../../../shared/mail/mailer.js';
import { guardianConsentMail } from '../../../shared/mail/templates.js';
import type { IdentityRepository } from './ports.js';

const GUARDIAN_TOKEN_TTL_MS = 7 * 24 * 60 * 60 * 1000;
const sha256 = (s: string) => createHash('sha256').update(s).digest('hex');

export class ProfileService {
  constructor(
    private readonly repo: IdentityRepository,
    private readonly mailer: Mailer,
    private readonly clock: Clock,
    private readonly webUrl: string,
  ) {}

  async getMe(userId: string): Promise<Me | null> {
    const snapshot = await this.repo.findUserWithProfile(userId);
    if (!snapshot) return null;
    const { user, profile, hasGuardianConsent, guardianRequestPending } = snapshot;
    return {
      id: user.id,
      name: user.name,
      email: user.email,
      emailVerified: user.emailVerified,
      role: user.role,
      profile,
      onboarded: isProfileComplete(profile),
      guardianConsent: guardianConsentStatus(
        profile.birthYear,
        this.clock.now(),
        hasGuardianConsent,
      ),
      guardianRequestPending,
    };
  }

  async updateProfile(
    userId: string,
    input: UpdateProfile,
  ): Promise<Result<Me, DomainError<'INVALID_PROFILE' | 'NOT_FOUND'>>> {
    const current = await this.repo.findUserWithProfile(userId);
    if (!current) return err(domainError('NOT_FOUND', 'Konto nicht gefunden.'));
    const schoolType =
      input.schoolType !== undefined ? input.schoolType : current.profile.schoolType;
    const schoolGrade =
      input.schoolGrade !== undefined ? input.schoolGrade : current.profile.schoolGrade;
    if (schoolType === 'AHS' && schoolGrade !== null && schoolGrade > 12) {
      return err(
        domainError('INVALID_PROFILE', 'In der AHS gibt es höchstens die 12. Schulstufe.'),
      );
    }
    if (
      input.maturaDate &&
      new Date(input.maturaDate) < new Date(this.clock.now().toDateString())
    ) {
      return err(domainError('INVALID_PROFILE', 'Der Maturatermin liegt in der Vergangenheit.'));
    }
    const year = this.clock.now().getFullYear();
    if (
      input.birthYear !== undefined &&
      input.birthYear !== null &&
      (input.birthYear > year - 9 || input.birthYear < year - 80)
    ) {
      return err(domainError('INVALID_PROFILE', 'Bitte gib ein gültiges Geburtsjahr an.'));
    }
    await this.repo.updateProfile(userId, input, this.clock.now());
    const me = await this.getMe(userId);
    return me ? ok(me) : err(domainError('NOT_FOUND', 'Konto nicht gefunden.'));
  }

  async requestGuardianConsent(
    userId: string,
    guardianEmail: string,
  ): Promise<Result<void, DomainError<'NOT_REQUIRED' | 'NOT_FOUND' | 'SAME_EMAIL'>>> {
    const me = await this.getMe(userId);
    if (!me) return err(domainError('NOT_FOUND', 'Konto nicht gefunden.'));
    if (me.guardianConsent !== 'required')
      return err(domainError('NOT_REQUIRED', 'Für dein Konto ist keine Zustimmung nötig.'));
    if (guardianEmail.toLowerCase() === me.email.toLowerCase()) {
      return err(
        domainError(
          'SAME_EMAIL',
          'Bitte gib die E-Mail-Adresse eines Elternteils an, nicht deine eigene.',
        ),
      );
    }
    const token = randomBytes(32).toString('base64url');
    await this.repo.createGuardianRequest({
      userId,
      guardianEmail,
      tokenHash: sha256(token),
      expiresAt: new Date(this.clock.now().getTime() + GUARDIAN_TOKEN_TTL_MS),
    });
    await this.mailer.send(
      guardianConsentMail(guardianEmail, me.name, `${this.webUrl}/zustimmung?token=${token}`),
    );
    return ok(undefined);
  }

  async confirmGuardianConsent(
    token: string,
  ): Promise<Result<{ childName: string }, DomainError<'INVALID_TOKEN'>>> {
    const confirmed = await this.repo.confirmGuardianRequest(sha256(token), this.clock.now());
    return confirmed
      ? ok({ childName: confirmed.childName })
      : err(domainError('INVALID_TOKEN', 'Der Link ist ungültig oder abgelaufen.'));
  }
}
