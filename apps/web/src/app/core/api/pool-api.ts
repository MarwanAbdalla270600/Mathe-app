import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type {
  AnswerInputDto,
  CheckResultDto,
  LearnerTaskDto,
  TaskPoolEntryDto,
  TaskSolutionDto,
} from '@mmp/contracts';
import { firstValueFrom, shareReplay, type Observable } from 'rxjs';

/** Aufgabenpool: alle Aufgaben durchsuchen, Varianten neu würfeln, Lösungen ein- und ausblenden. */
@Injectable({ providedIn: 'root' })
export class PoolApi {
  private readonly http = inject(HttpClient);
  private readonly base = '/api/v1/content';
  private pool$: Observable<TaskPoolEntryDto[]> | null = null;

  /** Die Liste ändert sich nur mit neuen Inhalten → pro Sitzung einmal laden. */
  pool(): Promise<TaskPoolEntryDto[]> {
    this.pool$ ??= this.http.get<TaskPoolEntryDto[]>(`${this.base}/pool`).pipe(shareReplay(1));
    return firstValueFrom(this.pool$);
  }

  task(id: string, variant?: number): Promise<LearnerTaskDto> {
    const params: Record<string, string> =
      variant === undefined ? {} : { variant: String(variant) };
    return firstValueFrom(this.http.get<LearnerTaskDto>(`${this.base}/tasks/${id}`, { params }));
  }

  solutions(id: string, variant: number): Promise<TaskSolutionDto> {
    return firstValueFrom(
      this.http.get<TaskSolutionDto>(`${this.base}/tasks/${id}/solutions`, {
        params: { variant: String(variant) },
      }),
    );
  }

  check(
    id: string,
    body: { variant: number; subtaskId: string; response: AnswerInputDto },
  ): Promise<CheckResultDto> {
    return firstValueFrom(this.http.post<CheckResultDto>(`${this.base}/tasks/${id}/check`, body));
  }
}
