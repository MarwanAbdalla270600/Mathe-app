import { type DomainError, type Result, domainError, err, ok } from '@mmp/domain';
import type { Logger } from 'pino';
import type { Clock } from '../../../shared/clock.js';
import type { Mailer } from '../../../shared/mail/mailer.js';
import { accountDeletedMail } from '../../../shared/mail/templates.js';

export interface PrivacyRepository {
  /** Alle personenbezogenen Daten einer Person, gruppiert nach Bereich */
  collect(userId: string): Promise<Record<string, unknown>>;
  contact(userId: string): Promise<{ email: string; name: string } | null>;
  /** Gespeicherter Passwort-Hash, falls das Konto ein Passwort hat */
  passwordHash(userId: string): Promise<string | null>;
  /** Löscht das Konto samt aller abhängigen Daten (Kaskade) und offener Events */
  deleteUser(userId: string): Promise<void>;
}

export type PasswordCheck = (hash: string, password: string) => Promise<boolean>;

export type PrivacyError = DomainError<'passwort-falsch' | 'konto-nicht-gefunden'>;

export const EXPORT_FORMAT = 'mathematurapilot-export-v1';

/** Betroffenenrechte: Auskunft und Datenübertragbarkeit (Art. 15, 20) sowie Löschung (Art. 17 DSGVO). */
export class PrivacyService {
  constructor(
    private readonly repo: PrivacyRepository,
    private readonly checkPassword: PasswordCheck,
    private readonly mailer: Mailer,
    private readonly clock: Clock,
    private readonly logger: Logger,
  ) {}

  async exportData(userId: string) {
    return {
      format: EXPORT_FORMAT,
      exportedAt: this.clock.now().toISOString(),
      hinweis:
        'Alle personenbezogenen Daten deines Kontos in maschinenlesbarer Form (Art. 15 und 20 DSGVO). Passwörter werden nur als nicht umkehrbarer Hash gespeichert und sind nicht enthalten.',
      ...(await this.repo.collect(userId)),
    };
  }

  async deleteAccount(userId: string, password?: string): Promise<Result<null, PrivacyError>> {
    const contact = await this.repo.contact(userId);
    if (!contact) return err(domainError('konto-nicht-gefunden', 'Konto nicht gefunden.'));
    const hash = await this.repo.passwordHash(userId);
    if (hash && !(password && (await this.checkPassword(hash, password))))
      return err(domainError('passwort-falsch', 'Das Passwort stimmt nicht.'));

    await this.repo.deleteUser(userId);
    // Ohne personenbezogene Daten protokollieren
    this.logger.info({ event: 'account_deleted' }, 'Konto gelöscht');
    try {
      await this.mailer.send(accountDeletedMail(contact.email, contact.name));
    } catch (e) {
      this.logger.warn({ err: e }, 'Bestätigungsmail zur Löschung nicht versendet');
    }
    return ok(null);
  }
}
