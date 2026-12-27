import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type { AdminUserDto, UpdateAdminUser } from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class AdminApi {
  private readonly http = inject(HttpClient);
  users = () => firstValueFrom(this.http.get<AdminUserDto[]>('/api/v1/admin/users'));
  update = (id: string, body: UpdateAdminUser) =>
    firstValueFrom(this.http.patch<AdminUserDto>(`/api/v1/admin/users/${id}`, body));
  remove = (id: string) => firstValueFrom(this.http.delete<void>(`/api/v1/admin/users/${id}`));
}
