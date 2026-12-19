import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  input,
  resource,
  signal,
} from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import type { LearningPath } from '@mmp/contracts';
import { AreaBadge, Badge, Button, Card, MarkdownMath, Skeleton, TranslatePipe } from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';
import { CurriculumApi, examOfCompetence } from '../../core/api/curriculum-api';
import { PracticeApi } from '../../core/api/practice-api';
import { problemMessage } from '../../core/api/problem';
import { areaOf } from '../practice/area';

type Stage = LearningPath['areas'][number]['competences'][number]['stage'];
type Level = 'basis' | 'matura' | 'anwenden';

const STAGES: readonly Stage[] = ['verstehen', 'grundlagen', 'matura', 'anwenden', 'sicher'];

/** Die Schritte des Lernwegs; jeder Schritt übt auf einer Stufe (ADR-0022). */
const STEPS: readonly { stage: Stage; level: Level | null }[] = [
  { stage: 'verstehen', level: null },
  { stage: 'grundlagen', level: 'basis' },
  { stage: 'matura', level: 'matura' },
  { stage: 'anwenden', level: 'anwenden' },
];

/**
 * Lernseite einer Grundkompetenz: Lernweg (Verstehen → Grundlagen → Matura → Anwenden),
 * Theorie mit Musterbeispielen und typischen Fehlern, Einstieg ins Üben auf der passenden Stufe.
 */
@Component({
  selector: 'mmp-competence-page',
  imports: [TranslatePipe, RouterLink, AreaBadge, Badge, Button, Card, MarkdownMath, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <a routerLink="/lernen" class="text-sm underline">← {{ 'competence.back' | t }}</a>

    @if (competence(); as c) {
      <h1 class="mt-2 flex flex-wrap items-center gap-3 text-2xl font-bold tracking-tight">
        <mmp-area-badge [code]="areaOf(c.code)" [text]="c.code" />
        <span>{{ c.description }}</span>
      </h1>
      @if (progress(); as p) {
        <p class="mt-2 flex flex-wrap items-center gap-2 text-sm text-fg-muted">
          <mmp-badge [tone]="p.stage === 'sicher' ? 'success' : 'primary'">{{
            'stage.' + p.stage | t
          }}</mmp-badge>
          @if (p.mastery !== null) {
            {{ 'competence.mastery' | t: { pct: pct(p.mastery) } }}
          }
        </p>
        @if (p.locked) {
          <p class="mt-3 rounded-md border border-warning bg-warning-soft p-3 text-sm text-warning">
            {{ 'competence.locked' | t }}
          </p>
        }
      }

      <section class="mt-6" aria-labelledby="steps-heading">
        <h2 id="steps-heading" class="text-xl font-semibold">{{ 'competence.steps' | t }}</h2>
        <ol class="mt-3 grid gap-3 md:grid-cols-4">
          @for (s of steps; track s.stage; let i = $index) {
            <li
              class="flex flex-col rounded-xl border p-4"
              [class]="
                stageIndex() === i
                  ? 'border-primary bg-primary-soft'
                  : stageIndex() > i
                    ? 'border-success'
                    : 'border-border'
              "
              [attr.aria-current]="stageIndex() === i ? 'step' : null"
            >
              <p class="text-sm font-semibold">
                {{ i + 1 }}. {{ 'stage.' + s.stage | t }}
                @if (stageIndex() > i) {
                  <span class="text-success">✓</span>
                }
              </p>
              <p class="mt-1 flex-1 text-sm text-fg-muted">
                {{ 'competence.step.' + s.stage | t }}
              </p>
              @if (s.level) {
                <button
                  mmpButton
                  size="sm"
                  class="mt-3"
                  [variant]="stageIndex() === i ? 'primary' : 'secondary'"
                  [loading]="busy() === s.level"
                  [disabled]="!!busy()"
                  (click)="practice(s.level)"
                >
                  {{ 'competence.practice.' + s.level | t }}
                </button>
              } @else {
                <a mmpButton size="sm" variant="secondary" class="mt-3" href="#theorie">
                  {{ 'competence.readTheory' | t }}
                </a>
              }
            </li>
          }
        </ol>
        @if (error()) {
          <p class="mt-3 text-danger" role="alert">{{ error()! | t }}</p>
        }
      </section>

      @if (theory.value(); as th) {
        <section id="theorie" class="mt-8 scroll-mt-20" aria-labelledby="theory-heading">
          <h2 id="theory-heading" class="text-xl font-semibold">
            {{ 'competence.theory' | t }}: {{ th.title }}
          </h2>
          <p class="mt-1 text-sm text-fg-muted">{{ 'competence.contentGerman' | t }}</p>
          <mmp-markdown class="mt-3" [content]="th.intro" />

          @for (sec of sections(); track $index) {
            <mmp-card class="mt-4 block" [heading]="sec.heading" [level]="3">
              <mmp-markdown [content]="sec.body" />
              @if (sec.keyFact) {
                <div class="mt-3 rounded-md border-l-4 border-primary bg-primary-soft p-3">
                  <p class="text-xs font-semibold uppercase text-primary">
                    {{ 'competence.keyFact' | t }}
                  </p>
                  <mmp-markdown [content]="sec.keyFact" />
                </div>
              }
            </mmp-card>
          }

          @if (examples().length) {
            <h3 class="mt-6 text-lg font-semibold">{{ 'competence.examples' | t }}</h3>
            @for (ex of examples(); track $index) {
              <mmp-card class="mt-3 block" [heading]="ex.title" [level]="4">
                <mmp-markdown [content]="ex.problem" />
                <details class="mt-3">
                  <summary class="cursor-pointer font-medium text-primary">
                    {{ 'competence.showSteps' | t }}
                  </summary>
                  <ol class="mt-2 list-decimal space-y-1 pl-5">
                    @for (step of ex.steps; track $index) {
                      <li><mmp-markdown [content]="step" /></li>
                    }
                  </ol>
                  <div class="mt-2 rounded-md bg-surface-muted p-2">
                    <span class="font-semibold">{{ 'competence.result' | t }}</span>
                    <mmp-markdown [content]="ex.result" />
                  </div>
                </details>
              </mmp-card>
            }
          }

          @if (th.pitfalls.length) {
            <h3 class="mt-6 text-lg font-semibold">{{ 'editor.mistakes' | t }}</h3>
            <ul class="mt-2 list-disc space-y-1 pl-5">
              @for (p of th.pitfalls; track $index) {
                <li><mmp-markdown [content]="p" /></li>
              }
            </ul>
          }

          @if (otherSections() > 0) {
            <button
              mmpButton
              variant="ghost"
              size="sm"
              class="mt-4"
              (click)="wholeChapter.set(!wholeChapter())"
            >
              {{
                (wholeChapter() ? 'competence.onlyThis' : 'competence.wholeChapter')
                  | t: { count: otherSections() }
              }}
            </button>
          }
          <p class="mt-6 text-xs text-fg-muted">
            {{
              'task.source'
                | t: { attribution: th.license.attribution, license: th.license.license }
            }}
          </p>
        </section>
      } @else if (theory.error()) {
        <p class="mt-8 text-fg-muted">{{ 'competence.noTheory' | t }}</p>
      } @else {
        <mmp-skeleton class="mt-8" height="16rem" />
      }
    } @else if (catalog.error() || (catalog.value() && !competence())) {
      <p class="mt-4 text-danger" role="alert">{{ 'competence.notFound' | t }}</p>
    } @else {
      <mmp-skeleton class="mt-4" height="20rem" />
    }
  `,
})
export class CompetencePage {
  /** Routen-Parameter `:code`, z. B. „AG 2.1“ */
  readonly code = input.required<string>();

  private readonly curriculum = inject(CurriculumApi);
  private readonly analytics = inject(AnalyticsApi);
  private readonly practiceApi = inject(PracticeApi);
  private readonly router = inject(Router);
  protected readonly areaOf = areaOf;
  protected readonly steps = STEPS;
  protected readonly busy = signal<Level | null>(null);
  protected readonly error = signal<string | null>(null);
  protected readonly wholeChapter = signal(false);

  private readonly exam = computed(() => examOfCompetence(this.code()));
  protected readonly catalog = resource({
    params: () => this.exam(),
    loader: ({ params }) => this.curriculum.catalog(params),
  });
  private readonly path = resource({ loader: () => this.analytics.path() });

  protected readonly competence = computed(() => {
    for (const area of this.catalog.value()?.areas ?? [])
      for (const chapter of area.chapters)
        for (const c of chapter.competences)
          if (c.code === this.code())
            return { code: c.code, description: c.description, chapter: chapter.code };
    return null;
  });
  protected readonly progress = computed(() => {
    for (const area of this.path.value()?.areas ?? [])
      for (const c of area.competences) if (c.code === this.code()) return c;
    return null;
  });
  /** Aktueller Schritt; „sicher“ zählt als abgeschlossener letzter Schritt */
  protected readonly stageIndex = computed(() =>
    STAGES.indexOf(this.progress()?.stage ?? 'verstehen'),
  );

  protected readonly theory = resource({
    params: () => {
      const c = this.competence();
      return c ? { exam: this.exam(), chapter: c.chapter } : undefined;
    },
    loader: ({ params }) => this.curriculum.theory(params.exam, params.chapter),
  });
  private readonly relevant = <T extends { competences: string[] }>(items: readonly T[]) =>
    this.wholeChapter() ? [...items] : items.filter((i) => i.competences.includes(this.code()));
  protected readonly sections = computed(() => this.relevant(this.theory.value()?.sections ?? []));
  protected readonly examples = computed(() => this.relevant(this.theory.value()?.examples ?? []));
  protected readonly otherSections = computed(() => {
    const all = this.theory.value()?.sections ?? [];
    return all.filter((s) => !s.competences.includes(this.code())).length;
  });

  protected async practice(level: Level): Promise<void> {
    this.busy.set(level);
    this.error.set(null);
    try {
      const s = await this.practiceApi.start({
        mode: 'competence',
        competence: this.code(),
        level,
        count: 5,
      });
      await this.router.navigate(['/ueben/sitzung', s.id]);
    } catch (e) {
      this.error.set(problemMessage(e, 'practice.startError'));
    } finally {
      this.busy.set(null);
    }
  }

  protected pct(x: number): string {
    return `${Math.round(x * 100)} %`;
  }
}
