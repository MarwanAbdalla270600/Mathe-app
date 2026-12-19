import {
  Injectable,
  inject,
  provideAppInitializer,
  type EnvironmentProviders,
  type Provider,
} from '@angular/core';
import { Title } from '@angular/platform-browser';
import { type RouterStateSnapshot, TitleStrategy } from '@angular/router';
import { type Dict, I18N_LOADER, I18n, type Lang } from '@mmp/ui';
import { effect } from '@angular/core';

/** Wörterbücher als eigene Chunks: Deutsch ist Standard, Englisch wird erst bei Bedarf geladen. */
const loadDict = async (lang: Lang): Promise<Dict> =>
  lang === 'en'
    ? ((await import('../../../i18n/en.json')).default as Dict)
    : ((await import('../../../i18n/de.json')).default as Dict);

/** Routentitel sind Übersetzungsschlüssel; wechselt die Sprache, wird der Titel neu gesetzt. */
@Injectable({ providedIn: 'root' })
export class TranslatedTitleStrategy extends TitleStrategy {
  private readonly title = inject(Title);
  private readonly i18n = inject(I18n);
  private key: string | undefined;

  constructor() {
    super();
    effect(() => this.apply(this.i18n.lang()));
  }

  override updateTitle(snapshot: RouterStateSnapshot): void {
    this.key = this.buildTitle(snapshot);
    this.apply(this.i18n.lang());
  }

  private apply(_lang: Lang): void {
    const app = 'MatheMaturaPilot';
    if (!this.key) return this.title.setTitle(app);
    const text = this.i18n.t(this.key);
    this.title.setTitle(text === app ? app : `${text} · ${app}`);
  }
}

export const provideI18n = (): (Provider | EnvironmentProviders)[] => [
  { provide: I18N_LOADER, useValue: loadDict },
  { provide: TitleStrategy, useExisting: TranslatedTitleStrategy },
  provideAppInitializer(() => {
    const i18n = inject(I18n);
    return i18n.use(i18n.initialLang());
  }),
];
