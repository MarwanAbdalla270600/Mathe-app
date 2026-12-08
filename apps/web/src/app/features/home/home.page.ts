import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { AHS_CONTENT_AREA_LABELS, AHS_CONTENT_AREAS } from '@mmp/domain';
import { SystemApi } from '../../core/api/system-api';

@Component({
  selector: 'mmp-home-page',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-3xl font-bold tracking-tight">Servus! Bereit für die Mathe-Matura?</h1>
    <p class="mt-3 max-w-prose text-slate-600 dark:text-slate-300">
      Übe Grundkompetenzen, simuliere die Klausur unter echten Bedingungen und sieh genau, wo du
      stehst – für AHS und BHS.
    </p>

    <h2 class="mt-10 text-xl font-semibold">Inhaltsbereiche (AHS)</h2>
    <ul class="mt-4 grid gap-3 sm:grid-cols-2">
      @for (area of areas; track area.code) {
        <li class="rounded-lg border border-slate-200 p-4 dark:border-slate-800">
          <span
            class="inline-block rounded px-2 py-0.5 text-sm font-semibold text-white"
            [style.background-color]="'var(--color-area-' + area.code.toLowerCase() + ')'"
            >{{ area.code }}</span
          >
          <span class="ml-2">{{ area.label }}</span>
        </li>
      }
    </ul>

    <p class="mt-10 text-sm text-slate-500" role="status">
      API-Status:
      @if (health.isLoading()) {
        wird geprüft …
      } @else if (health.hasValue()) {
        {{ health.value().status === 'ok' ? 'verbunden' : 'eingeschränkt' }} (Version
        {{ health.value().version }})
      } @else {
        nicht erreichbar
      }
    </p>
  `,
})
export class HomePage {
  protected readonly areas = AHS_CONTENT_AREAS.map((code) => ({
    code,
    label: AHS_CONTENT_AREA_LABELS[code],
  }));
  protected readonly health = inject(SystemApi).readiness();
}
