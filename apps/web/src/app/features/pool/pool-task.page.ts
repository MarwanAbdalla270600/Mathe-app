import {
  ChangeDetectionStrategy,
  Component,
  computed,
  effect,
  inject,
  input,
  resource,
  signal,
} from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import { Button, MarkdownMath, Skeleton, TaskCard, TranslatePipe } from '@mmp/ui';
import { PoolApi } from '../../core/api/pool-api';
import { FigureView } from '../../shared/task/figure-view';
import { areaOf } from '../practice/area';
import { PoolStateService } from './pool-state.service';
import { PoolSubtask } from './pool-subtask';
import { FeedbackContextService } from '../../core/feedback/feedback-context.service';

/** Detailansicht im Aufgabenpool: neue Werte würfeln, Lösung ein-/ausblenden, Hinweise, Blättern. */
@Component({
  selector: 'mmp-pool-task-page',
  imports: [
    TranslatePipe,
    RouterLink,
    Button,
    MarkdownMath,
    Skeleton,
    TaskCard,
    FigureView,
    PoolSubtask,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <nav class="flex flex-wrap items-center gap-3 text-sm" [attr.aria-label]="'poolTask.nav' | t">
      <a routerLink="/aufgaben" [queryParams]="state.queryParams()" class="underline">
        ← {{ 'poolTask.back' | t }}
      </a>
      @if (position(); as p) {
        <span class="ml-auto text-fg-muted">{{ 'poolTask.position' | t: p }}</span>
        <a
          mmpButton
          size="sm"
          variant="ghost"
          [class.invisible]="!p.prev"
          [routerLink]="['/aufgaben', p.prev]"
          [attr.aria-label]="'poolTask.prev' | t"
          >‹ {{ 'poolTask.prevShort' | t }}</a
        >
        <a
          mmpButton
          size="sm"
          variant="ghost"
          [class.invisible]="!p.next"
          [routerLink]="['/aufgaben', p.next]"
          [attr.aria-label]="'poolTask.next' | t"
          >{{ 'poolTask.nextShort' | t }} ›</a
        >
      }
    </nav>

    @if (task.value(); as t) {
      <div class="mt-4 flex flex-wrap gap-2">
        <button mmpButton variant="secondary" (click)="reroll()">
          {{ 'poolTask.reroll' | t }}
        </button>
        <button
          mmpButton
          [variant]="showSolution() ? 'primary' : 'secondary'"
          [attr.aria-pressed]="showSolution()"
          (click)="showSolution.set(!showSolution())"
        >
          {{ (showSolution() ? 'poolTask.hideSolution' : 'poolTask.showSolution') | t }}
        </button>
      </div>

      <!-- Neuer Block je Variante: Antworten und Rückmeldungen beginnen von vorn -->
      @for (task of [t]; track task.id + '/' + task.variant) {
        <mmp-task-card
          class="mt-4 block"
          [heading]="task.title"
          [area]="areaOf(task.competenceCodes[0])"
          [competences]="task.competenceCodes"
          [difficulty]="task.difficulty"
          [minutes]="task.estimatedMinutes"
          [aids]="task.aids"
        >
          @if (task.context) {
            <mmp-markdown class="mb-4 block" [content]="task.context" />
          }
          @for (f of task.contextFigures; track $index) {
            <mmp-figure-view class="mb-4" [figure]="f" />
          }
          <div class="space-y-8">
            @for (st of task.subtasks; track st.id) {
              <div>
                @if (task.subtasks.length > 1) {
                  <p class="mb-2 font-semibold">{{ st.label }})</p>
                }
                <mmp-pool-subtask [task]="task" [subtask]="st" [solution]="solutionOf(st.id)" />
              </div>
            }
          </div>
          @if (showSolution() && solutions.isLoading()) {
            <p class="mt-4 text-sm text-fg-muted" role="status">
              {{ 'poolTask.loadingSolution' | t }}
            </p>
          }
          <p class="mt-6 text-xs text-fg-muted">
            {{
              'task.source'
                | t: { attribution: task.license.attribution, license: task.license.license }
            }}
            · {{ 'poolTask.variant' | t: { v: task.variant } }}
          </p>
        </mmp-task-card>
      }
    } @else if (task.error()) {
      <p class="mt-6 text-danger" role="alert">{{ 'poolTask.notFound' | t }}</p>
    } @else {
      <div class="mt-6 space-y-3" aria-busy="true">
        <mmp-skeleton height="2rem" /><mmp-skeleton height="20rem" />
      </div>
    }
  `,
})
export class PoolTaskPage {
  /** Routen-Parameter `:id` */
  readonly id = input.required<string>();
  /** Query-Parameter `v`: Seed der Variante (gleiche Zahlen nach dem Neuladen) */
  readonly v = input<string>();

  private readonly api = inject(PoolApi);
  private readonly router = inject(Router);
  protected readonly state = inject(PoolStateService);
  protected readonly areaOf = areaOf;

  protected readonly showSolution = signal(false);

  private readonly variant = computed(() => {
    const n = Number(this.v());
    return this.v() !== undefined && Number.isInteger(n) && n >= 0 ? n : undefined;
  });

  protected readonly task = resource({
    params: () => ({ id: this.id(), variant: this.variant() }),
    loader: ({ params }) => this.api.task(params.id, params.variant),
  });

  protected readonly solutions = resource({
    params: () => {
      const t = this.task.value();
      return this.showSolution() && t ? { id: t.id, variant: t.variant } : undefined;
    },
    loader: ({ params }) => this.api.solutions(params.id, params.variant),
  });

  protected readonly position = computed(() => {
    const ids = this.state.ids();
    const i = ids.indexOf(this.id());
    if (i < 0) return null;
    return { n: i + 1, total: ids.length, prev: ids[i - 1] ?? null, next: ids[i + 1] ?? null };
  });

  constructor() {
    // Rückmeldungen schicken Aufgabe und Variante automatisch mit
    inject(FeedbackContextService).track(() => {
      const t = this.task.value();
      return t ? { taskId: t.id, variant: t.variant, title: t.title } : null;
    });
    // Zufällige Variante in die URL schreiben, damit Neuladen und Teilen dieselben Zahlen zeigen
    effect(() => {
      const t = this.task.value();
      if (t && this.variant() === undefined)
        void this.router.navigate([], { queryParams: { v: t.variant }, replaceUrl: true });
    });
    // Neue Aufgabe beim Blättern: Lösung wieder verbergen
    effect(() => {
      this.id();
      this.showSolution.set(false);
    });
  }

  protected solutionOf(subtaskId: string) {
    const sol = this.showSolution() ? this.solutions.value() : undefined;
    const t = this.task.value();
    if (!sol || !t || sol.variant !== t.variant) return null;
    return sol.subtasks.find((s) => s.id === subtaskId) ?? null;
  }

  protected reroll(): void {
    let v: number;
    do v = Math.floor(Math.random() * 2 ** 31);
    while (v === this.task.value()?.variant);
    void this.router.navigate([], { queryParams: { v } });
  }
}
