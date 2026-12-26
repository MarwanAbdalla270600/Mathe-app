import { HttpErrorResponse } from '@angular/common/http';
import {
  ChangeDetectionStrategy,
  Component,
  DestroyRef,
  computed,
  effect,
  inject,
  input,
  signal,
} from '@angular/core';
import type { AnswerInputDto, SimulationDto } from '@mmp/contracts';
import {
  Button,
  Dialog,
  MarkdownMath,
  Skeleton,
  TaskCard,
  Timer,
  ToastService,
  TranslatePipe,
} from '@mmp/ui';
import { AssessmentApi, type SelfAssessment } from '../../core/api/assessment-api';
import { FigureView, figureLayout, isChoiceGraph } from '../../shared/task/figure-view';
import { ResponseInput } from '../../shared/task/response-input';
import { areaOf } from '../practice/area';
import { SimulationResult } from './simulation-result';

const AUTOSAVE_MS = 3000;

/** Prüfungsansicht: Timer (Serverzeit), Aufgabennavigation, Autosave, Abgabe – danach Ergebnis. */
@Component({
  selector: 'mmp-simulation-page',
  imports: [
    TranslatePipe,
    Button,
    Dialog,
    MarkdownMath,
    Skeleton,
    TaskCard,
    Timer,
    FigureView,
    ResponseInput,
    SimulationResult,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (sim(); as s) {
      @if (s.result) {
        <mmp-simulation-result
          [simulation]="s"
          (selfAssess)="onSelfAssess($event.key, $event.value)"
        />
      } @else {
        <div
          class="sticky top-0 z-10 -mx-4 mb-4 flex items-center gap-4 border-b border-border bg-bg/95 px-4 py-2 backdrop-blur"
        >
          <p class="font-semibold">{{ s.blueprint.title }}</p>
          <span class="text-sm text-fg-muted" aria-live="polite">{{ saveState() | t }}</span>
          <mmp-timer class="ml-auto" [deadline]="localDeadline()" (expired)="submit(true)" />
          <button mmpButton (click)="confirmOpen.set(true)">{{ 'sim.submit' | t }}</button>
        </div>

        <div class="grid gap-6 lg:grid-cols-[14rem_1fr]">
          <nav [attr.aria-label]="'sim.tasks' | t" class="lg:sticky lg:top-20 lg:self-start">
            <ol class="grid grid-cols-6 gap-2 lg:grid-cols-4">
              @for (item of s.items; track item.task.id; let i = $index) {
                <li>
                  <button
                    type="button"
                    class="h-10 w-full rounded-md border text-sm font-medium"
                    [class]="
                      i === index()
                        ? 'border-primary bg-primary text-primary-fg'
                        : isAnswered(item.task.id)
                          ? 'border-primary bg-primary-soft text-primary'
                          : 'border-border'
                    "
                    [attr.aria-current]="i === index() ? 'step' : null"
                    [attr.aria-label]="
                      (isAnswered(item.task.id) ? 'sim.navAnswered' : 'sim.navOpen')
                        | t: { n: i + 1 }
                    "
                    (click)="index.set(i)"
                  >
                    {{ i + 1 }}
                  </button>
                </li>
              }
            </ol>
            <p class="mt-3 text-sm text-fg-muted">
              {{ 'sim.answered' | t: { answered: answeredCount(), total: subtaskCount() } }}
            </p>
          </nav>

          <!-- Eigener Block je Aufgabe, damit keine Eingabe-Zustände in die nächste Aufgabe wandern -->
          @for (item of currentItems(); track item.task.id) {
            <mmp-task-card
              [heading]="'sim.taskHeading' | t: { n: index() + 1, title: item.task.title }"
              [area]="areaOf(item.task.competenceCodes[0])"
              [competences]="item.task.competenceCodes"
              [difficulty]="item.task.difficulty"
              [minutes]="item.task.estimatedMinutes"
              [aids]="item.task.aids"
            >
              @if (item.task.context) {
                <mmp-markdown class="mb-4 block" [content]="item.task.context" />
              }
              @for (f of item.task.contextFigures; track $index) {
                <mmp-figure-view class="mb-4" [figure]="f" />
              }
              <div class="space-y-8">
                @for (st of item.task.subtasks; track st.id) {
                  <section>
                    @if (item.task.subtasks.length > 1) {
                      <p class="mb-2 font-semibold">{{ st.label }})</p>
                    }
                    <mmp-markdown [content]="st.prompt" />
                    <div class="mt-3" [class]="figureLayout(st.figures)">
                      @for (f of st.figures; track $index) {
                        @if (st.response.kind !== 'construction' || f.kind !== 'function') {
                          <div [class]="isChoiceGraph(f) ? '' : 'sm:col-span-2'">
                            <mmp-figure-view [figure]="f" />
                          </div>
                        }
                      }
                    </div>
                    <mmp-response-input
                      class="mt-3"
                      [response]="st.response"
                      [figures]="st.figures"
                      [value]="answers()[item.task.id + '/' + st.id] ?? null"
                      (valueChange)="setAnswer(item.task.id + '/' + st.id, $event)"
                    />
                  </section>
                }
              </div>
              <div taskActions class="flex w-full justify-between gap-2">
                <button
                  mmpButton
                  variant="ghost"
                  [disabled]="index() === 0"
                  (click)="index.set(index() - 1)"
                >
                  {{ 'common.back' | t }}
                </button>
                @if (index() + 1 < s.items.length) {
                  <button mmpButton variant="secondary" (click)="index.set(index() + 1)">
                    {{ 'common.continue' | t }}
                  </button>
                } @else {
                  <button mmpButton (click)="confirmOpen.set(true)">{{ 'sim.submit' | t }}</button>
                }
              </div>
            </mmp-task-card>
          }
        </div>

        <mmp-dialog [heading]="'sim.confirm' | t" [(open)]="confirmOpen">
          <p>
            {{ 'sim.confirmText' | t: { answered: answeredCount(), total: subtaskCount() } }}
          </p>
          <div class="mt-4 flex justify-end gap-2">
            <button mmpButton variant="ghost" (click)="confirmOpen.set(false)">
              {{ 'sim.keepWorking' | t }}
            </button>
            <button mmpButton [loading]="submitting()" (click)="submit(false)">
              {{ 'sim.submit' | t }}
            </button>
          </div>
        </mmp-dialog>
      }
    } @else if (loadError()) {
      <p class="text-danger" role="alert">{{ 'sim.loadError' | t }}</p>
    } @else {
      <div aria-busy="true" class="space-y-3">
        <mmp-skeleton height="3rem" /><mmp-skeleton height="24rem" />
      </div>
    }
  `,
})
export class SimulationPage {
  protected readonly figureLayout = figureLayout;
  protected readonly isChoiceGraph = isChoiceGraph;
  readonly id = input.required<string>();

  private readonly api = inject(AssessmentApi);
  private readonly toast = inject(ToastService);
  protected readonly areaOf = areaOf;

  protected readonly sim = signal<SimulationDto | null>(null);
  protected readonly loadError = signal(false);
  protected readonly index = signal(0);
  protected readonly answers = signal<Record<string, AnswerInputDto>>({});
  protected readonly confirmOpen = signal(false);
  protected readonly submitting = signal(false);
  protected readonly saveState = signal('');
  /** Differenz Serveruhr − Browseruhr, damit der Timer der Serverzeit folgt */
  private clockOffset = 0;
  private revision = 0;
  private dirty = new Set<string>();
  private saveTimer: ReturnType<typeof setTimeout> | null = null;

  protected readonly current = computed(() => this.sim()?.items[this.index()] ?? null);
  protected readonly currentItems = computed(() => {
    const c = this.current();
    return c ? [c] : [];
  });

  protected readonly localDeadline = computed(
    () => new Date(new Date(this.sim()!.deadline).getTime() - this.clockOffset),
  );
  protected readonly subtaskCount = computed(
    () => this.sim()?.items.reduce((n, i) => n + i.task.subtasks.length, 0) ?? 0,
  );
  protected readonly answeredCount = computed(() => Object.keys(this.answers()).length);

  constructor() {
    effect(() => void this.load(this.id()));
    inject(DestroyRef).onDestroy(() => {
      if (this.saveTimer) clearTimeout(this.saveTimer);
      void this.flush();
    });
  }

  protected isAnswered(taskId: string): boolean {
    return Object.keys(this.answers()).some((k) => k.startsWith(`${taskId}/`));
  }

  protected setAnswer(key: string, value: AnswerInputDto | null): void {
    if (!value) return;
    this.answers.update((a) => ({ ...a, [key]: value }));
    this.dirty.add(key);
    this.saveState.set('sim.unsaved');
    if (this.saveTimer) clearTimeout(this.saveTimer);
    this.saveTimer = setTimeout(() => void this.flush(), AUTOSAVE_MS);
  }

  protected async submit(auto: boolean): Promise<void> {
    const s = this.sim();
    if (!s || this.submitting()) return;
    this.submitting.set(true);
    try {
      const result = await this.api.submit(s.id, this.answers());
      this.confirmOpen.set(false);
      this.sim.set(result);
      if (auto) this.toast.show('sim.timeUp', 'info');
      globalThis.scrollTo?.({ top: 0 });
    } catch {
      // Abgabe nach Ablauf o. Ä.: Server-Stand übernehmen
      await this.load(s.id);
    } finally {
      this.submitting.set(false);
    }
  }

  protected async onSelfAssess(key: string, value: SelfAssessment): Promise<void> {
    const s = this.sim();
    if (s) this.sim.set(await this.api.selfAssess(s.id, { [key]: value }));
  }

  private async load(id: string): Promise<void> {
    try {
      const s = await this.api.get(id);
      this.clockOffset = new Date(s.serverNow).getTime() - Date.now();
      this.revision = s.revision;
      this.answers.set({ ...s.answers });
      this.sim.set(s);
    } catch {
      this.loadError.set(true);
    }
  }

  private async flush(): Promise<void> {
    const s = this.sim();
    if (!s || s.result || this.dirty.size === 0) return;
    const keys = [...this.dirty];
    this.dirty.clear();
    const changed = Object.fromEntries(keys.map((k) => [k, this.answers()[k]!]));
    this.saveState.set('sim.saving');
    try {
      this.revision = (await this.api.save(s.id, this.revision, changed)).revision;
      this.saveState.set('sim.saved');
    } catch (e) {
      if (e instanceof HttpErrorResponse && e.status === 409) {
        this.toast.show('sim.conflict', 'info');
        await this.load(s.id);
      } else {
        keys.forEach((k) => this.dirty.add(k));
        this.saveState.set('sim.offline');
        this.saveTimer = setTimeout(() => void this.flush(), AUTOSAVE_MS * 5);
      }
    }
  }
}
