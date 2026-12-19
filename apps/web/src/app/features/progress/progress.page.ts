import { ChangeDetectionStrategy, Component, computed, inject, resource } from '@angular/core';
import { Router } from '@angular/router';
import {
  type AreaCode,
  Card,
  CompetenceHeatmap,
  type HeatmapCell,
  Skeleton,
  I18n,
  TranslatePipe,
} from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';

/** Alle Grundkompetenzen mit Beherrschung, Unsicherheit und nächster Wiederholung. */
@Component({
  selector: 'mmp-progress-page',
  imports: [TranslatePipe, Card, CompetenceHeatmap, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'title.progress' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      {{ 'progress.lead' | t }}
    </p>
    @if (data.value(); as d) {
      <mmp-card class="mt-6" [heading]="'progress.overview' | t">
        <mmp-competence-heatmap [cells]="cells()" (selectCompetence)="practice($event)" />
      </mmp-card>
      <mmp-card class="mt-6" [heading]="'progress.details' | t">
        <div class="overflow-x-auto">
          <table class="w-full text-left text-sm">
            <caption class="sr-only">
              {{
                'progress.caption' | t
              }}
            </caption>
            <thead class="border-b border-border text-fg-muted">
              <tr>
                <th class="py-2">{{ 'progress.col.competence' | t }}</th>
                <th>{{ 'progress.col.mastery' | t }}</th>
                <th>{{ 'progress.col.solved' | t }}</th>
                <th>{{ 'progress.col.review' | t }}</th>
              </tr>
            </thead>
            <tbody>
              @for (c of practiced(); track c.code) {
                <tr class="border-b border-border">
                  <td class="py-2">
                    <span class="font-medium">{{ c.code }}</span>
                    <span class="text-fg-muted">{{ c.description }}</span>
                  </td>
                  <td>
                    {{ pct(c.mastery!) }}
                    @if (c.uncertain) {
                      <span class="text-fg-muted"> ({{ 'progress.fewData' | t }})</span>
                    }
                  </td>
                  <td>{{ c.correct }} / {{ c.attempts }}</td>
                  <td>{{ c.due ? date(c.due) : '–' }}</td>
                </tr>
              } @empty {
                <tr>
                  <td colspan="4" class="py-3 text-fg-muted">{{ 'progress.none' | t }}</td>
                </tr>
              }
            </tbody>
          </table>
        </div>
      </mmp-card>
    } @else {
      <mmp-skeleton class="mt-6" height="20rem" />
    }
  `,
})
export class ProgressPage {
  protected readonly i18n = inject(I18n);
  private readonly api = inject(AnalyticsApi);
  private readonly router = inject(Router);
  protected readonly data = resource({ loader: () => this.api.dashboard() });

  protected readonly cells = computed<HeatmapCell[]>(() =>
    (this.data.value()?.competences ?? []).map((c) => ({
      code: c.code,
      area: (['AG', 'FA', 'AN', 'WS'].includes(c.area) ? c.area : 'BHS') as AreaCode,
      description: c.description,
      mastery: c.mastery,
    })),
  );
  protected readonly practiced = computed(() =>
    (this.data.value()?.competences ?? []).filter((c) => c.mastery !== null),
  );

  protected practice(code: string): void {
    void this.router.navigate(['/ueben'], { queryParams: { kompetenz: code } });
  }
  protected pct(x: number): string {
    return `${Math.round(x * 100)} %`;
  }
  protected date(iso: string): string {
    const d = new Date(iso);
    return d <= new Date()
      ? this.i18n.t('progress.due')
      : this.i18n.date(d, { day: 'numeric', month: 'short' });
  }
}
