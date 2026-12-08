import { ChangeDetectionStrategy, Component, computed, inject, resource } from '@angular/core';
import { Router } from '@angular/router';
import { type AreaCode, Card, CompetenceHeatmap, type HeatmapCell, Skeleton } from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';

/** Alle Grundkompetenzen mit Beherrschung, Unsicherheit und nächster Wiederholung. */
@Component({
  selector: 'mmp-progress-page',
  imports: [Card, CompetenceHeatmap, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">Fortschritt</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      Die Beherrschung schätzt, wie wahrscheinlich du eine mittelschwere Aufgabe zu dieser Kompetenz
      löst. Mit wenigen Antworten ist der Wert noch unsicher. Wähle eine Kachel, um gezielt zu üben.
    </p>
    @if (data.value(); as d) {
      <mmp-card class="mt-6" heading="Kompetenz-Übersicht">
        <mmp-competence-heatmap [cells]="cells()" (selectCompetence)="practice($event)" />
      </mmp-card>
      <mmp-card class="mt-6" heading="Details">
        <div class="overflow-x-auto">
          <table class="w-full text-left text-sm">
            <caption class="sr-only">
              Beherrschung pro Grundkompetenz
            </caption>
            <thead class="border-b border-border text-fg-muted">
              <tr>
                <th class="py-2">Kompetenz</th>
                <th>Beherrschung</th>
                <th>Gelöst</th>
                <th>Wiederholung</th>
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
                      <span class="text-fg-muted"> (wenig Daten)</span>
                    }
                  </td>
                  <td>{{ c.correct }} / {{ c.attempts }}</td>
                  <td>{{ c.due ? date(c.due) : '–' }}</td>
                </tr>
              } @empty {
                <tr>
                  <td colspan="4" class="py-3 text-fg-muted">Noch keine Kompetenz geübt.</td>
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
  private readonly api = inject(AnalyticsApi);
  private readonly router = inject(Router);
  protected readonly data = resource({ loader: () => this.api.dashboard() });

  protected readonly cells = computed<HeatmapCell[]>(() =>
    (this.data.value()?.competences ?? []).map((c) => ({
      code: c.code,
      area: (['AG', 'FA', 'AN', 'WS', 'SEK1'].includes(c.area) ? c.area : 'BHS') as AreaCode,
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
      ? 'fällig'
      : d.toLocaleDateString('de-AT', { day: 'numeric', month: 'short' });
  }
}
