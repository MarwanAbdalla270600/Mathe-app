import type { MailMessage } from './mailer.js';

const escape = (s: string) =>
  s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c] ?? c);

const layout = (
  title: string,
  body: string,
  cta?: { label: string; url: string },
) => `<!doctype html>
<html lang="de-AT"><body style="margin:0;background:#f5f7fa;font-family:system-ui,-apple-system,'Segoe UI',sans-serif;color:#1c2330">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:32px 16px">
<table role="presentation" width="560" cellpadding="0" cellspacing="0" style="max-width:560px;background:#fff;border-radius:12px;padding:32px">
<tr><td><p style="margin:0 0 24px;font-weight:600;color:#2d5ba8">MatheMaturaPilot</p>
<h1 style="font-size:22px;margin:0 0 16px">${escape(title)}</h1>
${body}
${
  cta
    ? `<p style="margin:28px 0"><a href="${escape(cta.url)}" style="background:#2d5ba8;color:#fff;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:600">${escape(cta.label)}</a></p>
<p style="font-size:13px;color:#5b6475">Falls der Button nicht funktioniert, kopiere diesen Link in deinen Browser:<br>${escape(cta.url)}</p>`
    : ''
}
<p style="font-size:13px;color:#5b6475;margin-top:32px">Du hast diese E-Mail erhalten, weil deine Adresse bei MatheMaturaPilot verwendet wurde. Wenn das nicht du warst, kannst du sie ignorieren.</p>
</td></tr></table></td></tr></table></body></html>`;

const p = (text: string) => `<p style="line-height:1.6;margin:0 0 12px">${escape(text)}</p>`;

export const verifyEmailMail = (to: string, name: string, url: string): MailMessage => ({
  to,
  subject: 'Bitte bestätige deine E-Mail-Adresse',
  text: `Servus ${name}!\n\nBitte bestätige deine E-Mail-Adresse für MatheMaturaPilot:\n${url}\n\nDer Link ist 24 Stunden gültig.`,
  html: layout(
    'E-Mail-Adresse bestätigen',
    p(`Servus ${name}!`) +
      p(
        'Bitte bestätige deine E-Mail-Adresse, damit du mit dem Lernen loslegen kannst. Der Link ist 24 Stunden gültig.',
      ),
    {
      label: 'E-Mail bestätigen',
      url,
    },
  ),
});

export const resetPasswordMail = (to: string, name: string, url: string): MailMessage => ({
  to,
  subject: 'Passwort zurücksetzen',
  text: `Servus ${name}!\n\nÜber diesen Link kannst du ein neues Passwort festlegen (1 Stunde gültig):\n${url}\n\nWenn du das nicht angefordert hast, ignoriere diese E-Mail.`,
  html: layout(
    'Passwort zurücksetzen',
    p(`Servus ${name}!`) +
      p(
        'Über den folgenden Link kannst du ein neues Passwort festlegen. Er ist eine Stunde gültig.',
      ),
    {
      label: 'Neues Passwort festlegen',
      url,
    },
  ),
});

export const guardianConsentMail = (to: string, childName: string, url: string): MailMessage => ({
  to,
  subject: `Zustimmung für ${childName} bei MatheMaturaPilot`,
  text:
    `Guten Tag!\n\n${childName} möchte MatheMaturaPilot zur Vorbereitung auf Mathematik-Schularbeiten und die Matura nutzen. ` +
    `Weil ${childName} jünger als 14 Jahre ist, brauchen wir nach österreichischem Datenschutzrecht (§ 4 Abs. 4 DSG) Ihre Zustimmung.\n\n` +
    `Wir speichern nur, was für das Lernen nötig ist (Antworten, Lernfortschritt, Einstellungen), in der EU, ohne Werbung und ohne Tracking.\n\n` +
    `Zustimmung erteilen: ${url}\n\nDer Link ist 7 Tage gültig. Sie können die Zustimmung jederzeit widerrufen.`,
  html: layout(
    'Ihre Zustimmung wird benötigt',
    p('Guten Tag!') +
      p(
        `${childName} möchte MatheMaturaPilot zur Vorbereitung auf Mathematik-Schularbeiten und die Matura nutzen. Weil ${childName} jünger als 14 Jahre ist, brauchen wir nach österreichischem Datenschutzrecht (§ 4 Abs. 4 DSG) Ihre Zustimmung.`,
      ) +
      p(
        'Wir speichern nur, was für das Lernen nötig ist (Antworten, Lernfortschritt, Einstellungen) – in der EU, ohne Werbung und ohne Tracking. Sie können die Zustimmung jederzeit widerrufen.',
      ),
    { label: 'Zustimmung erteilen', url },
  ),
});

export const streakReminderMail = (
  to: string,
  name: string,
  streak: number,
  url: string,
  settingsUrl: string,
): MailMessage => ({
  to,
  subject: `Deine ${streak}-Tage-Serie wartet auf dich`,
  text: `Servus ${name}!\n\nDu hast ${streak} Tage in Folge gelernt. Schon eine Aufgabe heute hält deine Serie am Leben:\n${url}\n\nErinnerungen abbestellen: ${settingsUrl}`,
  html: layout(
    'Kurz dranbleiben?',
    p(`Servus ${name}!`) +
      p(
        `Du hast ${streak} Tage in Folge gelernt. Schon eine Aufgabe heute hält deine Serie am Leben.`,
      ) +
      p(`Erinnerungen kannst du jederzeit im Profil abbestellen: ${settingsUrl}`),
    { label: 'Eine Aufgabe lösen', url },
  ),
});

export const accountDeletedMail = (to: string, name: string): MailMessage => ({
  to,
  subject: 'Dein Konto wurde gelöscht',
  text: `Servus ${name}!\n\nDein Konto bei MatheMaturaPilot und alle zugehörigen Lerndaten wurden gelöscht. Diese E-Mail ist die letzte, die du von uns bekommst.\n\nWenn du die Löschung nicht selbst veranlasst hast, antworte bitte auf diese E-Mail.`,
  html: layout(
    'Dein Konto wurde gelöscht',
    p(`Servus ${name}!`) +
      p(
        'Dein Konto bei MatheMaturaPilot und alle zugehörigen Lerndaten (Übungen, Simulationen, Fortschritt, Klassenmitgliedschaften) wurden gelöscht. Diese E-Mail ist die letzte, die du von uns bekommst.',
      ) +
      p('Wenn du die Löschung nicht selbst veranlasst hast, antworte bitte auf diese E-Mail.'),
  ),
});
