import { ChangeDetectionStrategy, Component, computed, inject, resource } from '@angular/core';
import { RouterLink } from '@angular/router';
import {
  AreaBadge,
  type AreaCode,
  BarChart,
  Button,
  Card,
  ProgressBar,
  ProgressRing,
  Skeleton,
  I18n,
  TranslatePipe,
} from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';
import { AuthService } from '../../core/auth/auth.service';
import { EngagementCard } from './engagement-card';
import { areaOf } from '../practice/area';
import { RecommendationList } from './recommendation-list';

/** Startseite für Angemeldete: Bereitschaft, nächste Schritte, Aktivität. */
@Component({
  selector: 'mmp-dashboard-page',
  imports: [
    TranslatePipe,
    RouterLink,
    AreaBadge,
    BarChart,
    Button,
    Card,
    ProgressBar,
    ProgressRing,
    Skeleton,
    RecommendationList,
    EngagementCard,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">
      {{ 'dashboard.hello' | t: { name: auth.me()?.name ?? '' } }}
    </h1>

    @if (!isLearner()) {
      <mmp-card class="mt-6" [heading]="'dashboard.start' | t">
        <div class="flex flex-wrap gap-3">
          <a routerLink="/lernen" mmpButton>{{ 'dashboard.curriculum' | t }}</a>
          @if (auth.can('content:review')) {
            <a routerLink="/redaktion" mmpButton variant="secondary">{{ 'title.editor' | t }}</a>
          }
        </div>
      </mmp-card>
    } @else if (dashboard.value(); as d) {
      @if (path.value(); as lp) {
        <mmp-card class="mt-6 block" [heading]="'path.heading' | t">
          @if (lp.next; as n) {
            <div class="flex flex-wrap items-start gap-4">
              <mmp-area-badge [code]="areaOf(n.competence)" [text]="n.competence" />
              <div class="min-w-0 flex-1">
                <p class="font-medium">{{ n.description }}</p>
                <p class="mt-1 text-sm text-fg-muted">
                  <span class="font-medium">{{ 'stage.' + n.stage | t }}:</span>
                  {{ 'path.reason.' + n.stage | t }}
                </p>
              </div>
              <a mmpButton [routerLink]="['/lernen/kompetenz', n.competence]">{{
                'path.go' | t
              }}</a>
            </div>
          } @else {
            <p class="text-sm">{{ 'path.done' | t }}</p>
          }
          <mmp-progress-bar
            class="mt-4 block"
            [value]="lp.passCoverage"
            [label]="'path.coverage' | t"
          />
          <p class="mt-2 text-sm text-fg-muted">{{ 'path.phase.' + lp.phase | t }}</p>
        </mmp-card>
      }
      <div class="mt-6 grid gap-6 lg:grid-cols-3">
        <mmp-card [heading]="'dashboard.readiness' | t" class="lg:col-span-1">
          <div class="flex flex-col items-center">
            <mmp-progress-ring [value]="d.readiness.overall" [label]="'dashboard.readiness' | t" />
          </div>
          <ul class="mt-4 space-y-1 text-sm text-fg-muted">
            @for (e of d.readiness.explanation; track $index) {
              <li>{{ e }}</li>
            }
          </ul>
          <div class="mt-4 space-y-2">
            @for (a of d.readiness.byArea; track a.area) {
              <div class="flex items-center gap-2">
                <mmp-area-badge [code]="areaCode(a.area)" [text]="a.area" />
                <mmp-progress-bar
                  class="flex-1"
                  [value]="a.value"
                  [label]="
                    'dashboard.areaPracticed'
                      | t: { area: a.area, practiced: a.practiced, total: a.total }
                  "
                />
              </div>
            }
          </div>
        </mmp-card>

        <mmp-card [heading]="'dashboard.nextSteps' | t" class="lg:col-span-2">
          @if (recommendations.value(); as recs) {
            <mmp-recommendation-list [items]="recs" />
          } @else {
            <mmp-skeleton height="8rem" />
          }
          <div class="mt-4 flex flex-wrap gap-3">
            <a routerLink="/ueben" mmpButton>{{ 'title.practice' | t }}</a>
            <a routerLink="/lernplan" mmpButton variant="secondary">{{ 'dashboard.myPlan' | t }}</a>
            <a routerLink="/fortschritt" mmpButton variant="ghost">{{
              'dashboard.allCompetences' | t
            }}</a>
          </div>
        </mmp-card>
      </div>

      <mmp-engagement-card class="mt-6 block" />

      <mmp-card class="mt-6" [heading]="'dashboard.activity' | t">
        <p class="mb-3 text-sm text-fg-muted">
          {{
            'dashboard.totals'
              | t
                : {
                    answers: d.totals.answers,
                    correct: d.totals.correct,
                    days: d.totals.activeDays,
                  }
          }}
        </p>
        <mmp-bar-chart
          [data]="activity()"
          [description]="'dashboard.activityChart' | t"
          color="var(--color-primary)"
        />
      </mmp-card>
    } @else if (dashboard.error()) {
      <mmp-card class="mt-6" [heading]="'dashboard.start' | t">
        <p class="text-fg-muted">
          {{ 'dashboard.empty' | t }}
        </p>
        <a routerLink="/ueben" mmpButton class="mt-3">{{ 'dashboard.firstPractice' | t }}</a>
      </mmp-card>
    } @else {
      <div class="mt-6 grid gap-6 lg:grid-cols-3" aria-busy="true">
        <mmp-skeleton height="18rem" /><mmp-skeleton class="lg:col-span-2" height="18rem" />
      </div>
    }
  `,
})
export class DashboardPage {
  protected readonly i18n = inject(I18n);
  protected readonly auth = inject(AuthService);
  private readonly api = inject(AnalyticsApi);
  protected readonly isLearner = computed(() => this.auth.me()?.role === 'student');
  protected readonly dashboard = resource({
    params: () => this.isLearner() || undefined,
    loader: () => this.api.dashboard(),
  });
  protected readonly path = resource({
    params: () => this.isLearner() || undefined,
    loader: () => this.api.path(),
  });
  protected readonly areaOf = areaOf;
  protected readonly recommendations = resource({
    params: () => this.isLearner() || undefined,
    loader: () => this.api.recommendations(),
  });

  protected readonly activity = computed(() =>
    (this.dashboard.value()?.activity ?? []).slice(-14).map((a) => ({
      label: this.i18n.date(a.day, { day: 'numeric', month: 'numeric' }),
      value: a.answers,
    })),
  );

  protected areaCode(a: string): AreaCode {
    return areaOf(`${a} `);
  }
}
