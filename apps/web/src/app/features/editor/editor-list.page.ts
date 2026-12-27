import { ChangeDetectionStrategy, Component, computed, inject, resource } from '@angular/core';
import { PercentPipe } from '@angular/common';
import { RouterLink } from '@angular/router';
import { Badge, type BadgeTone, FormField, Input, Skeleton, I18n, TranslatePipe } from '@mmp/ui';
import { EditorApi } from '../../core/api/editor-api';
import { urlState } from '../../shared/url/url-state';

const STATUS_TONE: Record<string, BadgeTone> = {
  draft: 'neutral',
  review: 'warning',
  published: 'success',
  retired: 'danger',
};

/** Redaktion: alle Aufgaben mit Status, Herkunft und Nutzungsdaten. Freigabe passiert per Pull Request. */
@Component({
  selector: 'mmp-editor-list-page',
  imports: [TranslatePipe, PercentPipe, RouterLink, Badge, FormField, Input, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'editor.heading' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      {{ 'editor.lead' | t }}
    </p>
    <div class="mt-4 flex flex-wrap gap-3">
      <mmp-form-field [label]="'editor.search' | t" class="w-64">
        <input
          mmpInput
          type="search"
          [value]="query()"
          (input)="query.set($any($event.target).value)"
        />
      </mmp-form-field>
      <mmp-form-field [label]="'editor.status' | t" class="w-48">
        <select mmpInput [value]="status()" (change)="status.set($any($event.target).value)">
          <option value="" [selected]="status() === ''">{{ 'editor.all' | t }}</option>
          <option value="draft" [selected]="status() === 'draft'">
            {{ 'editor.st.draft' | t }}
          </option>
          <option value="review" [selected]="status() === 'review'">
            {{ 'editor.st.review' | t }}
          </option>
          <option value="published" [selected]="status() === 'published'">
            {{ 'editor.st.published' | t }}
          </option>
          <option value="retired" [selected]="status() === 'retired'">
            {{ 'editor.st.retired' | t }}
          </option>
        </select>
      </mmp-form-field>
    </div>
    @if (tasks.value()) {
      <table class="mt-4 w-full text-left text-sm">
        <caption class="sr-only">
          {{
            'editor.caption' | t: { n: filtered().length }
          }}
        </caption>
        <thead class="text-fg-muted">
          <tr>
            <th scope="col" class="py-1">{{ 'editor.col.task' | t }}</th>
            <th scope="col">{{ 'editor.status' | t }}</th>
            <th scope="col">{{ 'editor.col.competences' | t }}</th>
            <th scope="col">{{ 'editor.col.origin' | t }}</th>
            <th scope="col">{{ 'editor.col.answers' | t }}</th>
            <th scope="col">{{ 'editor.col.solveRate' | t }}</th>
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
                <mmp-badge [tone]="tone(t.status)">{{ 'editor.st.' + t.status | t }}</mmp-badge>
              </td>
              <td class="font-mono text-xs">{{ t.competenceCodes.join(', ') }}</td>
              <td>{{ t.licenseSource }}</td>
              <td>{{ t.answers }}</td>
              <td>
                {{
                  t.estimatedSolveRate === null
                    ? '–'
                    : (t.estimatedSolveRate | percent: undefined : i18n.locale())
                }}
              </td>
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
  protected readonly i18n = inject(I18n);
  private readonly api = inject(EditorApi);
  protected readonly tasks = resource({ loader: () => this.api.tasks() });
  protected readonly query = urlState('q', '');
  protected readonly status = urlState('status', '');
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
