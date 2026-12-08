import { ChangeDetectionStrategy, Component, computed, inject } from '@angular/core';
import { Router, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { ToastHost } from '@mmp/ui';
import { AuthService } from '../auth/auth.service';
import { type ThemePreference, ThemeService } from '../theme/theme.service';

interface NavItem {
  readonly path: string;
  readonly label: string;
}

@Component({
  selector: 'mmp-shell',
  imports: [RouterOutlet, RouterLink, RouterLinkActive, ToastHost],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <a
      href="#main"
      class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-md focus:bg-surface focus:px-4 focus:py-2"
    >
      Zum Inhalt springen
    </a>
    <header class="sticky top-0 z-40 border-b border-border bg-surface/95 backdrop-blur">
      <div class="mx-auto flex max-w-6xl items-center gap-4 px-4 py-2.5">
        <a routerLink="/" class="flex items-center gap-2 font-semibold text-fg">
          <span
            class="flex size-8 items-center justify-center rounded-md bg-primary text-primary-fg"
            aria-hidden="true"
            >∫</span
          >
          <span>MatheMaturaPilot</span>
        </a>
        @if (auth.isAuthenticated()) {
          <nav aria-label="Hauptnavigation" class="ml-4 hidden gap-1 md:flex">
            @for (item of nav(); track item.path) {
              <a
                [routerLink]="item.path"
                routerLinkActive="bg-primary-soft text-primary"
                [routerLinkActiveOptions]="{ exact: item.path === '/' }"
                class="rounded-md px-3 py-1.5 text-sm font-medium text-fg-muted hover:text-fg"
                >{{ item.label }}</a
              >
            }
          </nav>
        }
        <div class="ml-auto flex items-center gap-2">
          <label class="sr-only" for="theme">Farbschema</label>
          <select
            id="theme"
            class="rounded-md border border-border bg-surface px-2 py-1 text-sm"
            [value]="theme.preference()"
            (change)="setTheme($any($event.target).value)"
          >
            <option value="system">System</option>
            <option value="light">Hell</option>
            <option value="dark">Dunkel</option>
          </select>
          @if (auth.isAuthenticated()) {
            <a
              routerLink="/profil"
              class="rounded-md px-3 py-1.5 text-sm font-medium text-fg-muted hover:text-fg"
              >{{ auth.me()?.name }}</a
            >
            <button
              type="button"
              class="rounded-md px-3 py-1.5 text-sm text-fg-muted hover:text-fg"
              (click)="signOut()"
            >
              Abmelden
            </button>
          } @else if (auth.status() === 'anonymous') {
            <a
              routerLink="/anmelden"
              class="rounded-md px-3 py-1.5 text-sm font-medium text-primary"
              >Anmelden</a
            >
            <a
              routerLink="/registrieren"
              class="rounded-md bg-primary px-3 py-1.5 text-sm font-medium text-primary-fg hover:bg-primary-hover"
              >Kostenlos starten</a
            >
          }
        </div>
      </div>
      @if (auth.isAuthenticated()) {
        <nav
          aria-label="Hauptnavigation mobil"
          class="flex gap-1 overflow-x-auto border-t border-border px-2 py-1 md:hidden"
        >
          @for (item of nav(); track item.path) {
            <a
              [routerLink]="item.path"
              routerLinkActive="bg-primary-soft text-primary"
              [routerLinkActiveOptions]="{ exact: item.path === '/' }"
              class="shrink-0 rounded-md px-3 py-1.5 text-sm font-medium text-fg-muted"
              >{{ item.label }}</a
            >
          }
        </nav>
      }
    </header>

    <main id="main" class="mx-auto min-h-[70dvh] max-w-6xl px-4 py-6 sm:py-10" tabindex="-1">
      <router-outlet />
    </main>

    <footer class="border-t border-border py-6 text-sm text-fg-muted">
      <div class="mx-auto flex max-w-6xl flex-wrap gap-4 px-4">
        <span>© MatheMaturaPilot · Hosting in der EU · Keine Werbung</span>
        <a routerLink="/datenschutz" class="underline">Datenschutz</a>
        <a routerLink="/impressum" class="underline">Impressum</a>
        <a routerLink="/barrierefreiheit" class="underline">Barrierefreiheit</a>
      </div>
    </footer>
    <mmp-toast-host />
  `,
  host: { class: 'block min-h-dvh bg-bg text-fg' },
})
export class Shell {
  protected readonly auth = inject(AuthService);
  protected readonly theme = inject(ThemeService);
  private readonly router = inject(Router);

  protected readonly nav = computed<NavItem[]>(() => [
    { path: '/', label: 'Übersicht' },
    { path: '/lernen', label: 'Lernen' },
    { path: '/ueben', label: 'Üben' },
    { path: '/simulation', label: 'Simulation' },
    { path: '/fortschritt', label: 'Fortschritt' },
    ...(this.auth.can('classroom:manage') || this.auth.can('classroom:join')
      ? [{ path: '/klassen', label: 'Klassen' }]
      : []),
    ...(this.auth.can('content:review') ? [{ path: '/redaktion', label: 'Redaktion' }] : []),
  ]);

  protected setTheme(pref: ThemePreference): void {
    this.theme.set(pref);
  }

  protected async signOut(): Promise<void> {
    await this.auth.signOut();
    await this.router.navigateByUrl('/');
  }
}
