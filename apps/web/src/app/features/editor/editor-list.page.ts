import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import { PercentPipe } from '@angular/common';
import { RouterLink } from '@angular/router';
import { Badge, type BadgeTone, FormField, Input, Skeleton } from '@mmp/ui';
import { EditorApi } from '../../core/api/editor-api';

const STATUS_TONE: Record<string, BadgeTone> = {
  draft: 'neutral',
  review: 'warning',
  published: 'success',
  retired: 'danger',
};

/** Redaktion: alle Aufgaben mit Status, Herkunft und Nutzungsdaten. Freigabe passiert per Pull Request. */
@Component({
  selector: 'mmp-editor-list-page',
  imports: [PercentPipe, RouterLink, Badge, FormField, Input, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">Redaktion</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      Aufgaben werden im Repository (packages/content/tasks) gepflegt und per Pull Request
      freigegeben. Hier prüfst du Darstellung, Lösung, Herkunft und wie die Aufgabe im Einsatz
      funktioniert.
    </p>
    <div class="mt-4 flex flex-wrap gap-3">
      <mmp-form-field label="Suche" class="w-64">
        <input
          mmpInput
          type="search"
          [value]="query()"
          (input)="query.set($any($event.target).value)"
        />
      </mmp-form-field>
      <mmp-form-field label="Status" class="w-48">
        <select mmpInput (change)="status.set($any($event.target).value)">
          <option value="">Alle</option>
          <option value="draft">Entwurf</option>
          <option value="review">In Prüfung</option>
          <option value="published">Freigegeben</option>
          <option value="retired">Zurückgezogen</option>
        </select>
      </mmp-form-field>
    </div>
    @if (tasks.value()) {
      <table class="mt-4 w-full text-left text-sm">
        <caption class="sr-only">
          Aufgaben ({{
            filtered().length
          }})
        </caption>
        <thead class="text-fg-muted">
          <tr>
            <th scope="col" class="py-1">Aufgabe</th>
            <th scope="col">Status</th>
            <th scope="col">Kompetenzen</th>
            <th scope="col">Herkunft</th>
            <th scope="col">Antworten</th>
            <th scope="col">Lösungsquote (geschätzt)</th>
          </tr>
        </thead>
        <tbody>
          @for (t of filtered(); track t.id) {
            <tr class="border-t border-border">
              <td class="py-2">
                <a [routerLink]="['/redaktion', t.id]" class="font-medium underline">{{
                  t.title
                }}</a>
                <span class="block font-mono text-xs text-fg-muted"
                  >{{ t.slug }} · {{ t.format }}</span
                >
              </td>
              <td>
                <mmp-badge [tone]="tone(t.status)">{{ t.status }}</mmp-badge>
              </td>
              <td class="font-mono text-xs">{{ t.competenceCodes.join(', ') }}</td>
              <td>{{ t.licenseSource }}</td>
              <td>{{ t.answers }}</td>
              <td>{{ t.estimatedSolveRate === null ? '–' : (t.estimatedSolveRate | percent) }}</td>
            </tr>
          }
        </tbody>
      </table>
    } @else {
      <mmp-skeleton class="mt-4" height="20rem" />
    }
  `,
})
export class EditorListPage {
  private readonly api = inject(EditorApi);
  protected readonly tasks = resource({ loader: () => this.api.tasks() });
  protected readonly query = signal('');
  protected readonly status = signal('');
  protected readonly filtered = computed(() => {
    const q = this.query().toLowerCase();
    return (this.tasks.value() ?? []).filter(
      (t) =>
        (!this.status() || t.status === this.status()) &&
        (!q ||
          t.title.toLowerCase().includes(q) ||
          t.slug.includes(q) ||
          t.competenceCodes.some((c) => c.toLowerCase().includes(q))),
    );
  });
  protected tone = (s: string): BadgeTone => STATUS_TONE[s] ?? 'neutral';
}
