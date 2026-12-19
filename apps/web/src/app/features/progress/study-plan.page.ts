import { ChangeDetectionStrategy, Component, inject, resource } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Badge, Button, Card, Skeleton, I18n, TranslatePipe } from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';

/** Wochenplan bis zur Matura, abgeleitet aus Profil (Termin, Wochenzeit) und Fortschritt. */
@Component({
  selector: 'mmp-study-plan-page',
  imports: [TranslatePipe, Badge, Button, Card, Skeleton, RouterLink],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'plan.heading' | t }}</h1>
    @if (plan.value(); as p) {
      <p class="mt-2 max-w-prose text-fg-muted">
        {{ 'plan.minutes' | t: { n: p.weeklyMinutes } }}
        @if (p.maturaDate) {
          · {{ 'plan.maturaOn' | t: { date: date(p.maturaDate) } }}
        }
        – {{ 'plan.adapts' | t }}
      </p>
      @if (p.assumptions.length) {
        <ul class="mt-3 list-disc pl-5 text-sm text-fg-muted">
          @for (a of p.assumptions; track $index) {
            <li>{{ a }}</li>
          }
        </ul>
        <a routerLink="/profil" mmpButton variant="ghost" size="sm" class="mt-2">{{
          'plan.setProfile' | t
        }}</a>
      }
      <ol class="mt-6 grid gap-4 md:grid-cols-2">
        @for (w of p.weeks; track w.weekStart; let first = $first) {
          <li>
            <mmp-card
              [heading]="w.label + ' · ' + ('plan.from' | t: { date: date(w.weekStart) })"
              [level]="2"
            >
              @if (first) {
                <mmp-badge tone="primary" class="mb-2">{{ 'plan.thisWeek' | t }}</mmp-badge>
              }
              @if (w.focus.length) {
                <ul class="space-y-1 text-sm">
                  @for (f of w.focus; track f.code) {
                    <li>
                      <a
                        class="font-medium text-primary underline"
                        routerLink="/ueben"
                        [queryParams]="{ kompetenz: f.code }"
                        >{{ f.code }}</a
                      >
                      {{ f.description }}
                    </li>
                  }
                </ul>
              }
              <ul class="mt-2 list-disc pl-5 text-sm text-fg-muted">
                @for (a of w.activities; track $index) {
                  @if (!a.endsWith('üben')) {
                    <li>{{ a }}</li>
                  }
                }
              </ul>
            </mmp-card>
          </li>
        }
      </ol>
    } @else {
      <mmp-skeleton class="mt-6" height="20rem" />
    }
  `,
})
export class StudyPlanPage {
  protected readonly i18n = inject(I18n);
  private readonly api = inject(AnalyticsApi);
  protected readonly plan = resource({ loader: () => this.api.plan() });
  protected date(iso: string): string {
    return this.i18n.date(new Date(iso), { day: 'numeric', month: 'long' });
  }
}
