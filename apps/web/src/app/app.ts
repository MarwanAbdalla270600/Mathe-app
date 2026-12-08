import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink, RouterOutlet } from '@angular/router';

@Component({
  selector: 'mmp-root',
  imports: [RouterOutlet, RouterLink],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <a
      href="#main"
      class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded focus:bg-white focus:px-4 focus:py-2 focus:text-black"
      >Zum Inhalt springen</a
    >
    <header class="border-b border-slate-200 dark:border-slate-800">
      <nav
        class="mx-auto flex max-w-5xl items-center justify-between px-4 py-3"
        aria-label="Hauptnavigation"
      >
        <a routerLink="/" class="text-lg font-semibold text-brand-700 dark:text-white"
          >MatheMaturaPilot</a
        >
      </nav>
    </header>
    <main id="main" class="mx-auto max-w-5xl px-4 py-8">
      <router-outlet />
    </main>
  `,
  host: { class: 'block min-h-dvh bg-white text-slate-900 dark:bg-slate-950 dark:text-slate-100' },
})
export class App {}
