import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type { EditorTaskDetail, EditorTaskSummary } from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class EditorApi {
  private readonly http = inject(HttpClient);
  tasks = () => firstValueFrom(this.http.get<EditorTaskSummary[]>('/api/v1/editor/tasks'));
  task = (id: string, variant?: number) =>
    firstValueFrom(
      this.http.get<EditorTaskDetail>(`/api/v1/editor/tasks/${id}`, {
        params: variant === undefined ? {} : { variant },
      }),
    );
}
