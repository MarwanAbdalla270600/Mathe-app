import { HttpErrorResponse } from '@angular/common/http';
import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import { Router } from '@angular/router';
import type { TopicProgress } from '@mmp/contracts';
import {
  type AreaCode,
  Badge,
  type BadgeTone,
  Button,
  Card,
  CompetenceHeatmap,
  type HeatmapCell,
  I18n,
  ProgressBar,
  Skeleton,
  TranslatePipe,
} from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';
import { PracticeApi } from '../../core/api/practice-api';
import { urlState } from '../../shared/url/url-state';

type Status = TopicProgress['status'];
const SORT_KEYS = ['status', 'name', 'recent'] as const;
type SortKey = (typeof SORT_KEYS)[number];

const ORDER: Record<Status, number> = { ueben: 0, fast: 1, neu: 2, sicher: 3 };
const TONE: Record<Status, BadgeTone> = {
  neu: 'neutral',
  ueben: 'danger',
  fast: 'warning',
  sicher: 'success',
};
const COLOR: Record<Status, string> = {
  neu: 'var(--color-border-strong)',
  ueben: 'var(--color-danger)',
  fast: 'var(--color-warning)',
  sicher: 'var(--color-success)',
};

/**
 * Fortschritt in verständlicher Form: oben drei Kennzahlen, darunter jedes Themengebiet mit
 * Ampel-Status, Trefferquote und einem „Üben“-Knopf. Die Grundkompetenzen gibt es aufklappbar.
 */
@Component({
  selector: 'mmp-progress-page',
  imports: [TranslatePipe, Badge, Button, Card, CompetenceHeatmap, ProgressBar, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'title.progress' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">{{ 'progress.lead' | t }}</p>

    @if (error()) {
      <p class="mt-4 text-danger" role="alert">{{ error()! | t }}</p>
    }

    @if (topics.value(); as tp) {
      <dl class="mt-6 grid gap-3 sm:grid-cols-3">
        <div class="rounded-lg border border-border bg-surface p-4">
          <dt class="text-sm text-fg-muted">{{ 'progress.readiness' | t }}</dt>
          <dd class="mt-1 text-3xl font-semibold tabular-nums">
            {{ dashboard.value() ? pct(dashboard.value()!.readiness.overall) : '–' }}
          </dd>
          <dd class="mt-1 text-xs text-fg-muted">{{ 'progress.readinessHint' | t }}</dd>
        </div>
        <div class="rounded-lg border border-border bg-surface p-4">
          <dt class="text-sm text-fg-muted">{{ 'progress.topicsSafe' | t }}</dt>
          <dd class="mt-1 text-3xl font-semibold tabular-nums">
            {{ counts().sicher
            }}<span class="text-base font-normal text-fg-muted"> / {{ tp.topics.length }}</span>
          </dd>
          <dd class="mt-1 text-xs text-fg-muted">
            {{
              'progress.topicsSplit'
                | t: { ueben: counts().ueben, fast: counts().fast, neu: counts().neu }
            }}
          </dd>
        </div>
        <div class="rounded-lg border border-border bg-surface p-4">
          <dt class="text-sm text-fg-muted">{{ 'progress.answered' | t }}</dt>
          <dd class="mt-1 text-3xl font-semibold tabular-nums">{{ totals().attempted }}</dd>
          <dd class="mt-1 text-xs text-fg-muted">
            {{
              totals().accuracy === null
                ? ('progress.noAnswers' | t)
                : ('progress.accuracyAll' | t: { pct: pct(totals().accuracy!) })
            }}
          </dd>
        </div>
      </dl>

      <section class="mt-8" aria-labelledby="topics-h">
        <div class="flex flex-wrap items-end justify-between gap-3">
          <div>
            <h2 id="topics-h" class="text-xl font-semibold">{{ 'progress.topics' | t }}</h2>
            <p class="mt-1 flex flex-wrap gap-x-4 gap-y-1 text-xs text-fg-muted">
              @for (s of legend; track s) {
                <span class="inline-flex items-center gap-1.5">
                  <span class="size-2.5 rounded-full" [style.background-color]="color(s)"></span>
                  {{ 'progress.status.' + s | t }} – {{ 'progress.statusHint.' + s | t }}
                </span>
              }
            </p>
          </div>
          <label class="text-sm">
            <span class="sr-only">{{ 'progress.sort' | t }}</span>
            <select
              class="rounded-md border border-border bg-surface px-2 py-1.5"
              [value]="sort()"
              (change)="sort.set($any($event.target).value)"
            >
              <option value="status" [selected]="sort() === 'status'">
                {{ 'progress.sorts.status' | t }}
              </option>
              <option value="recent" [selected]="sort() === 'recent'">
                {{ 'progress.sorts.recent' | t }}
              </option>
              <option value="name" [selected]="sort() === 'name'">
                {{ 'progress.sorts.name' | t }}
              </option>
            </select>
          </label>
        </div>

        <ul class="mt-4 grid gap-3 md:grid-cols-2">
          @for (t of sorted(); track t.topic) {
            <li class="flex flex-col gap-3 rounded-lg border border-border bg-surface p-4">
              <div class="flex items-start justify-between gap-2">
                <span class="font-medium">{{ t.topic }}</span>
                <mmp-badge [tone]="tone(t.status)">{{
                  'progress.status.' + t.status | t
                }}</mmp-badge>
              </div>
              <mmp-progress-bar
                [value]="t.recent ?? 0"
                [color]="color(t.status)"
                [label]="'progress.recentLabel' | t"
                [showValue]="t.recent !== null"
              />
              <div class="flex items-center justify-between gap-3">
                <p class="min-w-0 text-xs text-fg-muted">
                  {{ 'progress.topicLine' | t: { attempted: t.attempted, tasks: t.tasks } }}
                  @if (t.lastAnsweredAt) {
                    · {{ 'progress.last' | t: { date: date(t.lastAnsweredAt) } }}
                  }
                </p>
                <button
                  mmpButton
                  size="sm"
                  class="shrink-0"
                  [variant]="t.status === 'sicher' ? 'ghost' : 'secondary'"
                  [disabled]="busy()"
                  (click)="practice(t.topic)"
                >
                  {{ 'progress.practice' | t }}
                </button>
              </div>
            </li>
          }
        </ul>
      </section>

      @if (dashboard.value(); as d) {
        <details class="mt-8 rounded-lg border border-border bg-surface p-4">
          <summary class="cursor-pointer select-none font-medium">
            {{ 'progress.competences' | t }}
          </summary>
          <p class="mt-2 text-sm text-fg-muted">{{ 'progress.competencesHint' | t }}</p>
          <mmp-card class="mt-4" [heading]="'progress.overview' | t">
            <mmp-competence-heatmap [cells]="cells()" (selectCompetence)="competence($event)" />
          </mmp-card>
          <div class="mt-4 overflow-x-auto">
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
                      <span class="text-fg-muted"> {{ c.description }}</span>
                    </td>
                    <td>
                      {{ pct(c.mastery!) }}
                      @if (c.uncertain) {
                        <span class="text-fg-muted"> ({{ 'progress.fewData' | t }})</span>
                      }
                    </td>
                    <td>{{ c.correct }} / {{ c.attempts }}</td>
                    <td>{{ c.due ? dueDate(c.due) : '–' }}</td>
                  </tr>
                } @empty {
                  <tr>
                    <td colspan="4" class="py-3 text-fg-muted">{{ 'progress.none' | t }}</td>
                  </tr>
                }
              </tbody>
            </table>
          </div>
        </details>
      }
    } @else if (topics.error()) {
      <p class="mt-6 text-danger" role="alert">{{ 'progress.loadError' | t }}</p>
    } @else {
      <mmp-skeleton class="mt-6" height="20rem" />
    }
  `,
})
export class ProgressPage {
  protected readonly i18n = inject(I18n);
  private readonly api = inject(AnalyticsApi);
  private readonly practiceApi = inject(PracticeApi);
  private readonly router = inject(Router);

  protected readonly topics = resource({ loader: () => this.api.topics() });
  protected readonly dashboard = resource({ loader: () => this.api.dashboard() });
  protected readonly sort = urlState<SortKey>('sortierung', 'status', SORT_KEYS);
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly legend: readonly Status[] = ['ueben', 'fast', 'sicher', 'neu'];

  protected readonly counts = computed(() => {
    const c: Record<Status, number> = { neu: 0, ueben: 0, fast: 0, sicher: 0 };
    for (const t of this.topics.value()?.topics ?? []) c[t.status]++;
    return c;
  });
  protected readonly totals = computed(() => {
    let attempted = 0;
    let answers = 0;
    let weighted = 0;
    for (const t of this.topics.value()?.topics ?? []) {
      attempted += t.attempted;
      if (t.accuracy !== null) {
        answers += t.answers;
        weighted += t.accuracy * t.answers;
      }
    }
    return { attempted, accuracy: answers ? weighted / answers : null };
  });
  protected readonly sorted = computed(() => {
    const list = [...(this.topics.value()?.topics ?? [])];
    const byName = (a: TopicProgress, b: TopicProgress) => a.topic.localeCompare(b.topic, 'de');
    switch (this.sort()) {
      case 'name':
        return list.sort(byName);
      case 'recent':
        return list.sort(
          (a, b) => (b.lastAnsweredAt ?? '').localeCompare(a.lastAnsweredAt ?? '') || byName(a, b),
        );
      default:
        return list.sort(
          (a, b) =>
            ORDER[a.status] - ORDER[b.status] || (a.recent ?? 1) - (b.recent ?? 1) || byName(a, b),
        );
    }
  });

  protected readonly cells = computed<HeatmapCell[]>(() =>
    (this.dashboard.value()?.competences ?? []).map((c) => ({
      code: c.code,
      area: (['AG', 'FA', 'AN', 'WS'].includes(c.area) ? c.area : 'BHS') as AreaCode,
      description: c.description,
      mastery: c.mastery,
    })),
  );
  protected readonly practiced = computed(() =>
    (this.dashboard.value()?.competences ?? []).filter((c) => c.mastery !== null),
  );

  protected tone(s: Status): BadgeTone {
    return TONE[s];
  }
  protected color(s: Status): string {
    return COLOR[s];
  }

  /** Startet direkt eine Übung zu diesem Thema. */
  protected async practice(topic: string): Promise<void> {
    this.busy.set(true);
    this.error.set(null);
    try {
      const s = await this.practiceApi.start({ mode: 'mixed', topics: [topic], count: 5 });
      await this.router.navigate(['/ueben/sitzung', s.id]);
    } catch (e) {
      this.error.set(
        e instanceof HttpErrorResponse && e.status === 404
          ? (e.error?.title ?? 'practice.noTasks')
          : 'practice.startError',
      );
    } finally {
      this.busy.set(false);
    }
  }
  protected competence(code: string): void {
    void this.router.navigate(['/ueben'], { queryParams: { kompetenz: code } });
  }
  protected pct(x: number): string {
    return `${Math.round(x * 100)} %`;
  }
  protected date(iso: string): string {
    return this.i18n.date(new Date(iso), { day: 'numeric', month: 'short' });
  }
  protected dueDate(iso: string): string {
    const d = new Date(iso);
    return d <= new Date()
      ? this.i18n.t('progress.due')
      : this.i18n.date(d, { day: 'numeric', month: 'short' });
  }
}
