import { DOCUMENT } from '@angular/common';
import { Injectable, effect, inject, signal } from '@angular/core';

export type ThemePreference = 'system' | 'light' | 'dark';
const KEY = 'mmp-theme';

/** Hell/Dunkel/System. Gespeichert lokal (sofort beim Laden aktiv) und im Profil (geräteübergreifend). */
@Injectable({ providedIn: 'root' })
export class ThemeService {
  private readonly doc = inject(DOCUMENT);
  private readonly media = this.doc.defaultView?.matchMedia('(prefers-color-scheme: dark)');
  readonly preference = signal<ThemePreference>(
    (this.doc.defaultView?.localStorage.getItem(KEY) as ThemePreference | null) ?? 'system',
  );
  private readonly systemDark = signal(this.media?.matches ?? false);

  constructor() {
    this.media?.addEventListener('change', (e) => this.systemDark.set(e.matches));
    effect(() => {
      const pref = this.preference();
      const dark = pref === 'dark' || (pref === 'system' && this.systemDark());
      this.doc.documentElement.classList.toggle('dark', dark);
      this.doc.defaultView?.localStorage.setItem(KEY, pref);
    });
  }

  set(pref: ThemePreference): void {
    this.preference.set(pref);
  }
}
