import { ChangeDetectionStrategy, Component } from '@angular/core';

/**
 * Rechtstexte. Platzhalter für Betreiberangaben sind markiert und müssen vor dem Livegang
 * mit den echten Daten ersetzt und juristisch geprüft werden (siehe docs/deployment.md).
 */
@Component({
  selector: 'mmp-privacy-page',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
      <h1 class="text-2xl font-bold">Datenschutzerklärung</h1>
      <p>Stand: Dezember 2026 · Version 2026-12</p>
      <h2 class="mt-6 text-lg font-semibold">Wer ist verantwortlich?</h2>
      <p>[Betreiber:in, Anschrift, E-Mail – vor Livegang eintragen]</p>
      <h2 class="mt-6 text-lg font-semibold">Welche Daten verarbeiten wir?</h2>
      <ul>
        <li>
          <strong>Konto:</strong> E-Mail-Adresse, Anzeigename, Passwort (nur als Argon2id-Hash).
        </li>
        <li>
          <strong>Profil:</strong> Schultyp, Schulstufe, Geburtsjahr (nicht das Datum), geplanter
          Maturatermin, Lernziele, Einstellungen.
        </li>
        <li>
          <strong>Lerndaten:</strong> Antworten, genutzte Hinweise, Bearbeitungszeiten,
          Prüfungssimulationen, daraus berechnete Kompetenzwerte, Lernplan, Lernserien.
        </li>
        <li>
          <strong>Technisch:</strong> Sitzungs-Cookie (HttpOnly), IP-Adresse und Browserkennung zur
          Absicherung der Sitzung.
        </li>
      </ul>
      <h2 class="mt-6 text-lg font-semibold">Wofür und auf welcher Grundlage?</h2>
      <p>
        Zur Bereitstellung der Lernplattform (Art. 6 Abs. 1 lit. b DSGVO), bei unter 14-Jährigen mit
        Zustimmung der Erziehungsberechtigten (§ 4 Abs. 4 DSG). Erinnerungen nur mit Einwilligung
        (Art. 6 Abs. 1 lit. a DSGVO).
      </p>
      <h2 class="mt-6 text-lg font-semibold">Was wir nicht tun</h2>
      <p>
        Keine Werbung, kein Tracking, keine Weitergabe an Dritte, keine Profilbildung zu anderen
        Zwecken als dem Lernen. Keine Inhalte von Drittanbietern (Schriften, Skripte) werden
        geladen.
      </p>
      <h2 class="mt-6 text-lg font-semibold">Wo werden die Daten gespeichert?</h2>
      <p>Ausschließlich auf Servern in der Europäischen Union.</p>
      <h2 class="mt-6 text-lg font-semibold">Lehrkräfte</h2>
      <p>
        Wenn du einer Klasse beitrittst, sieht deine Lehrkraft deinen Namen, wann du zuletzt geübt
        hast, wie viele Aufgaben du in den letzten 7 Tagen beantwortet hast und welche Aufträge du
        erledigt hast – nicht deine einzelnen Antworten. Durchschnittswerte der Klasse werden erst
        ab fünf Personen angezeigt. Du kannst eine Klasse jederzeit verlassen.
      </p>
      <h2 class="mt-6 text-lg font-semibold">KI-Tutor (optional)</h2>
      <p>
        Ist der KI-Tutor auf dieser Plattform aktiviert und stellst du ihm eine Frage, werden nur
        der Aufgabentext und deine Frage an den KI-Anbieter übermittelt – ohne Name, E-Mail-Adresse
        oder andere Kontodaten. Ohne Frage an den Tutor findet keine Übermittlung statt.
      </p>
      <h2 class="mt-6 text-lg font-semibold">Deine Rechte</h2>
      <p>
        Auskunft und Datenexport sowie Löschung deines Kontos kannst du jederzeit selbst im Profil
        auslösen. Außerdem hast du das Recht auf Berichtigung, Einschränkung, Widerspruch und
        Beschwerde bei der österreichischen Datenschutzbehörde (dsb.gv.at).
      </p>
      <h2 class="mt-6 text-lg font-semibold">Speicherdauer</h2>
      <p>
        Solange dein Konto besteht. Nach Löschung werden alle personenbezogenen Daten innerhalb von
        30 Tagen auch aus Sicherungen entfernt.
      </p>
    </article>
  `,
})
export class PrivacyPage {}

@Component({
  selector: 'mmp-imprint-page',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
      <h1 class="text-2xl font-bold">Impressum</h1>
      <p>Offenlegung gemäß § 25 MedienG und Informationen gemäß § 5 ECG:</p>
      <p>[Medieninhaber:in, Anschrift, Kontakt, ggf. UID – vor Livegang eintragen]</p>
      <p>
        Grundlegende Richtung: Lernplattform zur Vorbereitung auf Mathematik-Schularbeiten und die
        Mathematik-Matura in Österreich.
      </p>
      <p>
        Alle Aufgaben sind eigene Werke der MatheMaturaPilot-Redaktion (CC BY-SA 4.0), sofern nicht
        anders gekennzeichnet. Die Aufgaben orientieren sich an Format und Niveau der
        standardisierten Reife- und Diplomprüfung (SRDP), sind aber keine offiziellen
        Prüfungsaufgaben.
      </p>
    </article>
  `,
})
export class ImprintPage {}

@Component({
  selector: 'mmp-accessibility-page',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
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
          Ausdrücke kann aber je nach Screenreader unvollständig sein. Alternativ kann eine Antwort
          als Text (z. B. <code>3/4</code>) eingegeben werden.
        </li>
        <li>
          Konstruktionsaufgaben am Graphen sind über Pfeiltasten bedienbar; sehr feine
          Positionierungen sind per Maus schneller.
        </li>
      </ul>
      <h2 class="mt-6 text-lg font-semibold">Feedback</h2>
      <p>
        Barrieren gefunden? Schreib uns: [Kontakt – vor Livegang eintragen]. Wenn wir nicht
        zufriedenstellend antworten, kannst du dich an die Beschwerdestelle der FFG wenden
        (Web-Zugänglichkeits-Gesetz).
      </p>
    </article>
  `,
})
export class AccessibilityPage {}

@Component({
  selector: 'mmp-terms-page',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <article class="mmp-prose">
      <h1 class="text-2xl font-bold">Nutzungsbedingungen</h1>
      <p>Version 2026-12</p>
      <ul>
        <li>
          Die Nutzung ist kostenlos. Ein Konto ist persönlich und darf nicht weitergegeben werden.
        </li>
        <li>Unter 14 Jahren ist die Zustimmung eines Elternteils nötig.</li>
        <li>
          Prüfungssimulationen und Notenprognosen sind eine Orientierung, keine Garantie für das
          Ergebnis der Matura.
        </li>
        <li>Lehrkräfte dürfen Klassendaten nur für schulische Zwecke verwenden.</li>
        <li>
          Wir dürfen das Angebot weiterentwickeln; über wesentliche Änderungen informieren wir
          rechtzeitig.
        </li>
      </ul>
    </article>
  `,
})
export class TermsPage {}
