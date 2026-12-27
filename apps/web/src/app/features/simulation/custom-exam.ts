import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  input,
  linkedSignal,
  output,
  resource,
  signal,
} from '@angular/core';
import type { BlueprintDto, CatalogDto } from '@mmp/contracts';
import { bhsClusterOf, maturaExamFor } from '@mmp/domain';
import { Button, Card, Choice, FormField, Input, TranslatePipe } from '@mmp/ui';
import { CurriculumApi } from '../../core/api/curriculum-api';
import { AuthService } from '../../core/auth/auth.service';

export interface CustomExamRequest {
  readonly blueprint: BlueprintDto;
  readonly topics: string[];
  readonly counts: Record<string, number>;
  readonly minutes: number;
}

interface TopicArea {
  readonly code: string;
  readonly name: string;
  readonly competences: readonly { code: string; description: string }[];
}

/** Eigene Klausur: Themen (ganze Bereiche oder einzelne Grundkompetenzen) und Anzahl ankreuzen. */
@Component({
  selector: 'mmp-custom-exam',
  imports: [TranslatePipe, Button, Card, Choice, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-card [heading]="blueprint().title" [level]="2">
      <p class="text-sm text-fg-muted">{{ blueprint().description }}</p>

      <fieldset class="mt-4">
        <legend class="font-medium">{{ 'custom.topics' | t }}</legend>
        <p class="text-sm text-fg-muted">
          {{ 'custom.topicsHint' | t }}
        </p>
        @if (catalog.isLoading()) {
          <p class="mt-2 text-sm text-fg-muted">{{ 'custom.loading' | t }}</p>
        }
        <ul class="mt-3 grid gap-2">
          @for (a of areas(); track a.code) {
            <li class="rounded-lg border border-border p-3">
              <label class="flex items-center gap-3 font-medium">
                <input
                  type="checkbox"
                  mmpCheckbox
                  [checked]="areaState(a) === 'all'"
                  [indeterminate]="areaState(a) === 'some'"
                  (change)="toggleArea(a, $any($event.target).checked)"
                />
                <span>{{ a.code }} – {{ a.name }}</span>
                <span
                  class="ml-auto shrink-0 text-sm font-normal whitespace-nowrap text-fg-muted tabular-nums"
                >
                  {{ countIn(a) }} / {{ a.competences.length }}
                </span>
              </label>
              <details class="mt-2">
                <summary class="cursor-pointer text-sm text-primary">
                  {{ 'custom.chooseSingle' | t }}
                </summary>
                <ul class="mt-2 grid gap-1 pl-7">
                  @for (c of a.competences; track c.code) {
                    <li>
                      <label class="flex items-start gap-2 text-sm">
                        <input
                          type="checkbox"
                          mmpCheckbox
                          class="mt-0.5"
                          [checked]="selected().has(c.code)"
                          (change)="toggle(c.code, $any($event.target).checked)"
                        />
                        <span
                          ><strong>{{ c.code }}</strong> {{ c.description }}</span
                        >
                      </label>
                    </li>
                  }
                </ul>
              </details>
            </li>
          }
        </ul>
      </fieldset>

      <div class="mt-4 grid gap-3 sm:grid-cols-2">
        @for (p of blueprint().parts; track p.id) {
          <mmp-form-field [label]="p.label" [hint]="'custom.max' | t: { n: p.maxCount ?? p.count }">
            <input
              mmpInput
              type="number"
              inputmode="numeric"
              min="0"
              [max]="p.maxCount ?? p.count"
              [value]="counts()[p.id] ?? 0"
              (input)="setCount(p.id, $any($event.target).valueAsNumber, p.maxCount ?? p.count)"
            />
          </mmp-form-field>
        }
      </div>

      <p class="mt-3 text-sm" aria-live="polite">
        @if (topics().length === 0) {
          {{ 'custom.needTopic' | t }}
        } @else if (total() === 0) {
          {{ 'custom.needTask' | t }}
        } @else {
          {{ 'simList.tasks' | t: { count: total() } }} ·
          {{ 'custom.minutes' | t: { n: minutes() } }}
        }
      </p>
      <div class="mt-3 flex flex-wrap gap-2">
        <button mmpButton [disabled]="topics().length === 0 || total() === 0" (click)="submit()">
          {{ 'custom.start' | t }}
        </button>
        <button
          mmpButton
          variant="secondary"
          [disabled]="topics().length === 0 || total() === 0"
          (click)="submitPrint()"
        >
          {{ 'custom.print' | t }}
        </button>
      </div>
      <p class="mt-2 text-xs text-fg-muted">{{ 'custom.printHint' | t }}</p>
    </mmp-card>
  `,
})
export class CustomExam {
  readonly blueprint = input.required<BlueprintDto>();
  readonly start = output<CustomExamRequest>();
  /** Als Papierklausur (PDF) mit freien Antworten und Lösungsteil */
  readonly print = output<CustomExamRequest>();

  private readonly auth = inject(AuthService);
  private readonly curriculum = inject(CurriculumApi);

  private readonly schoolType = computed(() => this.auth.me()?.profile.schoolType ?? null);
  protected readonly catalog = resource({
    params: () => (this.schoolType() ? maturaExamFor(this.schoolType()!) : 'AHS_MATHEMATIK'),
    loader: ({ params }) => this.curriculum.catalog(params),
  });

  /** Bereiche mit ihren Kompetenzen; bei BHS nur Teil A und der eigene Cluster. */
  protected readonly areas = computed<TopicArea[]>(() => {
    const cat: CatalogDto | undefined = this.catalog.value();
    if (!cat) return [];
    const cluster = bhsClusterOf(this.schoolType());
    return cat.areas
      .filter((a) => !a.code.startsWith('B-') || a.code === `B-${cluster}`)
      .map((a) => ({
        code: a.code,
        name: a.name,
        competences: a.chapters.flatMap((ch) =>
          ch.competences.map((c) => ({ code: c.code, description: c.description })),
        ),
      }));
  });

  protected readonly selected = signal<ReadonlySet<string>>(new Set());
  protected readonly counts = linkedSignal<Record<string, number>>(() =>
    Object.fromEntries(this.blueprint().parts.map((p) => [p.id, p.count])),
  );

  /** Ganze Bereiche als Präfix senden (kürzer), sonst die einzelnen Kompetenzen. */
  protected readonly topics = computed(() =>
    this.areas().flatMap((a) =>
      this.areaState(a) === 'all'
        ? [a.code]
        : a.competences.filter((c) => this.selected().has(c.code)).map((c) => c.code),
    ),
  );
  protected readonly total = computed(() =>
    Object.values(this.counts()).reduce((s, n) => s + n, 0),
  );
  protected readonly minutes = computed(() => {
    const raw = this.blueprint().parts.reduce(
      (s, p) => s + (this.counts()[p.id] ?? 0) * (p.minutesPerTask ?? 5),
      0,
    );
    return Math.max(5, Math.ceil(raw / 5) * 5);
  });

  protected countIn(a: TopicArea): number {
    return a.competences.filter((c) => this.selected().has(c.code)).length;
  }
  protected areaState(a: TopicArea): 'none' | 'some' | 'all' {
    const n = this.countIn(a);
    return n === 0 ? 'none' : n === a.competences.length ? 'all' : 'some';
  }
  protected toggleArea(a: TopicArea, on: boolean): void {
    const next = new Set(this.selected());
    for (const c of a.competences) {
      if (on) next.add(c.code);
      else next.delete(c.code);
    }
    this.selected.set(next);
  }
  protected toggle(code: string, on: boolean): void {
    const next = new Set(this.selected());
    if (on) next.add(code);
    else next.delete(code);
    this.selected.set(next);
  }
  protected setCount(part: string, value: number, max: number): void {
    const n = Number.isFinite(value) ? Math.min(max, Math.max(0, Math.round(value))) : 0;
    this.counts.update((c) => ({ ...c, [part]: n }));
  }
  protected submitPrint(): void {
    this.print.emit(this.request());
  }
  private request(): CustomExamRequest {
    return {
      blueprint: this.blueprint(),
      topics: this.topics(),
      counts: this.counts(),
      minutes: this.minutes(),
    };
  }
  protected submit(): void {
    this.start.emit({
      blueprint: this.blueprint(),
      topics: this.topics(),
      counts: this.counts(),
      minutes: this.minutes(),
    });
  }
}
