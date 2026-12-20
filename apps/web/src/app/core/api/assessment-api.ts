import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type {
  AnswerInputDto,
  BlueprintDto,
  PrintExamDto,
  SimulationDto,
  SimulationSummaryDto,
} from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

export type SelfAssessment = 'correct' | 'partial' | 'incorrect';

@Injectable({ providedIn: 'root' })
export class AssessmentApi {
  private readonly http = inject(HttpClient);
  private readonly base = '/api/v1/assessment';

  blueprints(): Promise<BlueprintDto[]> {
    return firstValueFrom(this.http.get<BlueprintDto[]>(`${this.base}/blueprints`));
  }
  list(): Promise<SimulationSummaryDto[]> {
    return firstValueFrom(this.http.get<SimulationSummaryDto[]>(`${this.base}/simulations`));
  }
  start(
    blueprintId: string,
    custom?: { topics: string[]; counts: Record<string, number> },
  ): Promise<SimulationDto> {
    return firstValueFrom(
      this.http.post<SimulationDto>(`${this.base}/simulations`, { blueprintId, custom }),
    );
  }
  get(id: string): Promise<SimulationDto> {
    return firstValueFrom(this.http.get<SimulationDto>(`${this.base}/simulations/${id}`));
  }
  save(
    id: string,
    revision: number,
    answers: Record<string, AnswerInputDto>,
  ): Promise<{ revision: number }> {
    return firstValueFrom(
      this.http.put<{ revision: number }>(`${this.base}/simulations/${id}/answers`, {
        revision,
        answers,
      }),
    );
  }
  submit(id: string, answers: Record<string, AnswerInputDto>): Promise<SimulationDto> {
    return firstValueFrom(
      this.http.post<SimulationDto>(`${this.base}/simulations/${id}/submit`, { answers }),
    );
  }
  selfAssess(id: string, assessments: Record<string, SelfAssessment>): Promise<SimulationDto> {
    return firstValueFrom(
      this.http.post<SimulationDto>(`${this.base}/simulations/${id}/self-assessment`, {
        assessments,
      }),
    );
  }
  /** Eigene Klausur als Papierfassung (freie Antworten) samt Lösungsteil */
  print(
    blueprintId: string,
    topics: string[],
    counts: Record<string, number>,
  ): Promise<PrintExamDto> {
    return firstValueFrom(
      this.http.post<PrintExamDto>(`${this.base}/print`, { blueprintId, topics, counts }),
    );
  }
}
