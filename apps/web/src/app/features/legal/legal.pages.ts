import { HttpClient } from '@angular/common/http';
import {
  ChangeDetectionStrategy,
  Component,
  Injectable,
  inject,
  input,
  signal,
} from '@angular/core';
import { I18n, TranslatePipe } from '@mmp/ui';
import { firstValueFrom } from 'rxjs';

interface LegalInfo {
  readonly operator?: string;
  readonly address?: string;
  readonly email?: string;
  readonly uid?: string;
  readonly hosting?: string;
}

/** Betreiberangaben aus der API (Umgebungsvariablen LEGAL_*), einmal pro Sitzung geladen. */
@Injectable({ providedIn: 'root' })
export class LegalInfoStore {
  private readonly http = inject(HttpClient);
  private loading?: Promise<void>;
  readonly info = signal<LegalInfo>({});

  load(): Promise<void> {
    this.loading ??= firstValueFrom(this.http.get<LegalInfo>('/api/v1/legal'))
      .then((i) => this.info.set(i))
      .catch(() => undefined);
    return this.loading;
  }
}

/** Gibt Betreiber, Anschrift, E-Mail (und optional UID) aus; fehlt etwas, steht ein Hinweis da. */
@Component({
  selector: 'mmp-operator',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @let i = store.info();
    @if (i.operator) {
      <p>
        {{ i.operator }}<br />
        @if (i.address) {
          {{ i.address }}<br />
        }
        @if (i.email) {
          <a [href]="'mailto:' + i.email">{{ i.email }}</a>
        }
        @if (withUid() && i.uid) {
          <br />{{ en() ? 'VAT ID' : 'UID' }}: {{ i.uid }}
        }
      </p>
    } @else {
      <p>
        {{ en() ? '[Operator details not configured]' : '[Betreiberangaben nicht konfiguriert]' }}
      </p>
    }
  `,
})
export class OperatorInfo {
  readonly withUid = input(false);
  readonly en = input(false);
  protected readonly store = inject(LegalInfoStore);
  constructor() {
    void this.store.load();
  }
}

/** Nur die Kontaktadresse (für Barrierefreiheit). */
@Component({
  selector: 'mmp-operator-email',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `@if (store.info().email; as e) {
      <a [href]="'mailto:' + e">{{ e }}</a>
    } @else {
      [–]
    }`,
})
export class OperatorEmail {
  protected readonly store = inject(LegalInfoStore);
  constructor() {
    void this.store.load();
  }
}

/**
 * Rechtstexte. Die Betreiberangaben kommen aus der Konfiguration (LEGAL_* in der API-Umgebung,
 * siehe docs/deployment.md); die Texte selbst sollten vor dem Livegang juristisch geprüft werden.
 */
@Component({
  selector: 'mmp-privacy-page',
  imports: [TranslatePipe, OperatorInfo],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
      @if (i18n.lang() === 'en') {
        <h1 class="text-2xl font-bold">Privacy policy</h1>
        <p>As of December 2026 · Version 2026-12</p>
        <p class="text-sm text-fg-muted">{{ 'legal.bindingNote' | t }}</p>
        <h2 class="mt-6 text-lg font-semibold">Who is responsible?</h2>
        <mmp-operator [en]="true" />
        <h2 class="mt-6 text-lg font-semibold">What data do we process?</h2>
        <ul>
          <li>
            <strong>Account:</strong> email address, display name, password (stored only as an
            Argon2id hash).
          </li>
          <li>
            <strong>Profile:</strong> school type, year of birth (not the date), planned Matura
            date, learning goals, settings.
          </li>
          <li>
            <strong>Learning data:</strong> answers, hints used, time spent, exam simulations,
            competence values calculated from them, study plan, streaks.
          </li>
          <li>
            <strong>Technical:</strong> session cookie (HttpOnly), IP address and browser identifier
            to secure the session.
          </li>
          <li>
            <strong>Feedback:</strong> if you send feedback in the app: your message, the page and
            task you were on, screen size and browser.
          </li>
        </ul>
        <h2 class="mt-6 text-lg font-semibold">For what purpose and on what legal basis?</h2>
        <p>
          To provide the learning platform (Art. 6(1)(b) GDPR). The platform is intended for Matura
          candidates aged 14 and over (§ 4(4) DSG). Reminders only with consent (Art. 6(1)(a) GDPR).
        </p>
        <h2 class="mt-6 text-lg font-semibold">What we do not do</h2>
        <p>
          No advertising, no tracking, no disclosure to third parties, no profiling for purposes
          other than learning. No third-party content (fonts, scripts) is loaded.
        </p>
        <h2 class="mt-6 text-lg font-semibold">Where is the data stored?</h2>
        <p>
          Exclusively on servers in the European Union.
          @if (legal.info().hosting; as h) {
            Hosting: {{ h }}.
          }
        </p>
        <h2 class="mt-6 text-lg font-semibold">Who can see my data?</h2>
        <p>
          Only you. There are no teacher or parent accounts; your progress is visible only in your
          own account. Feedback you send is read by the operator team to improve the app.
        </p>
        <h2 class="mt-6 text-lg font-semibold">AI tutor (optional)</h2>
        <p>
          If the AI tutor is enabled on this platform and you ask it a question, only the task text
          and your question are sent to the AI provider – without name, email address or other
          account data. Nothing is transmitted unless you ask the tutor a question.
        </p>
        <h2 class="mt-6 text-lg font-semibold">Your rights</h2>
        <p>
          You can request access and a data export, and delete your account, yourself at any time in
          your profile. You also have the right to rectification, restriction, objection and to
          lodge a complaint with the Austrian Data Protection Authority (dsb.gv.at).
        </p>
        <h2 class="mt-6 text-lg font-semibold">Retention period</h2>
        <p>
          As long as your account exists. After deletion, all personal data is also removed from
          backups within 30 days.
        </p>
      } @else {
        <h1 class="text-2xl font-bold">Datenschutzerklärung</h1>
        <p>Stand: Dezember 2026 · Version 2026-12</p>
        <h2 class="mt-6 text-lg font-semibold">Wer ist verantwortlich?</h2>
        <mmp-operator />
        <h2 class="mt-6 text-lg font-semibold">Welche Daten verarbeiten wir?</h2>
        <ul>
          <li>
            <strong>Konto:</strong> E-Mail-Adresse, Anzeigename, Passwort (nur als Argon2id-Hash).
          </li>
          <li>
            <strong>Profil:</strong> Schultyp, Geburtsjahr (nicht das Datum), geplanter
            Maturatermin, Lernziele, Einstellungen.
          </li>
          <li>
            <strong>Lerndaten:</strong> Antworten, genutzte Hinweise, Bearbeitungszeiten,
            Prüfungssimulationen, daraus berechnete Kompetenzwerte, Lernplan, Lernserien.
          </li>
          <li>
            <strong>Technisch:</strong> Sitzungs-Cookie (HttpOnly), IP-Adresse und Browserkennung
            zur Absicherung der Sitzung.
          </li>
          <li>
            <strong>Feedback:</strong> Wenn du über „Feedback“ eine Rückmeldung sendest: deine
            Nachricht, die Seite und Aufgabe, auf der du warst, Bildschirmgröße und Browser.
          </li>
        </ul>
        <h2 class="mt-6 text-lg font-semibold">Wofür und auf welcher Grundlage?</h2>
        <p>
          Zur Bereitstellung der Lernplattform (Art. 6 Abs. 1 lit. b DSGVO). Die Plattform richtet
          sich an Maturantinnen und Maturanten ab 14 Jahren (§ 4 Abs. 4 DSG). Erinnerungen nur mit
          Einwilligung (Art. 6 Abs. 1 lit. a DSGVO).
        </p>
        <h2 class="mt-6 text-lg font-semibold">Was wir nicht tun</h2>
        <p>
          Keine Werbung, kein Tracking, keine Weitergabe an Dritte, keine Profilbildung zu anderen
          Zwecken als dem Lernen. Keine Inhalte von Drittanbietern (Schriften, Skripte) werden
          geladen.
        </p>
        <h2 class="mt-6 text-lg font-semibold">Wo werden die Daten gespeichert?</h2>
        <p>
          Ausschließlich auf Servern in der Europäischen Union.
          @if (legal.info().hosting; as h) {
            Hosting: {{ h }}.
          }
        </p>
        <h2 class="mt-6 text-lg font-semibold">Wer sieht meine Daten?</h2>
        <p>
          Nur du. Es gibt keine Lehrer- oder Elternkonten; dein Lernfortschritt ist ausschließlich
          in deinem eigenen Konto sichtbar. Rückmeldungen, die du über „Feedback“ sendest, liest das
          Betreiberteam, um die App zu verbessern.
        </p>
        <h2 class="mt-6 text-lg font-semibold">KI-Tutor (optional)</h2>
        <p>
          Ist der KI-Tutor auf dieser Plattform aktiviert und stellst du ihm eine Frage, werden nur
          der Aufgabentext und deine Frage an den KI-Anbieter übermittelt – ohne Name,
          E-Mail-Adresse oder andere Kontodaten. Ohne Frage an den Tutor findet keine Übermittlung
          statt.
        </p>
        <h2 class="mt-6 text-lg font-semibold">Deine Rechte</h2>
        <p>
          Auskunft und Datenexport sowie Löschung deines Kontos kannst du jederzeit selbst im Profil
          auslösen. Außerdem hast du das Recht auf Berichtigung, Einschränkung, Widerspruch und
          Beschwerde bei der österreichischen Datenschutzbehörde (dsb.gv.at).
        </p>
        <h2 class="mt-6 text-lg font-semibold">Speicherdauer</h2>
        <p>
          Solange dein Konto besteht. Nach Löschung werden alle personenbezogenen Daten innerhalb
          von 30 Tagen auch aus Sicherungen entfernt.
        </p>
      }
    </article>
  `,
})
export class PrivacyPage {
  protected readonly i18n = inject(I18n);
  protected readonly legal = inject(LegalInfoStore);
}

@Component({
  selector: 'mmp-imprint-page',
  imports: [TranslatePipe, OperatorInfo],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
      @if (i18n.lang() === 'en') {
        <h1 class="text-2xl font-bold">Legal notice</h1>
        <p class="text-sm text-fg-muted">{{ 'legal.bindingNote' | t }}</p>
        <p>Disclosure pursuant to § 25 MedienG and information pursuant to § 5 ECG:</p>
        <mmp-operator [en]="true" [withUid]="true" />
        <p>
          Basic orientation: learning platform to prepare for the central mathematics Matura in
          Austria.
        </p>
        <p>
          Unless marked otherwise, all tasks are original works of the MatheMaturaPilot editorial
          team (CC BY-SA 4.0). The tasks follow the format and level of the standardised
          school-leaving examination (SRDP) but are not official exam tasks.
        </p>
      } @else {
        <h1 class="text-2xl font-bold">Impressum</h1>
        <p>Offenlegung gemäß § 25 MedienG und Informationen gemäß § 5 ECG:</p>
        <mmp-operator [withUid]="true" />
        <p>
          Grundlegende Richtung: Lernplattform zur Vorbereitung auf die Mathematik-Zentralmatura in
          Österreich.
        </p>
        <p>
          Alle Aufgaben sind eigene Werke der MatheMaturaPilot-Redaktion (CC BY-SA 4.0), sofern
          nicht anders gekennzeichnet. Die Aufgaben orientieren sich an Format und Niveau der
          standardisierten Reife- und Diplomprüfung (SRDP), sind aber keine offiziellen
          Prüfungsaufgaben.
        </p>
      }
    </article>
  `,
})
export class ImprintPage {
  protected readonly i18n = inject(I18n);
}

@Component({
  selector: 'mmp-accessibility-page',
  imports: [TranslatePipe, OperatorEmail],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
      @if (i18n.lang() === 'en') {
        <h1 class="text-2xl font-bold">Accessibility statement</h1>
        <p class="text-sm text-fg-muted">{{ 'legal.bindingNote' | t }}</p>
        <p>
          We aim to conform to WCAG 2.2 Level AA. All functions can be operated by keyboard,
          formulas are also output as MathML (screen readers), charts have text alternatives and
          colour never carries information on its own.
        </p>
        <h2 class="mt-6 text-lg font-semibold">Known limitations</h2>
        <ul>
          <li>
            The formula input (MathLive) works with screen readers, but complex expressions may be
            announced incompletely depending on the screen reader. Alternatively, an answer can be
            entered as text (e.g.
            <code>3/4</code>).
          </li>
          <li>
            Construction tasks on graphs can be operated with the arrow keys; very fine positioning
            is faster with a mouse.
          </li>
        </ul>
        <h2 class="mt-6 text-lg font-semibold">Feedback</h2>
        <p>
          Found a barrier? Write to us: <mmp-operator-email />. If our answer is not satisfactory,
          you can contact the FFG complaints office (Web Accessibility Act).
        </p>
      } @else {
        <h1 class="text-2xl font-bold">Erklärung zur Barrierefreiheit</h1>
        <p>
          Wir streben die Konformität mit WCAG 2.2 Level AA an. Alle Funktionen sind per Tastatur
          bedienbar, Formeln werden zusätzlich als MathML ausgegeben (Screenreader), Diagramme haben
          Textalternativen und Farben tragen nie allein Information.
        </p>
        <h2 class="mt-6 text-lg font-semibold">Bekannte Einschränkungen</h2>
        <ul>
          <li>
            Die Formel-Eingabe (MathLive) ist mit Screenreadern nutzbar, die Ansage komplexer
            Ausdrücke kann aber je nach Screenreader unvollständig sein. Alternativ kann eine
            Antwort als Text (z. B. <code>3/4</code>) eingegeben werden.
          </li>
          <li>
            Konstruktionsaufgaben am Graphen sind über Pfeiltasten bedienbar; sehr feine
            Positionierungen sind per Maus schneller.
          </li>
        </ul>
        <h2 class="mt-6 text-lg font-semibold">Feedback</h2>
        <p>
          Barrieren gefunden? Schreib uns: <mmp-operator-email />. Wenn wir nicht zufriedenstellend
          antworten, kannst du dich an die Beschwerdestelle der FFG wenden
          (Web-Zugänglichkeits-Gesetz).
        </p>
      }
    </article>
  `,
})
export class AccessibilityPage {
  protected readonly i18n = inject(I18n);
}

@Component({
  selector: 'mmp-terms-page',
  imports: [TranslatePipe],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
      @if (i18n.lang() === 'en') {
        <h1 class="text-2xl font-bold">Terms of use</h1>
        <p>Version 2026-12</p>
        <p class="text-sm text-fg-muted">{{ 'legal.bindingNote' | t }}</p>
        <ul>
          <li>Use is free of charge. An account is personal and may not be passed on.</li>
          <li>Use is possible from the age of 14.</li>
          <li>
            Exam simulations and grade forecasts are a guide, not a guarantee of the Matura result.
          </li>
          <li>
            Tasks with the source “SRDP” are based on the BMB task pool and are licensed under CC BY
            4.0 – data source: Bundesministerium für Bildung. They have been adapted for the
            platform (new numbers for each practice, adjusted wording).
          </li>
          <li>
            We may develop the service further; we will inform you of significant changes in good
            time.
          </li>
        </ul>
      } @else {
        <h1 class="text-2xl font-bold">Nutzungsbedingungen</h1>
        <p>Version 2026-12</p>
        <ul>
          <li>
            Die Nutzung ist kostenlos. Ein Konto ist persönlich und darf nicht weitergegeben werden.
          </li>
          <li>Die Nutzung ist ab 14 Jahren möglich.</li>
          <li>
            Prüfungssimulationen und Notenprognosen sind eine Orientierung, keine Garantie für das
            Ergebnis der Matura.
          </li>
          <li>
            Aufgaben mit der Quelle „SRDP“ beruhen auf dem Aufgabenpool des BMB und stehen unter CC
            BY 4.0 – Datenquelle: Bundesministerium für Bildung. Sie wurden für die Plattform
            bearbeitet (neue Zahlen je Übung, angepasste Formulierungen).
          </li>
          <li>
            Wir dürfen das Angebot weiterentwickeln; über wesentliche Änderungen informieren wir
            rechtzeitig.
          </li>
        </ul>
      }
    </article>
  `,
})
export class TermsPage {
  protected readonly i18n = inject(I18n);
}
