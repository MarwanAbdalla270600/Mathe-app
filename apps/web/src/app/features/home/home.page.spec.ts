import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { HomePage } from './home.page';

describe('HomePage', () => {
  it('zeigt alle vier AHS-Inhaltsbereiche', async () => {
    TestBed.configureTestingModule({ imports: [HomePage], providers: [provideRouter([])] });
    const fixture = TestBed.createComponent(HomePage);
    await fixture.whenStable();
    const text = (fixture.nativeElement as HTMLElement).textContent ?? '';
    for (const area of [
      'Algebra und Geometrie',
      'Funktionale Abhängigkeiten',
      'Analysis',
      'Wahrscheinlichkeit und Statistik',
    ]) {
      expect(text).toContain(area);
    }
  });
});
