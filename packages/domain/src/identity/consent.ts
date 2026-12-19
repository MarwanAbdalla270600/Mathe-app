/** § 4 Abs. 4 DSG: Ab 14 Jahren können Jugendliche selbst einwilligen. */
export const DIGITAL_CONSENT_AGE_AT = 14;

/** Versionen der Rechtstexte; bei Änderung muss neu eingewilligt werden. */
export const CURRENT_TERMS_VERSION = '2026-12';
export const CURRENT_PRIVACY_VERSION = '2026-12';

export type GuardianConsentStatus = 'not_required' | 'required' | 'granted';

/**
 * Konservativ: Wir kennen nur das Geburtsjahr. Wer im laufenden Jahr erst 14 wird,
 * gilt bis Jahresende als unter 14 (Zustimmung nötig), außer sie liegt bereits vor.
 */
export const guardianConsentStatus = (
  birthYear: number | null,
  today: Date,
  hasGuardianConsent: boolean,
): GuardianConsentStatus => {
  if (hasGuardianConsent) return 'granted';
  if (birthYear === null) return 'required';
  const ageAtLeast = today.getFullYear() - birthYear - 1;
  return ageAtLeast >= DIGITAL_CONSENT_AGE_AT ? 'not_required' : 'required';
};

/** Zur Bestätigung der Kontolöschung einzugeben (muss mit `DeleteAccountSchema` in @mmp/contracts übereinstimmen). */
export const ACCOUNT_DELETION_PHRASE = 'KONTO LÖSCHEN';
