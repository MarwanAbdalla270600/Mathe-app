import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type { CatalogDto, TheoryDto } from '@mmp/contracts';
import { firstValueFrom, shareReplay } from 'rxjs';
import type { Observable } from 'rxjs';

export type ExamCode = 'AHS_MATHEMATIK' | 'BHS_ANGEWANDTE_MATHEMATIK';

/** Kompetenzkataloge ändern sich selten → pro Sitzung einmal laden. */
@Injectable({ providedIn: 'root' })
export class CurriculumApi {
  private readonly http = inject(HttpClient);
  private readonly cache = new Map<ExamCode, Observable<CatalogDto>>();
  private readonly theoryCache = new Map<string, Observable<TheoryDto>>();

  catalog(exam: ExamCode): Promise<CatalogDto> {
    let obs = this.cache.get(exam);
    if (!obs) {
      obs = this.http.get<CatalogDto>(`/api/v1/curriculum/catalogs/${exam}`).pipe(shareReplay(1));
      this.cache.set(exam, obs);
    }
    return firstValueFrom(obs);
  }

  /** Lernmodul (Theorie, Musterbeispiele, typische Fehler) zu einem Kapitel wie „AG 2“ */
  theory(exam: ExamCode, chapter: string): Promise<TheoryDto> {
    const key = `${exam}/${chapter}`;
    let obs = this.theoryCache.get(key);
    if (!obs) {
      obs = this.http
        .get<TheoryDto>(`/api/v1/curriculum/catalogs/${exam}/theory/${encodeURIComponent(chapter)}`)
        .pipe(shareReplay(1));
      this.theoryCache.set(key, obs);
    }
    return firstValueFrom(obs);
  }
}

/** Prüfung einer Grundkompetenz aus ihrem Code: AG/FA/AN/WS gehören zur AHS, sonst BHS. */
export const examOfCompetence = (code: string): ExamCode =>
  ['AG', 'FA', 'AN', 'WS'].includes(code.split(' ')[0] ?? '')
    ? 'AHS_MATHEMATIK'
    : 'BHS_ANGEWANDTE_MATHEMATIK';
