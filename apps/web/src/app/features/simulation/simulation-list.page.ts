import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import type { BlueprintDto } from '@mmp/contracts';
import { Badge, Button, Card, Dialog, EmptyState, Skeleton, I18n, TranslatePipe } from '@mmp/ui';
import { AssessmentApi } from '../../core/api/assessment-api';
import { problemMessage } from '../../core/api/problem';
import { CustomExam, type CustomExamRequest } from './custom-exam';

/** Übersicht: verfügbare Simulationen und eigener Verlauf. */
@Component({
  selector: 'mmp-simulation-list-page',
  imports: [
    TranslatePipe,
    Badge,
    Button,
    Card,
    CustomExam,
    Dialog,
    EmptyState,
    Skeleton,
    RouterLink,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'simList.heading' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      {{ 'simList.lead' | t }}
    </p>

    @if (error()) {
      <p class="mt-4 text-danger" role="alert">{{ error()! | t }}</p>
    }

    <div class="mt-6 grid gap-4 md:grid-cols-3">
      @for (b of fixed(); track b.id) {
        <!-- Spalte als Flexbox: Starten-Buttons stehen in allen Karten auf derselben Höhe -->
        <mmp-card class="flex! flex-col" [heading]="b.title" [level]="2">
          <p class="text-sm text-fg-muted">{{ b.description }}</p>
          <ul class="mt-2 mb-4 text-sm">
            @for (p of b.parts; track p.id) {
              <li>{{ p.label }}: {{ 'simList.tasks' | t: { count: p.count } }}</li>
            }
          </ul>
          <button
            mmpButton
            class="mt-auto self-start"
            (click)="confirm.set({ blueprint: b, minutes: b.durationMinutes })"
          >
            {{ 'simList.start' | t }}
          </button>
        </mmp-card>
      } @empty {
        @if (blueprints.isLoading()) {
          <mmp-skeleton height="10rem" /><mmp-skeleton height="10rem" /><mmp-skeleton
            height="10rem"
          />
        }
      }
    </div>

    @for (b of custom(); track b.id) {
      <div class="mt-6">
        <mmp-custom-exam
          [blueprint]="b"
          (start)="confirm.set($event)"
          (print)="openPrint($event)"
        />
      </div>
    }

    <h2 class="mt-10 text-xl font-semibold">{{ 'simList.history' | t }}</h2>
    @if (history.value(); as list) {
      @if (list.length) {
        <ul class="mt-3 divide-y divide-border rounded-lg border border-border bg-surface">
          @for (s of list.slice(0, historyShown()); track s.id) {
            <li>
              <a
                class="flex flex-wrap items-center gap-x-3 gap-y-1 px-4 py-3 text-sm hover:bg-surface-muted"
                [routerLink]="['/simulation', s.id]"
              >
                <span class="min-w-0 basis-full sm:basis-auto sm:flex-1">
                  <span class="block font-medium text-fg">{{ s.title }}</span>
                  <span class="block text-xs text-fg-muted">{{ date(s.startedAt) }}</span>
                </span>
                @if (s.grade) {
                  <span class="flex items-center gap-2 whitespace-nowrap">
                    <mmp-badge [tone]="s.grade === 5 ? 'danger' : 'success'"
                      >{{ s.grade }} – {{ 'grade.' + s.grade | t }}</mmp-badge
                    >
                    <span class="w-10 text-right text-fg-muted tabular-nums">{{
                      pct(s.share)
                    }}</span>
                  </span>
                } @else {
                  <mmp-badge tone="warning">{{ 'simList.running' | t }}</mmp-badge>
                }
                <span class="ml-auto font-medium text-primary whitespace-nowrap">
                  {{ (s.status === 'in_progress' ? 'simList.resume' : 'simList.view') | t }} →
                </span>
              </a>
            </li>
          }
        </ul>
        @if (list.length > historyShown()) {
          <div class="mt-3 flex justify-center">
            <button mmpButton variant="secondary" (click)="historyShown.update((n) => n + 10)">
              {{ 'pool.more' | t: { n: list.length - historyShown() } }}
            </button>
          </div>
        }
      } @else {
        <mmp-empty-state class="mt-3" [heading]="'simList.empty' | t">{{
          'simList.emptyText' | t
        }}</mmp-empty-state>
      }
    }

    <mmp-dialog
      [heading]="'simList.confirm' | t: { title: confirm()?.blueprint?.title ?? '' }"
      [open]="!!confirm()"
      (closed)="confirm.set(null)"
    >
      <p>
        {{ 'simList.confirmText' | t: { minutes: confirm()?.minutes } }}
      </p>
      <div class="mt-4 flex justify-end gap-2">
        <button mmpButton variant="ghost" (click)="confirm.set(null)">
          {{ 'common.cancel' | t }}
        </button>
        <button mmpButton [loading]="busy()" (click)="start()">{{ 'simList.startNow' | t }}</button>
      </div>
    </mmp-dialog>
  `,
})
export class SimulationListPage {
  protected readonly i18n = inject(I18n);
  private readonly api = inject(AssessmentApi);
  private readonly router = inject(Router);
  protected readonly blueprints = resource({ loader: () => this.api.blueprints() });
  protected readonly history = resource({ loader: () => this.api.list() });
  protected readonly historyShown = signal(10);
  protected readonly fixed = computed(() =>
    (this.blueprints.value() ?? []).filter((b) => !b.custom),
  );
  protected readonly custom = computed(() =>
    (this.blueprints.value() ?? []).filter((b) => b.custom),
  );
  protected readonly confirm = signal<
    { blueprint: BlueprintDto; minutes: number } | CustomExamRequest | null
  >(null);
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);

  protected async start(): Promise<void> {
    const c = this.confirm();
    if (!c) return;
    this.busy.set(true);
    try {
      const sim = await this.api.start(
        c.blueprint.id,
        'topics' in c ? { topics: c.topics, counts: c.counts } : undefined,
      );
      this.confirm.set(null);
      await this.router.navigate(['/simulation', sim.id]);
    } catch (e) {
      this.confirm.set(null);
      this.error.set(problemMessage(e, 'simList.startError'));
    } finally {
      this.busy.set(false);
    }
  }

  /** Druckansicht; die Auswahl steht in der URL (Neuladen zieht dieselbe Auswahl neu). */
  protected openPrint(c: CustomExamRequest): void {
    void this.router.navigate(['/simulation/druck'], {
      queryParams: {
        bp: c.blueprint.id,
        topics: c.topics.join(','),
        counts: Object.entries(c.counts)
          .filter(([, n]) => n > 0)
          .map(([k, n]) => `${k}:${n}`)
          .join(','),
      },
    });
  }

  protected pct(x: number | null): string {
    return x === null ? '' : `${Math.round(x * 100)} %`;
  }
  protected date(iso: string): string {
    return this.i18n.date(iso, { dateStyle: 'medium', timeStyle: 'short' });
  }
}
