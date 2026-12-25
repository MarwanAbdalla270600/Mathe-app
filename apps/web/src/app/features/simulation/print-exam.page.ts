import {
  ApplicationRef,
  ChangeDetectionStrategy,
  Component,
  computed,
  DOCUMENT,
  inject,
  input,
  resource,
  signal,
} from '@angular/core';
import { RouterLink } from '@angular/router';
import type { PrintableTaskDto } from '@mmp/contracts';
import { Button, MarkdownMath, Skeleton, TranslatePipe } from '@mmp/ui';
import { AssessmentApi } from '../../core/api/assessment-api';
import { problemMessage } from '../../core/api/problem';
import { FigureView } from '../../shared/task/figure-view';

type Mode = 'exam' | 'solution';

/**
 * Eigene Klausur auf Papier: Angabe ohne Auswahlmöglichkeiten (freie Antworten auf Linien) und ein
 * eigenes Lösungsblatt. Gedruckt bzw. als PDF gesichert wird über den Druckdialog des Browsers.
 */
@Component({
  selector: 'mmp-print-exam-page',
  imports: [TranslatePipe, RouterLink, Button, MarkdownMath, Skeleton, FigureView],
  changeDetection: ChangeDetectionStrategy.OnPush,
  styles: `
    .lines {
      background-image: linear-gradient(to bottom, transparent calc(100% - 1px), #9ca3af 1px);
      background-size: 100% 2.2rem;
    }
    @media print {
      .avoid-break {
        break-inside: avoid;
      }
      .task + .task {
        margin-top: 1.25rem;
      }
    }
  `,
  template: `
    <div class="print:hidden">
      <a routerLink="/simulation" class="text-sm underline">← {{ 'print.back' | t }}</a>
      <h1 class="mt-2 text-2xl font-bold tracking-tight">{{ 'print.heading' | t }}</h1>
      <p class="mt-2 max-w-prose text-fg-muted">{{ 'print.lead' | t }}</p>

      @if (exam.value()) {
        <div class="mt-4 flex flex-wrap gap-2">
          <button mmpButton (click)="print('exam')">{{ 'print.printExam' | t }}</button>
          <button mmpButton variant="secondary" (click)="print('solution')">
            {{ 'print.printSolution' | t }}
          </button>
          <button mmpButton variant="ghost" [loading]="exam.isLoading()" (click)="exam.reload()">
            {{ 'print.reroll' | t }}
          </button>
        </div>
        <p class="mt-2 text-xs text-fg-muted">{{ 'print.pdfHint' | t }}</p>

        <div class="mt-6 flex gap-1 border-b border-border" role="tablist">
          @for (m of modes; track m) {
            <button
              type="button"
              role="tab"
              [attr.aria-selected]="view() === m"
              class="-mb-px rounded-t-md border border-transparent px-4 py-2 text-sm font-medium"
              [class]="
                view() === m ? 'border-border border-b-surface bg-surface text-fg' : 'text-fg-muted'
              "
              (click)="view.set(m)"
            >
              {{ 'print.tab.' + m | t }}
            </button>
          }
        </div>
      }
    </div>

    @if (exam.value(); as e) {
      <!-- Angabe -->
      <article
        class="rounded-b-lg border border-t-0 border-border bg-white p-6 text-black sm:p-10 print:border-0 print:p-0"
        [class]="docClass('exam')"
      >
        <header class="avoid-break border-b-2 border-black pb-3">
          <div class="grid grid-cols-[auto_1fr_auto_8rem] items-end gap-x-3 gap-y-3 text-sm">
            <span>{{ 'print.name' | t }}</span><span class="border-b border-black"></span>
            <span>{{ 'print.date' | t }}</span><span class="border-b border-black"></span>
            <span>{{ 'print.class' | t }}</span><span class="border-b border-black"></span>
            <span>{{ 'print.points' | t }}</span><span class="border-b border-black text-right"
              >/ {{ fmt(e.maxPoints) }}</span
            >
          </div>
          <h2 class="mt-5 text-xl font-bold">{{ e.title }}</h2>
          <p class="mt-1 text-sm">
            {{
              'print.meta'
                | t: { minutes: e.durationMinutes, count: e.tasks.length, points: fmt(e.maxPoints) }
            }}
          </p>
          <p class="mt-1 text-xs">{{ 'print.rules' | t }}</p>
        </header>

        @for (t of e.tasks; track t.taskId; let i = $index) {
          <section class="task mt-8">
            <div class="avoid-break">
              <h3 class="flex flex-wrap items-baseline gap-x-3 text-base font-bold">
                <span>{{ 'print.task' | t: { n: i + 1 } }}</span>
                <span>{{ t.title }}</span>
                <span class="ml-auto text-sm font-normal"
                  >{{ partLabel(t.part) }} · {{ pointsOf(t) }} P.</span
                >
              </h3>
              @if (t.context) {
                <mmp-markdown class="mt-2 block" [content]="t.context" />
              }
              @for (f of t.contextFigures; track $index) {
                <mmp-figure-view class="mt-3 block" [figure]="f" />
              }
            </div>
            @for (s of t.subtasks; track s.id) {
              <div class="mt-4">
                <div class="avoid-break">
                  @if (t.subtasks.length > 1) {
                    <p class="font-semibold">
                      {{ s.label }}) <span class="font-normal">({{ fmt(s.points) }} P.)</span>
                    </p>
                  }
                  <mmp-markdown class="block" [content]="s.prompt" />
                  @for (f of s.figures; track $index) {
                    <mmp-figure-view class="mt-3 block" [figure]="f" />
                  }
                  @if (s.layout === 'statements') {
                    <ol class="mt-3 space-y-1.5">
                      @for (it of s.items; track it.label) {
                        <li class="grid grid-cols-[2rem_1fr] gap-2">
                          <span class="font-semibold">{{ it.label }})</span>
                          <mmp-markdown [content]="it.text" />
                        </li>
                      }
                    </ol>
                  }
                  @if (s.layout === 'list') {
                    <ol class="mt-3 space-y-3">
                      @for (it of s.items; track it.label) {
                        <li
                          class="grid grid-cols-[2rem_minmax(0,1fr)_minmax(0,1fr)] items-end gap-3"
                        >
                          <span class="font-semibold">{{ it.label }}.</span>
                          <mmp-markdown [content]="it.text" />
                          <span class="lines block h-[2.2rem]"></span>
                        </li>
                      }
                    </ol>
                  }
                  @if (s.layout === 'gaps') {
                    <ul class="mt-3 space-y-3">
                      @for (it of s.items; track it.label) {
                        <li class="grid grid-cols-[3rem_1fr] items-end gap-2">
                          <span class="font-semibold">{{ it.label }}</span>
                          <span class="lines block h-[2.2rem]"></span>
                        </li>
                      }
                    </ul>
                  }
                </div>
                @if (s.layout === 'free' || s.layout === 'statements') {
                  <div
                    class="lines mt-2"
                    [style.height.rem]="2.2 * s.answerLines"
                    [attr.aria-label]="'print.answerSpace' | t"
                  ></div>
                }
              </div>
            }
          </section>
        }
      </article>

      <!-- Lösungsblatt -->
      <article
        class="rounded-b-lg border border-t-0 border-border bg-white p-6 text-black sm:p-10 print:border-0 print:p-0"
        [class]="docClass('solution')"
      >
        <header class="border-b-2 border-black pb-3">
          <h2 class="text-xl font-bold">{{ 'print.solutionTitle' | t: { title: e.title } }}</h2>
          <p class="mt-1 text-sm">{{ 'print.solutionMeta' | t: { points: fmt(e.maxPoints) } }}</p>
        </header>
        @for (t of e.tasks; track t.taskId; let i = $index) {
          <section class="task mt-6">
            <h3 class="flex flex-wrap items-baseline gap-x-3 text-base font-bold">
              <span>{{ 'print.task' | t: { n: i + 1 } }}</span>
              <span>{{ t.title }}</span>
              <span class="ml-auto text-sm font-normal">{{ pointsOf(t) }} P.</span>
            </h3>
            @for (s of t.subtasks; track s.id) {
              <div class="avoid-break mt-3 border-l-4 border-gray-300 pl-3">
                @if (t.subtasks.length > 1) {
                  <p class="font-semibold">{{ s.label }})</p>
                }
                <div class="text-sm">
                  <span class="font-semibold">{{ 'print.answer' | t }}</span>
                  <ul class="mt-1 space-y-1">
                    @for (a of s.answer; track $index) {
                      <li class="flex gap-2">
                        @if (a.label) {
                          <span class="font-semibold"
                            >{{ a.label
                            }}{{
                              s.layout === 'list' ? '.' : s.layout === 'statements' ? ')' : ''
                            }}</span
                          >
                        }
                        <mmp-markdown [content]="a.text" />
                      </li>
                    }
                  </ul>
                </div>
                @if (s.solution) {
                  <div class="mt-2 text-sm">
                    <span class="font-semibold">{{ 'print.solution' | t }}</span>
                    <mmp-markdown class="block" [content]="s.solution" />
                  </div>
                }
                @if (s.scoring) {
                  <div class="mt-2 text-xs">
                    <span class="font-semibold">{{ 'print.scoring' | t }}</span>
                    <mmp-markdown class="block" [content]="s.scoring" />
                  </div>
                }
              </div>
            }
          </section>
        }
      </article>
    } @else if (exam.error()) {
      <p class="mt-6 text-danger" role="alert">{{ errorText() | t }}</p>
    } @else {
      <div class="mt-6 space-y-3" aria-busy="true">
        <mmp-skeleton height="3rem" /><mmp-skeleton height="24rem" />
      </div>
    }
  `,
})
export class PrintExamPage {
  /** Query-Parameter: Klausurvorlage, Themen („AG,FA 1.4“) und Anzahl je Teil („typ1:4,typ2:1“) */
  readonly bp = input<string>();
  readonly topics = input<string>();
  readonly counts = input<string>();

  private readonly api = inject(AssessmentApi);
  private readonly doc = inject(DOCUMENT);
  private readonly appRef = inject(ApplicationRef);

  protected readonly modes: Mode[] = ['exam', 'solution'];
  protected readonly view = signal<Mode>('exam');
  /** Welches Dokument gerade gedruckt wird */
  protected readonly printing = signal<Mode>('exam');

  protected readonly exam = resource({
    params: () => ({ bp: this.bp(), topics: this.topics(), counts: this.counts() }),
    loader: ({ params }) => {
      const topics = (params.topics ?? '')
        .split(',')
        .map((t) => t.trim())
        .filter(Boolean);
      const counts = Object.fromEntries(
        (params.counts ?? '')
          .split(',')
          .map((p) => p.split(':'))
          .filter(([k, n]) => k && Number.isInteger(Number(n)))
          .map(([k, n]) => [k!, Number(n)]),
      );
      if (!params.bp || topics.length === 0) throw new Error('missing selection');
      return this.api.print(params.bp, topics, counts);
    },
  });

  protected readonly errorText = computed(() => problemMessage(this.exam.error(), 'print.error'));

  protected print(mode: Mode): void {
    const e = this.exam.value();
    this.printing.set(mode);
    const previous = this.doc.title;
    // Der Dokumenttitel wird zum Dateinamen beim Sichern als PDF
    if (e) this.doc.title = `${mode === 'exam' ? 'Klausur' : 'Lösungen'} – ${e.title}`;
    const restore = () => {
      this.doc.title = previous;
      this.doc.defaultView?.removeEventListener('afterprint', restore);
    };
    this.doc.defaultView?.addEventListener('afterprint', restore);
    // Synchron rendern (richtiges Dokument sichtbar) und sofort drucken: Safari auf iOS öffnet den
    // Druckdialog nur innerhalb der Klick-Geste – ein setTimeout davor wird stillschweigend ignoriert.
    this.appRef.tick();
    this.doc.defaultView?.print();
  }

  /** Am Bildschirm zeigt der Reiter, beim Drucken nur das gewählte Dokument. */
  protected docClass(mode: Mode): string {
    const screen = this.view() === mode ? 'block' : 'hidden';
    const paper = this.printing() === mode ? 'print:block' : 'print:hidden';
    return `${screen} ${paper}`;
  }

  protected partLabel(id: string): string {
    return this.exam.value()?.parts.find((p) => p.id === id)?.label ?? id;
  }
  protected pointsOf(t: PrintableTaskDto): string {
    return this.fmt(t.subtasks.reduce((s, st) => s + st.points, 0));
  }
  protected fmt(n: number): string {
    return Number.isInteger(n) ? String(n) : n.toLocaleString('de-AT');
  }
}
