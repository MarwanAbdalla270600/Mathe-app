import { ChangeDetectionStrategy, Component, inject, input, signal } from '@angular/core';
import { Button, Card } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { problemMessage } from '../../core/api/problem';

/** Seite für Erziehungsberechtigte (Link aus der E-Mail). Zustimmung erfolgt erst per Klick, nicht beim Öffnen. */
@Component({
  selector: 'mmp-guardian-consent-page',
  imports: [Button, Card],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="mx-auto max-w-xl">
      <h1 class="text-2xl font-bold">Zustimmung zur Nutzung von MatheMaturaPilot</h1>
      @if (childName(); as name) {
        <mmp-card class="mt-6"
          ><p role="status">
            Vielen Dank! {{ name }} kann jetzt mit dem Lernen beginnen. Sie können die Zustimmung
            jederzeit per E-Mail an datenschutz&#64;mathematurapilot.at widerrufen.
          </p></mmp-card
        >
      } @else {
        <mmp-card class="mt-6">
          <p>MatheMaturaPilot ist eine Lernplattform für Mathematik in österreichischen Schulen.</p>
          <ul class="mt-3 list-disc space-y-1 pl-5 text-fg-muted">
            <li>Gespeichert werden nur Lerndaten: Antworten, Fortschritt, Einstellungen.</li>
            <li>Alle Daten liegen in der EU. Keine Werbung, kein Tracking, keine Weitergabe.</li>
            <li>Das Konto kann jederzeit vollständig gelöscht werden.</li>
          </ul>
          @if (error()) {
            <p class="mt-4 rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error() }}
            </p>
          }
          <button
            mmpButton
            class="mt-5"
            type="button"
            [disabled]="!token()"
            [loading]="busy()"
            (click)="confirm()"
          >
            Ich stimme zu
          </button>
        </mmp-card>
      }
    </div>
  `,
})
export class GuardianConsentPage {
  readonly token = input<string>();
  private readonly api = inject(MeApi);
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly childName = signal<string | null>(null);

  protected async confirm(): Promise<void> {
    this.busy.set(true);
    try {
      this.childName.set((await this.api.confirmGuardianConsent(this.token()!)).childName);
    } catch (e) {
      this.error.set(problemMessage(e, 'Der Link ist ungültig oder abgelaufen.'));
    } finally {
      this.busy.set(false);
    }
  }
}
