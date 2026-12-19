/**
 * § 4 Abs. 4 DSG: Ab 14 Jahren können Jugendliche selbst einwilligen. Die Plattform richtet sich
 * an Maturant:innen; bei der Registrierung wird bestätigt, mindestens 14 Jahre alt zu sein (ADR-0021).
 */
export const DIGITAL_CONSENT_AGE_AT = 14;

/** Versionen der Rechtstexte; bei Änderung muss neu eingewilligt werden. */
export const CURRENT_TERMS_VERSION = '2026-12';
export const CURRENT_PRIVACY_VERSION = '2026-12';

/** Zur Bestätigung der Kontolöschung einzugeben (muss mit `DeleteAccountSchema` in @mmp/contracts übereinstimmen). */
export const ACCOUNT_DELETION_PHRASE = 'KONTO LÖSCHEN';
