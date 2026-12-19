import { inject, provideAppInitializer } from '@angular/core';
import { applicationConfig, type Preview } from '@storybook/angular';
import { type Dict, I18n, I18N_LOADER, type Lang } from '../src/lib/i18n/i18n';

// Wörterbücher der Web-App (enthalten auch die ui.*-Texte der Bibliothek)
const loadDict = async (lang: Lang): Promise<Dict> =>
  lang === 'en'
    ? (await import('../../../apps/web/src/i18n/en.json')).default
    : (await import('../../../apps/web/src/i18n/de.json')).default;
let storyLang: Lang = 'de';

const preview: Preview = {
  parameters: {
    controls: { expanded: true },
    a11y: { test: 'error' },
    backgrounds: { disable: true },
  },
  globalTypes: {
    theme: {
      description: 'Farbschema',
      toolbar: {
        title: 'Modus',
        icon: 'mirror',
        items: [
          { value: 'light', title: 'Hell' },
          { value: 'dark', title: 'Dunkel' },
        ],
      },
    },
    lang: {
      description: 'Sprache',
      toolbar: {
        title: 'Sprache',
        icon: 'globe',
        items: [
          { value: 'de', title: 'Deutsch' },
          { value: 'en', title: 'English' },
        ],
      },
    },
  },
  initialGlobals: { theme: 'light', lang: 'de' },
  decorators: [
    applicationConfig({
      providers: [
        { provide: I18N_LOADER, useValue: loadDict },
        provideAppInitializer(() => inject(I18n).use(storyLang)),
      ],
    }),
    (story, context) => {
      document.documentElement.classList.toggle('dark', context.globals['theme'] === 'dark');
      storyLang = context.globals['lang'] === 'en' ? 'en' : 'de';
      return story();
    },
  ],
};
export default preview;
