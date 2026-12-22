import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import {
  AreaBadge,
  type AreaCode,
  BarChart,
  Button,
  Card,
  ProgressBar,
  Skeleton,
  I18n,
  TranslatePipe,
} from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';
import { EngagementApi } from '../../core/api/engagement-api';
import { PracticeApi } from '../../core/api/practice-api';
import { AuthService } from '../../core/auth/auth.service';
import { areaOf } from '../practice/area';
import { DashboardLayout, type WidgetId } from './dashboard-layout';
import { RecommendationList } from './recommendation-list';

/**
 * Startseite für Angemeldete. Schlicht gehalten: oben der nächste Schritt, darunter wenige
 * Kennzahlen; alle Bausteine lassen sich aus- und einblenden und umsortieren („Anpassen“).
 */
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
    Skeleton,
    RecommendationList,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="flex flex-wrap items-center justify-between gap-3">
      <h1 class="text-2xl font-semibold tracking-tight">
        {{ 'dashboard.hello' | t: { name: firstName() } }}
      </h1>
      @if (isLearner()) {
        <button
          mmpButton
          size="sm"
          variant="ghost"
          [attr.aria-expanded]="editing()"
          (click)="editing.set(!editing())"
        >
          {{ (editing() ? 'dashboard.customizeDone' : 'dashboard.customize') | t }}
        </button>
      }
    </div>

    @if (!isLearner()) {
      <mmp-card class="mt-6" [heading]="'dashboard.start' | t">
        <div class="flex flex-wrap gap-3">
          <a routerLink="/aufgaben" mmpButton>{{ 'title.pool' | t }}</a>
          @if (auth.can('content:review')) {
            <a routerLink="/redaktion" mmpButton variant="secondary">{{ 'title.editor' | t }}</a>
          }
        </div>
      </mmp-card>
    } @else {
      @if (editing()) {
        <mmp-card class="mt-6" [heading]="'dashboard.customizeHeading' | t">
          <p class="-mt-1 mb-3 text-sm text-fg-muted">{{ 'dashboard.customizeHint' | t }}</p>
          <ul class="divide-y divide-border rounded-lg border border-border">
            @for (w of layout.layout().order; track w; let first = $first, last = $last) {
              <li class="flex items-center gap-3 px-3 py-2">
                <input
                  type="checkbox"
                  class="size-4 accent-[var(--color-primary)]"
                  [id]="'w-' + w"
                  [checked]="layout.isVisible(w)"
                  (change)="layout.toggle(w)"
                />
                <label [for]="'w-' + w" class="flex-1 text-sm">{{ 'dashboard.w.' + w | t }}</label>
                <button
                  type="button"
                  class="rounded p-1 text-fg-muted hover:text-fg disabled:opacity-30"
                  [disabled]="first"
                  [attr.aria-label]="'dashboard.moveUp' | t: { name: ('dashboard.w.' + w | t) }"
                  (click)="layout.move(w, -1)"
                >
                  ↑
                </button>
                <button
                  type="button"
                  class="rounded p-1 text-fg-muted hover:text-fg disabled:opacity-30"
                  [disabled]="last"
                  [attr.aria-label]="'dashboard.moveDown' | t: { name: ('dashboard.w.' + w | t) }"
                  (click)="layout.move(w, 1)"
                >
                  ↓
                </button>
              </li>
            }
          </ul>
          <button mmpButton size="sm" variant="ghost" class="mt-3" (click)="layout.reset()">
            {{ 'dashboard.customizeReset' | t }}
          </button>
        </mmp-card>
      }

      @if (dashboard.value(); as d) {
        <div class="mt-6 grid gap-6">
          @for (w of visible(); track w) {
            @switch (w) {
              @case ('next') {
                <section
                  class="rounded-lg border border-border bg-surface p-5 shadow-[var(--shadow-card)]"
                  aria-labelledby="next-h"
                >
                  <h2 id="next-h" class="text-sm font-medium text-fg-muted">
                    {{ 'path.heading' | t }}
                  </h2>
                  @if (topics.value(); as tp) {
                    @if (nextTopic(); as n) {
                      <div class="mt-2 flex flex-col gap-3 sm:flex-row sm:items-center sm:gap-4">
                        <div class="min-w-0 flex-1">
                          <p class="font-semibold">{{ n.topic }}</p>
                          <p class="mt-0.5 text-sm text-fg-muted">
                            {{ 'path.topicReason.' + n.status | t }}
                          </p>
                        </div>
                        <div class="flex flex-wrap gap-2 self-start sm:self-center">
                          <button mmpButton [loading]="busy()" (click)="practice([n.topic])">
                            {{ 'path.go' | t }}
                          </button>
                          <button
                            mmpButton
                            variant="secondary"
                            [loading]="busy()"
                            (click)="practice([])"
                          >
                            {{ 'practice.randomGo' | t }}
                          </button>
                        </div>
                      </div>
                    } @else {
                      <p class="mt-2 text-sm">{{ 'path.done' | t }}</p>
                    }
                    <mmp-progress-bar
                      class="mt-4 block"
                      [value]="safeShare()"
                      color="var(--color-success)"
                      [label]="'path.topicsSafe' | t: { n: safeCount(), total: tp.topics.length }"
                    />
                  } @else {
                    <mmp-skeleton class="mt-2" height="4rem" />
                  }
                </section>
              }
              @case ('stats') {
                <dl class="grid grid-cols-2 gap-3 lg:grid-cols-4">
                  <div class="rounded-lg border border-border bg-surface p-4">
                    <dt class="text-sm text-fg-muted">{{ 'dashboard.readiness' | t }}</dt>
                    <dd class="mt-1 text-2xl font-semibold tabular-nums">
                      {{ pct(d.readiness.overall) }}
                    </dd>
                  </div>
                  <div class="rounded-lg border border-border bg-surface p-4">
                    <dt class="text-sm text-fg-muted">{{ 'dashboard.stat.practiced' | t }}</dt>
                    <dd class="mt-1 text-2xl font-semibold tabular-nums">
                      {{ d.readiness.practiced
                      }}<span class="text-base font-normal text-fg-muted">
                        / {{ d.readiness.total }}</span
                      >
                    </dd>
                  </div>
                  <div class="rounded-lg border border-border bg-surface p-4">
                    <dt class="text-sm text-fg-muted">{{ 'dashboard.stat.today' | t }}</dt>
                    <dd class="mt-1 text-2xl font-semibold tabular-nums">
                      @if (engagement.value(); as e) {
                        {{ e.today.answers
                        }}<span class="text-base font-normal text-fg-muted">
                          / {{ e.dailyGoal }}</span
                        >
                      } @else {
                        –
                      }
                    </dd>
                  </div>
                  <div class="rounded-lg border border-border bg-surface p-4">
                    <dt class="text-sm text-fg-muted">{{ 'dashboard.stat.streak' | t }}</dt>
                    <dd class="mt-1 text-2xl font-semibold tabular-nums">
                      {{ engagement.value()?.streak?.current ?? '–' }}
                      <span class="text-base font-normal text-fg-muted">{{
                        'dashboard.stat.days' | t
                      }}</span>
                    </dd>
                  </div>
                </dl>
              }
              @case ('recommendations') {
                <mmp-card [heading]="'dashboard.nextSteps' | t">
                  <a
                    cardActions
                    routerLink="/lernplan"
                    class="text-sm text-primary hover:underline"
                    >{{ 'dashboard.myPlan' | t }}</a
                  >
                  @if (recommendations.value(); as recs) {
                    <mmp-recommendation-list [items]="recs.slice(0, 4)" />
                  } @else {
                    <mmp-skeleton height="8rem" />
                  }
                </mmp-card>
              }
              @case ('areas') {
                <mmp-card [heading]="'dashboard.w.areas' | t">
                  <a
                    cardActions
                    routerLink="/fortschritt"
                    class="text-sm text-primary hover:underline"
                    >{{ 'dashboard.allCompetences' | t }}</a
                  >
                  <div class="grid gap-3 sm:grid-cols-2">
                    @for (a of d.readiness.byArea; track a.area) {
                      <div class="flex items-center gap-3">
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
                  <details class="mt-4 text-sm text-fg-muted">
                    <summary class="cursor-pointer select-none">
                      {{ 'dashboard.readinessHow' | t }}
                    </summary>
                    <ul class="mt-2 list-disc space-y-1 pl-5">
                      @for (e of d.readiness.explanation; track $index) {
                        <li>{{ e }}</li>
                      }
                    </ul>
                  </details>
                </mmp-card>
              }
              @case ('activity') {
                <mmp-card [heading]="'dashboard.activity' | t">
                  <p class="-mt-1 mb-3 text-sm text-fg-muted">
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
              }
              @case ('badges') {
                <mmp-card [heading]="'dashboard.w.badges' | t">
                  @if (engagement.value(); as e) {
                    <p class="-mt-1 mb-3 text-sm text-fg-muted">
                      {{
                        'engagement.badges' | t: { earned: earned().length, total: e.badges.length }
                      }}
                    </p>
                    <ul class="flex flex-wrap gap-2">
                      @for (b of e.badges; track b.id) {
                        <li
                          class="rounded-full border px-3 py-1 text-sm"
                          [class]="
                            b.earnedAt
                              ? 'border-primary/40 bg-primary-soft text-primary'
                              : 'border-border text-fg-muted'
                          "
                          [attr.title]="'badge.' + b.id + '.description' | t"
                        >
                          {{ 'badge.' + b.id + '.title' | t }}
                        </li>
                      }
                    </ul>
                  } @else {
                    <mmp-skeleton height="3rem" />
                  }
                </mmp-card>
              }
            }
          }
          @if (visible().length === 0) {
            <p class="text-sm text-fg-muted">{{ 'dashboard.allHidden' | t }}</p>
          }
        </div>
      } @else if (dashboard.error()) {
        <mmp-card class="mt-6" [heading]="'dashboard.start' | t">
          <p class="text-fg-muted">{{ 'dashboard.empty' | t }}</p>
          <a routerLink="/ueben" mmpButton class="mt-3">{{ 'dashboard.firstPractice' | t }}</a>
        </mmp-card>
      } @else {
        <div class="mt-6 grid gap-6" aria-busy="true">
          <mmp-skeleton height="9rem" />
          <mmp-skeleton height="6rem" />
          <mmp-skeleton height="14rem" />
        </div>
      }
    }
  `,
})
export class DashboardPage {
  protected readonly i18n = inject(I18n);
  protected readonly auth = inject(AuthService);
  protected readonly layout = inject(DashboardLayout);
  private readonly api = inject(AnalyticsApi);
  private readonly engagementApi = inject(EngagementApi);
  private readonly practiceApi = inject(PracticeApi);
  private readonly router = inject(Router);

  protected readonly editing = signal(false);
  protected readonly isLearner = computed(() => this.auth.me()?.role === 'student');
  protected readonly firstName = computed(
    () => (this.auth.me()?.name ?? '').replace(/\s*\(.*\)\s*$/, '').split(/\s+/)[0] ?? '',
  );

  private readonly learner = () => this.isLearner() || undefined;
  protected readonly dashboard = resource({
    params: this.learner,
    loader: () => this.api.dashboard(),
  });
  protected readonly topics = resource({ params: this.learner, loader: () => this.api.topics() });
  protected readonly busy = signal(false);
  /** Nächstes Thema: zuerst „üben“ (schwächstes), dann „fast sicher“, dann ein neues mit vielen Aufgaben */
  protected readonly nextTopic = computed(() => {
    const list = this.topics.value()?.topics ?? [];
    const by = (s: string) => list.filter((t) => t.status === s);
    return (
      by('ueben').sort((a, b) => (a.recent ?? 0) - (b.recent ?? 0))[0] ??
      by('fast').sort((a, b) => (a.recent ?? 0) - (b.recent ?? 0))[0] ??
      by('neu').sort((a, b) => b.tasks - a.tasks)[0] ??
      null
    );
  });
  protected readonly safeCount = computed(
    () => (this.topics.value()?.topics ?? []).filter((t) => t.status === 'sicher').length,
  );
  protected readonly safeShare = computed(() => {
    const n = this.topics.value()?.topics.length ?? 0;
    return n ? this.safeCount() / n : 0;
  });
  protected readonly recommendations = resource({
    params: this.learner,
    loader: () => this.api.recommendations(),
  });
  protected readonly engagement = resource({
    params: this.learner,
    loader: () => this.engagementApi.overview(),
  });

  protected readonly visible = computed<WidgetId[]>(() =>
    this.layout.layout().order.filter((w) => !this.layout.layout().hidden.includes(w)),
  );
  protected readonly earned = computed(
    () => this.engagement.value()?.badges.filter((b) => b.earnedAt) ?? [],
  );
  protected readonly activity = computed(() =>
    (this.dashboard.value()?.activity ?? []).slice(-14).map((a) => ({
      label: this.i18n.date(a.day, { day: 'numeric', month: 'numeric' }),
      value: a.answers,
    })),
  );
  protected readonly areaOf = areaOf;

  protected async practice(topics: string[]): Promise<void> {
    this.busy.set(true);
    try {
      const s = await this.practiceApi.start({
        mode: 'mixed',
        count: 5,
        ...(topics.length ? { topics } : {}),
      });
      await this.router.navigate(['/ueben/sitzung', s.id]);
    } catch {
      await this.router.navigate(['/ueben']);
    } finally {
      this.busy.set(false);
    }
  }

  protected areaCode(a: string): AreaCode {
    return areaOf(`${a} `);
  }

  protected pct(v: number): string {
    return `${Math.round(v * 100)} %`;
  }
}
