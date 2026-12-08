import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { RouterLink } from '@angular/router';
import { AHS_CONTENT_AREA_LABELS, AHS_CONTENT_AREAS } from '@mmp/domain';
import { AreaBadge, Button, Card } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';

/** Startseite für Gäste. Angemeldete Personen sehen das Dashboard (eigene Route). */
@Component({
  selector: 'mmp-home-page',
  imports: [RouterLink, AreaBadge, Button, Card],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <section class="py-6 sm:py-12">
      <h1 class="max-w-3xl text-3xl font-bold tracking-tight sm:text-4xl">
        Mathe-Matura in Österreich – sicher vorbereitet.
      </h1>
      <p class="mt-4 max-w-prose text-lg text-fg-muted">
        Üben im Format der SRDP, Matura-Simulationen mit echter Zeit und Notenschlüssel, und ein
        persönlicher Plan, der genau zeigt, wo du stehst – für AHS und BHS.
      </p>
      <div class="mt-6 flex flex-wrap gap-3">
        <a routerLink="/registrieren" mmpButton size="lg">Kostenlos starten</a>
        <a routerLink="/anmelden" mmpButton size="lg" variant="secondary">Anmelden</a>
      </div>
    </section>
    <section class="grid gap-4 sm:grid-cols-3" aria-label="Funktionen">
      <mmp-card heading="Üben wie bei der Matura" [level]="2">
        <p class="text-fg-muted">
          Multiple Choice, Lückentexte, Zuordnungen und offene Aufgaben – mit Formel-Eingabe,
          gestuften Hinweisen und Lösungswegen.
        </p>
      </mmp-card>
      <mmp-card heading="Prüfung simulieren" [level]="2">
        <p class="text-fg-muted">
          Teil 1 und Teil 2 (bzw. Teil A und B) mit Timer, Punkten und Note von 1 bis 5.
        </p>
      </mmp-card>
      <mmp-card heading="Stärken und Lücken sehen" [level]="2">
        <p class="text-fg-muted">
          Kompetenz-Heatmap, Matura-Bereitschaft und ein Wochenplan bis zu deinem Termin.
        </p>
      </mmp-card>
    </section>
    <section class="mt-10" aria-labelledby="areas">
      <h2 id="areas" class="text-xl font-semibold">Alle Inhaltsbereiche der AHS-Matura</h2>
      <ul class="mt-4 grid gap-3 sm:grid-cols-2">
        @for (area of areas; track area.code) {
          <li class="flex items-center gap-3 rounded-lg border border-border bg-surface p-4">
            <mmp-area-badge [code]="area.code" /> <span>{{ area.label }}</span>
          </li>
        }
      </ul>
      <p class="mt-4 text-sm text-fg-muted">
        Dazu: Angewandte Mathematik (BHS, Teil A und B) und Grundlagen aus der Unterstufe.
      </p>
    </section>
  `,
})
export class HomePage {
  protected readonly auth = inject(AuthService);
  protected readonly areas = AHS_CONTENT_AREAS.map((code) => ({
    code,
    label: AHS_CONTENT_AREA_LABELS[code],
  }));
}
