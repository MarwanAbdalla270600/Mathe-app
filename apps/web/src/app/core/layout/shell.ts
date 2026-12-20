import { ChangeDetectionStrategy, Component, computed, inject } from '@angular/core';
import { Router, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { I18n, type Lang, ToastHost, TranslatePipe } from '@mmp/ui';
import { AuthService } from '../auth/auth.service';
import { FormulaSheet } from '../../shared/formula-sheet/formula-sheet';
import { type ThemePreference, ThemeService } from '../theme/theme.service';

interface NavItem {
  readonly path: string;
  readonly label: string;
}

@Component({
  selector: 'mmp-shell',
  imports: [TranslatePipe, RouterOutlet, RouterLink, RouterLinkActive, ToastHost, FormulaSheet],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <a
      href="#main"
      class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-md focus:bg-surface focus:px-4 focus:py-2"
    >
      {{ 'shell.skip' | t }}
    </a>
    <header
      class="sticky top-0 z-40 print:hidden border-b border-border bg-surface/95 backdrop-blur"
    >
      <div class="mx-auto flex max-w-6xl items-center gap-4 px-4 py-2.5">
        <a routerLink="/" class="flex items-center gap-2 font-semibold text-fg">
          <span
            class="flex size-8 items-center justify-center rounded-md bg-primary text-primary-fg"
            aria-hidden="true"
            >∫</span
          >
          <span class="sr-only sm:not-sr-only">MatheMaturaPilot</span>
        </a>
        @if (auth.isAuthenticated()) {
          <nav [attr.aria-label]="'shell.nav' | t" class="ml-4 hidden gap-1 md:flex">
            @for (item of nav(); track item.path) {
              <a
                [routerLink]="item.path"
                routerLinkActive="bg-primary-soft text-primary"
                [routerLinkActiveOptions]="{ exact: item.path === '/' }"
                class="whitespace-nowrap rounded-md px-3 py-1.5 text-sm font-medium text-fg-muted hover:text-fg"
                >{{ item.label | t }}</a
              >
            }
          </nav>
        }
        <div class="ml-auto flex min-w-0 items-center gap-1 sm:gap-2">
          <label class="sr-only" for="lang">{{ 'shell.language' | t }}</label>
          <select
            id="lang"
            class="rounded-md border border-border bg-surface px-2 py-1 text-sm"
            [value]="i18n.lang()"
            (change)="setLang($any($event.target).value)"
          >
            <option value="de" lang="de">DE</option>
            <option value="en" lang="en">EN</option>
          </select>
          <label class="sr-only" for="theme">{{ 'shell.theme' | t }}</label>
          <!-- Auf dem Handy nur im Profil (Platz in der Kopfzeile) -->
          <select
            id="theme"
            class="hidden rounded-md border border-border bg-surface px-2 py-1 text-sm sm:block"
            [value]="theme.preference()"
            (change)="setTheme($any($event.target).value)"
          >
            <option value="system">{{ 'shell.themeSystem' | t }}</option>
            <option value="light">{{ 'shell.themeLight' | t }}</option>
            <option value="dark">{{ 'shell.themeDark' | t }}</option>
          </select>
          @if (auth.isAuthenticated()) {
            <mmp-formula-sheet />
            <a
              routerLink="/profil"
              class="max-w-32 truncate rounded-md px-2 py-1.5 text-sm font-medium text-fg-muted hover:text-fg sm:max-w-48 sm:px-3"
              >{{ auth.me()?.name }}</a
            >
            <button
              type="button"
              class="shrink-0 rounded-md px-2 py-1.5 text-sm text-fg-muted hover:text-fg sm:px-3"
              (click)="signOut()"
            >
              {{ 'shell.signOut' | t }}
            </button>
          } @else if (auth.status() === 'anonymous') {
            <a
              routerLink="/anmelden"
              class="rounded-md px-3 py-1.5 text-sm font-medium text-primary"
              >{{ 'shell.signIn' | t }}</a
            >
            <a
              routerLink="/registrieren"
              class="rounded-md bg-primary px-3 py-1.5 text-sm font-medium text-primary-fg hover:bg-primary-hover"
              >{{ 'shell.start' | t }}</a
            >
          }
        </div>
      </div>
      @if (auth.isAuthenticated()) {
        <nav
          [attr.aria-label]="'shell.navMobile' | t"
          class="flex gap-1 overflow-x-auto border-t border-border px-2 py-1 md:hidden"
        >
          @for (item of nav(); track item.path) {
            <a
              [routerLink]="item.path"
              routerLinkActive="bg-primary-soft text-primary"
              [routerLinkActiveOptions]="{ exact: item.path === '/' }"
              class="shrink-0 rounded-md px-3 py-1.5 text-sm font-medium text-fg-muted"
              >{{ item.label | t }}</a
            >
          }
        </nav>
      }
    </header>

    <main
      id="main"
      class="mx-auto min-h-[70dvh] max-w-6xl px-4 py-6 sm:py-10 print:min-h-0 print:max-w-none print:p-0"
      tabindex="-1"
    >
      <router-outlet />
    </main>

    <footer class="border-t border-border py-6 text-sm text-fg-muted print:hidden">
      <div class="mx-auto flex max-w-6xl flex-wrap gap-4 px-4">
        <span>{{ 'shell.footer' | t }}</span>
        <a routerLink="/datenschutz" class="underline">{{ 'title.privacy' | t }}</a>
        <a routerLink="/impressum" class="underline">{{ 'title.imprint' | t }}</a>
        <a routerLink="/barrierefreiheit" class="underline">{{ 'title.a11y' | t }}</a>
      </div>
    </footer>
    <mmp-toast-host />
  `,
  host: { class: 'block min-h-dvh bg-bg text-fg' },
})
export class Shell {
  protected readonly i18n = inject(I18n);
  protected readonly auth = inject(AuthService);
  protected readonly theme = inject(ThemeService);
  private readonly router = inject(Router);

  protected readonly nav = computed<NavItem[]>(() => [
    { path: '/', label: 'nav.overview' },
    { path: '/lernen', label: 'title.learn' },
    { path: '/ueben', label: 'title.practice' },
    { path: '/aufgaben', label: 'title.pool' },
    { path: '/simulation', label: 'title.simulation' },
    { path: '/fortschritt', label: 'title.progress' },
    ...(this.auth.can('content:review') ? [{ path: '/redaktion', label: 'title.editor' }] : []),
  ]);

  protected setLang(lang: Lang): void {
    void this.i18n.use(lang);
  }

  protected setTheme(pref: ThemePreference): void {
    this.theme.set(pref);
  }

  protected async signOut(): Promise<void> {
    await this.auth.signOut();
    await this.router.navigateByUrl('/');
  }
}
