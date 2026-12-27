import {
  ChangeDetectionStrategy,
  Component,
  computed,
  DOCUMENT,
  type ElementRef,
  effect,
  inject,
  signal,
  viewChild,
} from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { NgTemplateOutlet } from '@angular/common';
import { NavigationEnd, Router, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { I18n, type Lang, ToastHost, TranslatePipe } from '@mmp/ui';
import { filter } from 'rxjs';
import { FeedbackButton } from '../../shared/feedback/feedback-button';
import { FormulaSheet } from '../../shared/formula-sheet/formula-sheet';
import { AuthService } from '../auth/auth.service';
import { type ThemePreference, ThemeService } from '../theme/theme.service';
import { NavIcon, type NavIconName } from './nav-icon';

interface NavItem {
  readonly path: string;
  readonly label: string;
  readonly icon: NavIconName;
}

const SIDEBAR_KEY = 'mmp-sidebar-collapsed';
const THEME_ORDER: ThemePreference[] = ['system', 'light', 'dark'];
const THEME_ICON: Record<ThemePreference, NavIconName> = {
  system: 'auto',
  light: 'sun',
  dark: 'moon',
};

/**
 * App-Rahmen: Navigation in einer ein- und ausklappbaren Seitenleiste (am Handy als Schublade),
 * die Kopfzeile trägt nur Formelsammlung, Sprache, Farbschema und Profil.
 */
@Component({
  selector: 'mmp-shell',
  imports: [
    TranslatePipe,
    RouterOutlet,
    RouterLink,
    RouterLinkActive,
    ToastHost,
    FeedbackButton,
    FormulaSheet,
    NavIcon,
    NgTemplateOutlet,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <a
      href="#main"
      class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-md focus:bg-surface focus:px-4 focus:py-2"
    >
      {{ 'shell.skip' | t }}
    </a>

    <ng-template #brand let-compact="compact">
      <a routerLink="/" class="flex min-w-0 items-center gap-2.5 font-semibold text-fg">
        <span
          class="flex size-8 shrink-0 items-center justify-center rounded-lg bg-primary text-primary-fg"
          aria-hidden="true"
          >∫</span
        >
        @if (!compact) {
          <span class="truncate">MatheMaturaPilot</span>
        } @else {
          <span class="sr-only">MatheMaturaPilot</span>
        }
      </a>
    </ng-template>

    <ng-template #navList let-compact="compact">
      <ul class="grid gap-0.5">
        @for (item of nav(); track item.path) {
          <li>
            <a
              [routerLink]="item.path"
              routerLinkActive="!bg-primary-soft !text-primary"
              [routerLinkActiveOptions]="{ exact: item.path === '/' }"
              [attr.title]="compact ? (item.label | t) : null"
              class="flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium text-fg-muted transition-colors hover:bg-surface-muted hover:text-fg"
              [class.justify-center]="compact"
            >
              <mmp-nav-icon [name]="item.icon" />
              @if (!compact) {
                <span class="truncate">{{ item.label | t }}</span>
              } @else {
                <span class="sr-only">{{ item.label | t }}</span>
              }
            </a>
          </li>
        }
      </ul>
    </ng-template>

    @if (auth.isAuthenticated()) {
      <div class="md:flex">
        <!-- Seitenleiste (ab Tablet) -->
        <aside
          class="sticky top-0 hidden h-dvh shrink-0 flex-col border-r border-border bg-surface transition-[width] duration-200 md:flex print:hidden"
          [class]="collapsed() ? 'w-16' : 'w-60'"
        >
          <div class="flex h-14 items-center px-4" [class.justify-center]="collapsed()">
            <ng-container
              [ngTemplateOutlet]="brand"
              [ngTemplateOutletContext]="{ compact: collapsed() }"
            />
          </div>
          <nav [attr.aria-label]="'shell.nav' | t" class="flex-1 overflow-y-auto px-2 py-3">
            <ng-container
              [ngTemplateOutlet]="navList"
              [ngTemplateOutletContext]="{ compact: collapsed() }"
            />
          </nav>
          <div class="border-t border-border p-2">
            <button
              type="button"
              class="flex w-full items-center gap-3 rounded-lg px-3 py-2 text-sm text-fg-muted hover:bg-surface-muted hover:text-fg"
              [class.justify-center]="collapsed()"
              [attr.aria-expanded]="!collapsed()"
              [attr.aria-label]="(collapsed() ? 'shell.expand' : 'shell.collapse') | t"
              (click)="toggleCollapsed()"
            >
              <mmp-nav-icon [name]="collapsed() ? 'expand' : 'collapse'" />
              @if (!collapsed()) {
                <span>{{ 'shell.collapse' | t }}</span>
              }
            </button>
          </div>
        </aside>

        <!-- Schublade am Handy: natives <dialog> (Fokusfalle, Esc) -->
        <!-- eslint-disable-next-line @angular-eslint/template/click-events-have-key-events -->
        <dialog
          #drawer
          tabindex="-1"
          class="m-0 h-dvh outline-none max-h-dvh w-72 max-w-[85vw] border-r border-border bg-surface p-0 text-fg backdrop:bg-black/40 md:hidden"
          [attr.aria-label]="'shell.nav' | t"
          (click)="onDrawerBackdrop($event)"
          (close)="drawerOpen.set(false)"
        >
          <div class="flex h-14 items-center justify-between px-4">
            <ng-container
              [ngTemplateOutlet]="brand"
              [ngTemplateOutletContext]="{ compact: false }"
            />
            <button
              type="button"
              class="inline-flex size-9 items-center justify-center rounded-md text-fg-muted hover:bg-surface-muted hover:text-fg"
              [attr.aria-label]="'shell.closeMenu' | t"
              (click)="drawerOpen.set(false)"
            >
              <mmp-nav-icon name="close" />
            </button>
          </div>
          <nav class="px-2 py-3">
            <ng-container
              [ngTemplateOutlet]="navList"
              [ngTemplateOutletContext]="{ compact: false }"
            />
          </nav>
        </dialog>

        <div class="flex min-h-dvh min-w-0 flex-1 flex-col">
          <header
            class="sticky top-0 z-30 border-b border-border bg-surface/90 backdrop-blur print:hidden"
          >
            <div class="flex h-14 items-center gap-2 px-3 sm:px-6">
              <button
                type="button"
                class="inline-flex size-9 items-center justify-center rounded-md text-fg-muted hover:bg-surface-muted hover:text-fg md:hidden"
                [attr.aria-label]="'shell.openMenu' | t"
                [attr.aria-expanded]="drawerOpen()"
                (click)="drawerOpen.set(true)"
              >
                <mmp-nav-icon name="menu" />
              </button>
              <div class="md:hidden">
                <ng-container
                  [ngTemplateOutlet]="brand"
                  [ngTemplateOutletContext]="{ compact: true }"
                />
              </div>

              <div class="ml-auto flex items-center gap-1 sm:gap-2">
                <mmp-feedback-button />
                <mmp-formula-sheet />
                <label class="sr-only" for="lang">{{ 'shell.language' | t }}</label>
                <select
                  id="lang"
                  class="h-9 appearance-none rounded-md border border-transparent bg-transparent px-2 text-sm font-medium text-fg-muted hover:border-border hover:text-fg"
                  [value]="i18n.lang()"
                  (change)="setLang($any($event.target).value)"
                >
                  <option value="de" lang="de">DE</option>
                  <option value="en" lang="en">EN</option>
                </select>
                <button
                  type="button"
                  class="inline-flex size-9 items-center justify-center rounded-md text-fg-muted hover:bg-surface-muted hover:text-fg"
                  [attr.aria-label]="'shell.themeNow' | t: { theme: (themeLabel() | t) }"
                  [attr.title]="'shell.themeNow' | t: { theme: (themeLabel() | t) }"
                  (click)="cycleTheme()"
                >
                  <mmp-nav-icon [name]="themeIcon()" />
                </button>

                <details #profileMenu class="relative">
                  <summary
                    class="flex h-9 cursor-pointer list-none items-center gap-2 rounded-full p-0.5 sm:pr-2 text-sm font-medium text-fg-muted hover:text-fg [&::-webkit-details-marker]:hidden"
                  >
                    <span
                      class="flex size-8 shrink-0 items-center justify-center rounded-full bg-primary-soft text-xs font-semibold text-primary"
                      aria-hidden="true"
                      >{{ initials() }}</span
                    >
                    <span class="hidden max-w-40 truncate sm:inline">{{ auth.me()?.name }}</span>
                    <span class="sr-only">{{ 'shell.profileMenu' | t }}</span>
                  </summary>
                  <div
                    class="absolute right-0 z-40 mt-2 w-52 rounded-lg border border-border bg-surface p-1 shadow-lg"
                  >
                    <a
                      routerLink="/profil"
                      class="block rounded-md px-3 py-2 text-sm hover:bg-surface-muted"
                      (click)="closeProfile()"
                      >{{ 'title.profile' | t }}</a
                    >
                    <button
                      type="button"
                      class="block w-full rounded-md px-3 py-2 text-left text-sm hover:bg-surface-muted"
                      (click)="signOut()"
                    >
                      {{ 'shell.signOut' | t }}
                    </button>
                  </div>
                </details>
              </div>
            </div>
          </header>

          <main
            id="main"
            class="mx-auto w-full max-w-6xl flex-1 px-4 py-6 sm:px-6 sm:py-8 print:max-w-none print:p-0"
            tabindex="-1"
          >
            <router-outlet />
          </main>
          <ng-container [ngTemplateOutlet]="footer" />
        </div>
      </div>
    } @else {
      <header
        class="sticky top-0 z-30 border-b border-border bg-surface/90 backdrop-blur print:hidden"
      >
        <div class="mx-auto flex h-14 max-w-6xl items-center gap-3 px-4">
          <ng-container [ngTemplateOutlet]="brand" [ngTemplateOutletContext]="{ compact: false }" />
          <div class="ml-auto flex items-center gap-1 sm:gap-2">
            <label class="sr-only" for="lang">{{ 'shell.language' | t }}</label>
            <select
              id="lang"
              class="h-9 appearance-none rounded-md border border-transparent bg-transparent px-2 text-sm font-medium text-fg-muted hover:border-border"
              [value]="i18n.lang()"
              (change)="setLang($any($event.target).value)"
            >
              <option value="de" lang="de">DE</option>
              <option value="en" lang="en">EN</option>
            </select>
            <button
              type="button"
              class="inline-flex size-9 items-center justify-center rounded-md text-fg-muted hover:bg-surface-muted hover:text-fg"
              [attr.aria-label]="'shell.themeNow' | t: { theme: (themeLabel() | t) }"
              (click)="cycleTheme()"
            >
              <mmp-nav-icon [name]="themeIcon()" />
            </button>
            @if (auth.status() === 'anonymous') {
              <a
                routerLink="/anmelden"
                class="hidden h-9 items-center rounded-md px-3 text-sm font-medium text-primary min-[400px]:inline-flex"
                >{{ 'shell.signIn' | t }}</a
              >
              <a
                routerLink="/registrieren"
                class="inline-flex h-9 items-center rounded-md bg-primary px-3 text-sm font-medium whitespace-nowrap text-primary-fg hover:bg-primary-hover"
                >{{ 'shell.start' | t }}</a
              >
            }
          </div>
        </div>
      </header>
      <main
        id="main"
        class="mx-auto min-h-[70dvh] max-w-6xl px-4 py-6 sm:py-10 print:p-0"
        tabindex="-1"
      >
        <router-outlet />
      </main>
      <ng-container [ngTemplateOutlet]="footer" />
    }

    <ng-template #footer>
      <footer class="border-t border-border py-5 text-sm text-fg-muted print:hidden">
        <div class="mx-auto flex max-w-6xl flex-wrap gap-x-4 gap-y-1 px-4 sm:px-6">
          <span>{{ 'shell.footer' | t }}</span>
          <a routerLink="/datenschutz" class="underline">{{ 'title.privacy' | t }}</a>
          <a routerLink="/impressum" class="underline">{{ 'title.imprint' | t }}</a>
          <a routerLink="/barrierefreiheit" class="underline">{{ 'title.a11y' | t }}</a>
        </div>
      </footer>
    </ng-template>
    <mmp-toast-host />
  `,
  host: { class: 'block min-h-dvh bg-bg text-fg', '(document:click)': 'onDocumentClick($event)' },
})
export class Shell {
  protected readonly i18n = inject(I18n);
  protected readonly auth = inject(AuthService);
  protected readonly theme = inject(ThemeService);
  private readonly router = inject(Router);
  private readonly doc = inject(DOCUMENT);

  private readonly drawer = viewChild<ElementRef<HTMLDialogElement>>('drawer');
  private readonly profileMenu = viewChild<ElementRef<HTMLDetailsElement>>('profileMenu');

  protected readonly drawerOpen = signal(false);
  protected readonly collapsed = signal(
    this.doc.defaultView?.localStorage.getItem(SIDEBAR_KEY) === '1',
  );

  protected readonly nav = computed<NavItem[]>(() => [
    { path: '/', label: 'nav.overview', icon: 'home' },
    { path: '/ueben', label: 'title.practice', icon: 'practice' },
    { path: '/aufgaben', label: 'title.pool', icon: 'pool' },
    { path: '/simulation', label: 'title.simulation', icon: 'exam' },
    { path: '/fortschritt', label: 'title.progress', icon: 'progress' },
    { path: '/lernplan', label: 'title.plan', icon: 'plan' },
    ...(this.auth.can('content:review')
      ? [{ path: '/redaktion', label: 'title.editor', icon: 'editor' as const }]
      : []),
    ...(this.auth.can('users:manage')
      ? [{ path: '/admin', label: 'title.adminArea', icon: 'users' as const }]
      : []),
  ]);

  protected readonly themeIcon = computed(() => THEME_ICON[this.theme.preference()]);
  protected readonly themeLabel = computed(
    () =>
      `shell.theme${this.theme.preference()[0]!.toUpperCase()}${this.theme.preference().slice(1)}`,
  );
  protected readonly initials = computed(() => {
    const name = this.auth.me()?.name ?? '';
    const parts = name
      .replace(/\(.*?\)/g, '')
      .trim()
      .split(/\s+/)
      .filter(Boolean);
    return ((parts[0]?.[0] ?? '') + (parts[1]?.[0] ?? '')).toUpperCase() || '?';
  });

  constructor() {
    effect(() => {
      const el = this.drawer()?.nativeElement;
      if (!el) return;
      if (this.drawerOpen() && !el.open) {
        el.showModal();
        // Fokus auf die Schublade selbst – sonst landet er auf dem Logo (Fokusring in Safari)
        el.focus();
      }
      if (!this.drawerOpen() && el.open) el.close();
    });
    effect(() =>
      this.doc.defaultView?.localStorage.setItem(SIDEBAR_KEY, this.collapsed() ? '1' : '0'),
    );
    // Nach dem Navigieren Schublade und Profilmenü schließen
    this.router.events
      .pipe(
        filter((e) => e instanceof NavigationEnd),
        takeUntilDestroyed(),
      )
      .subscribe(() => {
        this.drawerOpen.set(false);
        this.closeProfile();
      });
  }

  protected toggleCollapsed(): void {
    this.collapsed.update((c) => !c);
  }

  protected onDrawerBackdrop(event: MouseEvent): void {
    if (event.target === this.drawer()?.nativeElement) this.drawerOpen.set(false);
  }

  protected onDocumentClick(event: MouseEvent): void {
    const menu = this.profileMenu()?.nativeElement;
    if (menu?.open && !menu.contains(event.target as Node)) this.closeProfile();
  }

  protected closeProfile(): void {
    this.profileMenu()?.nativeElement.removeAttribute('open');
  }

  protected setLang(lang: Lang): void {
    void this.i18n.use(lang);
  }

  protected cycleTheme(): void {
    const i = THEME_ORDER.indexOf(this.theme.preference());
    this.theme.set(THEME_ORDER[(i + 1) % THEME_ORDER.length]!);
  }

  protected async signOut(): Promise<void> {
    this.closeProfile();
    await this.auth.signOut();
    await this.router.navigateByUrl('/');
  }
}
