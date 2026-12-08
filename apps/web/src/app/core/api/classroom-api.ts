import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type {
  AssignmentDto,
  ClassDetailDto,
  ClassDto,
  CreateAssignment,
  CreateClass,
  StudentClassDto,
} from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

const base = '/api/v1/classroom';

@Injectable({ providedIn: 'root' })
export class ClassroomApi {
  private readonly http = inject(HttpClient);

  // Lehrkraft
  classes = () => firstValueFrom(this.http.get<ClassDto[]>(`${base}/classes`));
  create = (input: CreateClass) =>
    firstValueFrom(this.http.post<ClassDto>(`${base}/classes`, input));
  detail = (id: string) => firstValueFrom(this.http.get<ClassDetailDto>(`${base}/classes/${id}`));
  newCode = (id: string) =>
    firstValueFrom(this.http.post<ClassDto>(`${base}/classes/${id}/join-code`, {}));
  archive = (id: string) =>
    firstValueFrom(this.http.post<void>(`${base}/classes/${id}/archive`, {}));
  removeMember = (id: string, studentId: string) =>
    firstValueFrom(this.http.delete<void>(`${base}/classes/${id}/members/${studentId}`));
  assign = (id: string, input: CreateAssignment) =>
    firstValueFrom(this.http.post<AssignmentDto>(`${base}/classes/${id}/assignments`, input));
  unassign = (assignmentId: string) =>
    firstValueFrom(this.http.delete<void>(`${base}/assignments/${assignmentId}`));

  // Schüler:in
  mine = () => firstValueFrom(this.http.get<StudentClassDto[]>(`${base}/my-classes`));
  join = (code: string) =>
    firstValueFrom(this.http.post<StudentClassDto>(`${base}/my-classes`, { code }));
  leave = (id: string) => firstValueFrom(this.http.delete<void>(`${base}/my-classes/${id}`));
}
