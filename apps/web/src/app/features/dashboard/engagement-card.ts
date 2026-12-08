import { ChangeDetectionStrategy, Component, computed, inject, resource } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Achievement, Card, ProgressBar, Skeleton } from '@mmp/ui';
import { EngagementApi } from '../../core/api/engagement-api';

/**
 * Serie, Tagesziel und Abzeichen. Bewusst ohne Ranglisten oder Verlustangst-Mechaniken:
 * Eine verpasste Serie wird nicht dramatisiert, das Tagesziel ist frei wählbar.
 */
@Component({
  selector: 'mmp-engagement-card',
  imports: [RouterLink, Achievement, Card, ProgressBar, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-card heading="Dranbleiben">
      @if (data.value(); as e) {
        <div class="grid gap-4 sm:grid-cols-2">
          <div>
            <p class="text-3xl font-bold" aria-describedby="streak-label">
              {{ e.streak.current }}
              <span aria-hidden="true">🔥</span>
            </p>
            <p id="streak-label" class="text-sm text-fg-muted">
              {{ e.streak.current === 1 ? 'Tag' : 'Tage' }} in Folge geübt · Rekord
              {{ e.streak.longest }}
              @if (!e.streak.activeToday && e.streak.current > 0) {
                · heute noch offen
              }
            </p>
          </div>
          <div>
            <mmp-progress-bar
              [value]="goalPercent()"
              [label]="'Tagesziel: ' + e.today.answers + ' von ' + e.dailyGoal + ' Teilaufgaben'"
            />
            <a routerLink="/profil" class="mt-1 inline-block text-sm underline">Tagesziel ändern</a>
          </div>
        </div>
        <h3 class="mt-5 text-sm font-medium">
          Abzeichen ({{ earnedCount() }} von {{ e.badges.length }})
        </h3>
        <ul class="mt-2 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
          @for (b of e.badges; track b.id) {
            <li>
              <mmp-achievement
                [heading]="b.title"
                [description]="b.description"
                [icon]="b.icon"
                [earned]="!!b.earnedAt"
              />
            </li>
          }
        </ul>
      } @else if (data.error()) {
        <p class="text-fg-muted">Serie und Abzeichen sind gerade nicht verfügbar.</p>
      } @else {
        <mmp-skeleton height="6rem" />
      }
    </mmp-card>
  `,
})
export class EngagementCard {
  private readonly api = inject(EngagementApi);
  protected readonly data = resource({ loader: () => this.api.overview() });
  protected readonly goalPercent = computed(() => {
    const e = this.data.value();
    return e ? Math.min(100, (100 * e.today.answers) / e.dailyGoal) : 0;
  });
  protected readonly earnedCount = computed(
    () => this.data.value()?.badges.filter((b) => b.earnedAt).length ?? 0,
  );
}
