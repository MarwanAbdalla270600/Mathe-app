import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  input,
  resource,
  signal,
} from '@angular/core';
import { PercentPipe } from '@angular/common';
import { RouterLink } from '@angular/router';
import { Badge, Button, Card, MarkdownMath, Skeleton } from '@mmp/ui';
import { EditorApi } from '../../core/api/editor-api';

interface SubtaskDoc {
  id: string;
  label: string;
  competences: string[];
  prompt: string;
  points: number;
  hints: string[];
  solution: string;
  scoring: string;
  response: Record<string, unknown>;
  typicalMistakes: { match?: string; description: string; hint: string }[];
}
interface TaskDoc {
  context?: string;
  subtasks: SubtaskDoc[];
  license: { source: string; license: string; attribution: string; url?: string };
  authors: string[];
  reviewers: string[];
}

/** Review-Vorschau einer Aufgabe inklusive Lösung, Bewertungsschlüssel und typischer Fehler. */
@Component({
  selector: 'mmp-editor-task-page',
  imports: [PercentPipe, RouterLink, Badge, Button, Card, MarkdownMath, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <a routerLink="/redaktion" class="text-sm underline">← Alle Aufgaben</a>
    @if (task.value(); as t) {
      <h1 class="mt-2 text-2xl font-bold tracking-tight">{{ t.summary.title }}</h1>
      <p class="mt-1 text-sm text-fg-muted">
        <span class="font-mono">{{ t.summary.slug }}</span> · {{ t.summary.format }} ·
        {{ t.summary.schoolGrade }}. Schulstufe · Schwierigkeit {{ t.summary.difficulty }} ·
        <mmp-badge tone="warning">{{ t.summary.status }}</mmp-badge>
      </p>
      <mmp-card class="mt-4" heading="Herkunft und Lizenz">
        <dl class="grid grid-cols-[auto_1fr] gap-x-4 gap-y-1 text-sm">
          <dt class="text-fg-muted">Quelle</dt>
          <dd>{{ doc().license.source }}</dd>
          <dt class="text-fg-muted">Lizenz</dt>
          <dd>{{ doc().license.license }}</dd>
          <dt class="text-fg-muted">Namensnennung</dt>
          <dd>{{ doc().license.attribution }}</dd>
          @if (doc().license.url) {
            <dt class="text-fg-muted">Link</dt>
            <dd>
              <a [href]="doc().license.url" target="_blank" rel="noopener" class="underline">{{
                doc().license.url
              }}</a>
            </dd>
          }
          <dt class="text-fg-muted">Autor:innen</dt>
          <dd>{{ doc().authors.join(', ') }}</dd>
          <dt class="text-fg-muted">Reviews</dt>
          <dd>{{ doc().reviewers.length ? doc().reviewers.join(', ') : 'noch keine' }}</dd>
          <dt class="text-fg-muted">Nutzung</dt>
          <dd>
            {{ t.summary.answers }} Antworten
            @if (t.summary.estimatedSolveRate !== null) {
              · geschätzte Lösungsquote {{ t.summary.estimatedSolveRate | percent }}
            }
          </dd>
        </dl>
      </mmp-card>
      <mmp-card class="mt-4" heading="Varianten">
        <p class="text-sm text-fg-muted">
          Die Zahlen werden bei jedem Üben neu erzeugt. Angezeigt wird Variante
          <span class="font-mono">{{ t.variant }}</span> – bitte mehrere Varianten prüfen.
        </p>
        <button mmpButton size="sm" variant="secondary" class="mt-2" (click)="otherVariant()">
          Andere Variante
        </button>
        @if (hasParameters()) {
          <details class="mt-3 text-sm">
            <summary class="cursor-pointer">Parameter und Bedingungen</summary>
            <pre class="mt-1 overflow-x-auto rounded-md bg-surface-muted p-2 text-xs">{{
              json({ parameters: t.parameters, constraints: t.constraints })
            }}</pre>
          </details>
        }
      </mmp-card>
      @if (doc().context) {
        <mmp-card class="mt-4" heading="Einleitung"
          ><mmp-markdown [content]="doc().context!"
        /></mmp-card>
      }
      @for (s of doc().subtasks; track s.id) {
        <mmp-card
          class="mt-4"
          [heading]="
            'Teilaufgabe ' + s.label + ' (' + s.points + ' P.) · ' + s.competences.join(', ')
          "
        >
          <mmp-markdown [content]="s.prompt" />
          <h3 class="mt-4 text-sm font-semibold">Antwortformat</h3>
          <pre class="mt-1 overflow-x-auto rounded-md bg-surface-muted p-2 text-xs">{{
            json(s.response)
          }}</pre>
          @if (s.hints.length) {
            <h3 class="mt-4 text-sm font-semibold">Hinweise</h3>
            <ol class="list-decimal pl-5">
              @for (h of s.hints; track $index) {
                <li><mmp-markdown [content]="h" /></li>
              }
            </ol>
          }
          <h3 class="mt-4 text-sm font-semibold">Lösung</h3>
          <mmp-markdown [content]="s.solution" />
          <h3 class="mt-4 text-sm font-semibold">Bewertungsschlüssel</h3>
          <mmp-markdown [content]="s.scoring" />
          @if (s.typicalMistakes.length) {
            <h3 class="mt-4 text-sm font-semibold">Typische Fehler</h3>
            <ul class="list-disc pl-5">
              @for (m of s.typicalMistakes; track $index) {
                <li>
                  @if (m.match) {
                    <span class="font-mono">{{ m.match }}</span>:
                  }
                  {{ m.description }}
                </li>
              }
            </ul>
          }
        </mmp-card>
      }
    } @else if (task.error()) {
      <p class="mt-4 text-danger" role="alert">Aufgabe nicht gefunden.</p>
    } @else {
      <mmp-skeleton class="mt-4" height="20rem" />
    }
  `,
})
export class EditorTaskPage {
  readonly id = input.required<string>();
  private readonly api = inject(EditorApi);
  private readonly variant = signal<number | undefined>(undefined);
  protected readonly task = resource({
    params: () => ({ id: this.id(), variant: this.variant() }),
    loader: ({ params }) => this.api.task(params.id, params.variant),
  });
  protected readonly hasParameters = computed(
    () => Object.keys(this.task.value()?.parameters ?? {}).length > 0,
  );

  protected otherVariant(): void {
    this.variant.set(Math.floor(Math.random() * 2 ** 31));
  }
  protected readonly doc = computed(() => this.task.value()!.document as unknown as TaskDoc);
  protected json = (v: unknown) => JSON.stringify(v, null, 2);
}
