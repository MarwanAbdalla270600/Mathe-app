import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { I18n } from '@mmp/ui';
import de from '../../../i18n/de.json';
import en from '../../../i18n/en.json';
import { HomePage } from './home.page';

async function render(lang: 'de' | 'en'): Promise<string> {
  TestBed.configureTestingModule({ imports: [HomePage], providers: [provideRouter([])] });
  const i18n = TestBed.inject(I18n);
  i18n.register('de', de);
  i18n.register('en', en);
  await i18n.use(lang);
  const fixture = TestBed.createComponent(HomePage);
  await fixture.whenStable();
  return (fixture.nativeElement as HTMLElement).textContent ?? '';
}

describe('HomePage', () => {
  it('zeigt alle vier AHS-Inhaltsbereiche', async () => {
    const text = await render('de');
    for (const area of [
      'Algebra und Geometrie',
      'Funktionale Abhängigkeiten',
      'Analysis',
      'Wahrscheinlichkeit und Statistik',
    ]) {
      expect(text).toContain(area);
    }
  });

  it('zeigt die Seite auf Englisch', async () => {
    const text = await render('en');
    expect(text).toContain('Probability and statistics');
    expect(text).not.toContain('Wahrscheinlichkeit und Statistik');
  });
});
