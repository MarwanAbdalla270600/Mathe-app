import {
  DOCUMENT,
  Injectable,
  InjectionToken,
  Pipe,
  type PipeTransform,
  computed,
  inject,
  signal,
} from '@angular/core';

export type Lang = 'de' | 'en';
export const LANGS: readonly Lang[] = ['de', 'en'];

/** Verschachteltes Wörterbuch; Blätter sind Texte oder Pluralformen `{ one, other }`. */
export interface Dict {
  readonly [key: string]: string | Dict;
}

/** Platzhalter-Werte; `null`/`undefined` werden als leerer Text eingesetzt. */
export type TranslateParams = Readonly<Record<string, string | number | null | undefined>>;

/** Lädt das Wörterbuch einer Sprache (z. B. per dynamischem Import der JSON-Datei). */
export const I18N_LOADER = new InjectionToken<(lang: Lang) => Promise<Dict>>('I18N_LOADER');

const STORAGE_KEY = 'mmp.lang';

const lookup = (dict: Dict | undefined, key: string): string | Dict | undefined => {
  let node: string | Dict | undefined = dict;
  for (const part of key.split('.')) {
    if (node === undefined || typeof node === 'string') return undefined;
    node = node[part];
  }
  return node;
};

const interpolate = (text: string, params?: TranslateParams): string =>
  params
    ? text.replace(/\{(\w+)\}/g, (m, name: string) =>
        name in params ? String(params[name] ?? '') : m,
      )
    : text;

/** Reine Übersetzungsfunktion (ohne DI, testbar): Sprache → Deutsch → Schlüssel. */
export const translate = (
  dicts: Partial<Record<Lang, Dict>>,
  lang: Lang,
  key: string,
  params?: TranslateParams,
): string => {
  const node = lookup(dicts[lang], key) ?? lookup(dicts.de, key);
  if (node === undefined) return key;
  if (typeof node === 'string') return interpolate(node, params);
  // Pluralform: { zero?, one, other } nach params.count
  const count = Number(params?.['count'] ?? 0);
  const form =
    (count === 0 && typeof node['zero'] === 'string' && node['zero']) ||
    (count === 1 && typeof node['one'] === 'string' && node['one']) ||
    (typeof node['other'] === 'string' ? node['other'] : key);
  return interpolate(form, params);
};

/**
 * Übersetzungen mit Signals: `t()` liest die aktuelle Sprache, Templates aktualisieren sich beim
 * Umschalten von selbst. Fehlt ein Text in der gewählten Sprache, wird Deutsch verwendet, sonst
 * der Schlüssel selbst (fällt in Tests und im Review auf).
 */
@Injectable({ providedIn: 'root' })
export class I18n {
  private readonly loader = inject(I18N_LOADER, { optional: true });
  private readonly document = inject(DOCUMENT);
  private readonly dicts = signal<Partial<Record<Lang, Dict>>>({});
  readonly lang = signal<Lang>('de');
  /** Gebietsschema für Datums- und Zahlenformate */
  readonly locale = computed(() => (this.lang() === 'de' ? 'de-AT' : 'en-GB'));

  /** Gespeicherte Sprache, sonst Browsersprache (Deutsch, wenn nicht Englisch). */
  initialLang(): Lang {
    const stored = globalThis.localStorage?.getItem(STORAGE_KEY);
    if (stored === 'de' || stored === 'en') return stored;
    const nav = globalThis.navigator?.language ?? 'de';
    return nav.toLowerCase().startsWith('en') ? 'en' : 'de';
  }

  /** Wörterbücher direkt setzen (Tests, Storybook) */
  register(lang: Lang, dict: Dict): void {
    this.dicts.update((d) => ({ ...d, [lang]: dict }));
  }

  async use(lang: Lang): Promise<void> {
    const needed: Lang[] = lang === 'de' ? ['de'] : ['de', lang];
    for (const l of needed)
      if (!this.dicts()[l] && this.loader) this.register(l, await this.loader(l));
    this.lang.set(lang);
    globalThis.localStorage?.setItem(STORAGE_KEY, lang);
    this.document.documentElement.lang = lang === 'de' ? 'de-AT' : 'en';
  }

  t(key: string, params?: TranslateParams): string {
    return translate(this.dicts(), this.lang(), key, params);
  }

  /** Datum im Format der aktuellen Sprache */
  date(iso: string | Date, options: Intl.DateTimeFormatOptions = { dateStyle: 'medium' }): string {
    return new Date(iso).toLocaleString(this.locale(), options);
  }

  /** Zahl im Format der aktuellen Sprache */
  number(value: number, options?: Intl.NumberFormatOptions): string {
    return value.toLocaleString(this.locale(), options);
  }
}

/** `{{ 'nav.overview' | t }}` bzw. `{{ 'sim.tasks' | t: { count: 3 } }}` */
@Pipe({ name: 't', pure: false })
export class TranslatePipe implements PipeTransform {
  private readonly i18n = inject(I18n);
  transform(key: string, params?: TranslateParams): string {
    return this.i18n.t(key, params);
  }
}
