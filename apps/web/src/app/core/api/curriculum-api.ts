import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type { CatalogDto } from '@mmp/contracts';
import { firstValueFrom, shareReplay } from 'rxjs';
import type { Observable } from 'rxjs';

export type ExamCode = 'AHS_MATHEMATIK' | 'BHS_ANGEWANDTE_MATHEMATIK' | 'SEK1';

/** Kompetenzkataloge ändern sich selten → pro Sitzung einmal laden. */
@Injectable({ providedIn: 'root' })
export class CurriculumApi {
  private readonly http = inject(HttpClient);
  private readonly cache = new Map<ExamCode, Observable<CatalogDto>>();

  catalog(exam: ExamCode): Promise<CatalogDto> {
    let obs = this.cache.get(exam);
    if (!obs) {
      obs = this.http.get<CatalogDto>(`/api/v1/curriculum/catalogs/${exam}`).pipe(shareReplay(1));
      this.cache.set(exam, obs);
    }
    return firstValueFrom(obs);
  }
}
