import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { RouterLink } from '@angular/router';
import { AHS_CONTENT_AREAS } from '@mmp/domain';
import { AreaBadge, Button, Card, TranslatePipe } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';

/** Startseite für Gäste. Angemeldete Personen sehen das Dashboard (eigene Route). */
@Component({
  selector: 'mmp-home-page',
  imports: [TranslatePipe, RouterLink, AreaBadge, Button, Card],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <section class="py-6 sm:py-12">
      <h1 class="max-w-3xl text-3xl font-bold tracking-tight sm:text-4xl">
        {{ 'home.heading' | t }}
      </h1>
      <p class="mt-4 max-w-prose text-lg text-fg-muted">
        {{ 'home.lead' | t }}
      </p>
      <div class="mt-6 flex flex-wrap gap-3">
        <a routerLink="/registrieren" mmpButton size="lg">{{ 'shell.start' | t }}</a>
        <a routerLink="/anmelden" mmpButton size="lg" variant="secondary">{{
          'shell.signIn' | t
        }}</a>
      </div>
    </section>
    <section class="grid gap-4 sm:grid-cols-3" [attr.aria-label]="'home.features' | t">
      <mmp-card [heading]="'home.f1.title' | t" [level]="2">
        <p class="text-fg-muted">
          {{ 'home.f1.text' | t }}
        </p>
      </mmp-card>
      <mmp-card [heading]="'home.f2.title' | t" [level]="2">
        <p class="text-fg-muted">
          {{ 'home.f2.text' | t }}
        </p>
      </mmp-card>
      <mmp-card [heading]="'home.f3.title' | t" [level]="2">
        <p class="text-fg-muted">
          {{ 'home.f3.text' | t }}
        </p>
      </mmp-card>
    </section>
    <section class="mt-10" aria-labelledby="areas">
      <h2 id="areas" class="text-xl font-semibold">{{ 'home.areas' | t }}</h2>
      <ul class="mt-4 grid gap-3 sm:grid-cols-2">
        @for (area of areas; track area.code) {
          <li class="flex items-center gap-3 rounded-lg border border-border bg-surface p-4">
            <mmp-area-badge [code]="area.code" /> <span>{{ area.label | t }}</span>
          </li>
        }
      </ul>
      <p class="mt-4 text-sm text-fg-muted">
        {{ 'home.bhs' | t }}
      </p>
    </section>
  `,
})
export class HomePage {
  protected readonly auth = inject(AuthService);
  protected readonly areas = AHS_CONTENT_AREAS.map((code) => ({
    code,
    label: `area.${code}`,
  }));
}
