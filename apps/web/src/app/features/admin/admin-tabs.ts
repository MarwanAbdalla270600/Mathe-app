import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';
import { TranslatePipe } from '@mmp/ui';

/** Registerkarten der Administration (Konten, Feedback) – als Links, damit jede eine eigene URL hat. */
@Component({
  selector: 'mmp-admin-tabs',
  imports: [TranslatePipe, RouterLink, RouterLinkActive],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <nav class="mb-6 flex gap-1 border-b border-border" [attr.aria-label]="'adminTabs.label' | t">
      @for (tab of tabs; track tab.path) {
        <a
          [routerLink]="tab.path"
          routerLinkActive="!border-primary !text-primary"
          ariaCurrentWhenActive="page"
          class="-mb-px border-b-2 border-transparent px-4 py-2 text-sm font-medium text-fg-muted transition-colors hover:text-fg"
          >{{ tab.label | t }}</a
        >
      }
    </nav>
  `,
})
export class AdminTabs {
  protected readonly tabs = [
    { path: '/admin/konten', label: 'adminTabs.users' },
    { path: '/admin/feedback', label: 'adminTabs.feedback' },
  ];
}
