import { ChangeDetectionStrategy, Component, input } from '@angular/core';

/** Schmales, zentriertes Layout für Anmelde- und Registrierungsseiten. */
@Component({
  selector: 'mmp-auth-layout',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="mx-auto max-w-md">
      <h1 class="text-2xl font-bold tracking-tight">{{ heading() }}</h1>
      @if (lead()) {
        <p class="mt-2 text-fg-muted">{{ lead() }}</p>
      }
      <div
        class="mt-6 rounded-xl border border-border bg-surface p-5 shadow-[var(--shadow-card)] sm:p-6"
      >
        <ng-content />
      </div>
      <div class="mt-4 text-center text-sm text-fg-muted"><ng-content select="[authFooter]" /></div>
    </div>
  `,
})
export class AuthLayout {
  readonly heading = input.required<string>();
  readonly lead = input<string>();
}
