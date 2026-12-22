import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type {
  DashboardDto,
  LearningPath,
  Recommendation,
  StudyPlan,
  TopicProgressDto,
  TutorAnswer,
  TutorRequest,
} from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class AnalyticsApi {
  private readonly http = inject(HttpClient);

  dashboard(): Promise<DashboardDto> {
    return firstValueFrom(this.http.get<DashboardDto>('/api/v1/analytics/dashboard'));
  }
  /** Fortschritt je Themengebiet (eigener Schultyp) */
  topics(): Promise<TopicProgressDto> {
    return firstValueFrom(this.http.get<TopicProgressDto>('/api/v1/analytics/topics'));
  }
  recommendations(): Promise<Recommendation[]> {
    return firstValueFrom(this.http.get<Recommendation[]>('/api/v1/coaching/recommendations'));
  }
  /** Lernpfad (ADR-0022): Stufe je Grundkompetenz und nächster Schritt */
  path(): Promise<LearningPath> {
    return firstValueFrom(this.http.get<LearningPath>('/api/v1/coaching/path'));
  }
  plan(): Promise<StudyPlan> {
    return firstValueFrom(this.http.get<StudyPlan>('/api/v1/coaching/plan'));
  }
  tutorEnabled(): Promise<boolean> {
    return firstValueFrom(this.http.get<{ enabled: boolean }>('/api/v1/coaching/tutor')).then(
      (r) => r.enabled,
    );
  }
  askTutor(req: TutorRequest): Promise<TutorAnswer> {
    return firstValueFrom(this.http.post<TutorAnswer>('/api/v1/coaching/tutor', req));
  }
}
