import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type {
  AnswerResultDto,
  PracticeSessionDto,
  SessionSummaryDto,
  StartSession,
  SubmitAnswer,
  SyncResultDto,
  TaskSummaryDto,
} from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class PracticeApi {
  private readonly http = inject(HttpClient);

  listTasks(
    filter: { competence?: string; area?: string; format?: string } = {},
  ): Promise<TaskSummaryDto[]> {
    const params = Object.fromEntries(Object.entries(filter).filter(([, v]) => v)) as Record<
      string,
      string
    >;
    return firstValueFrom(this.http.get<TaskSummaryDto[]>('/api/v1/content/tasks', { params }));
  }

  start(input: Partial<StartSession>): Promise<PracticeSessionDto> {
    return firstValueFrom(this.http.post<PracticeSessionDto>('/api/v1/practice/sessions', input));
  }

  session(id: string): Promise<PracticeSessionDto> {
    return firstValueFrom(this.http.get<PracticeSessionDto>(`/api/v1/practice/sessions/${id}`));
  }

  complete(id: string): Promise<SessionSummaryDto> {
    return firstValueFrom(
      this.http.post<SessionSummaryDto>(`/api/v1/practice/sessions/${id}/complete`, {}),
    );
  }

  answer(input: SubmitAnswer): Promise<AnswerResultDto> {
    return firstValueFrom(this.http.post<AnswerResultDto>('/api/v1/practice/answers', input));
  }

  sync(answers: SubmitAnswer[]): Promise<SyncResultDto> {
    return firstValueFrom(
      this.http.post<SyncResultDto>('/api/v1/practice/answers/sync', { answers }),
    );
  }
}
