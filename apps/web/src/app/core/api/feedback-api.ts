import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type { CreateFeedback, FeedbackDto, FeedbackStatus } from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class FeedbackApi {
  private readonly http = inject(HttpClient);
  submit = (body: CreateFeedback) => firstValueFrom(this.http.post<void>('/api/v1/feedback', body));
  list = () => firstValueFrom(this.http.get<FeedbackDto[]>('/api/v1/admin/feedback'));
  setStatus = (id: string, status: FeedbackStatus) =>
    firstValueFrom(this.http.patch<void>(`/api/v1/admin/feedback/${id}`, { status }));
  remove = (id: string) => firstValueFrom(this.http.delete<void>(`/api/v1/admin/feedback/${id}`));
}
