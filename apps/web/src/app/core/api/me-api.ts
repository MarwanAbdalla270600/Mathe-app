import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type { DeleteAccount, Me, UpdateProfile } from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class MeApi {
  private readonly http = inject(HttpClient);

  load = () => firstValueFrom(this.http.get<Me>('/api/v1/me'));
  updateProfile = (input: UpdateProfile) =>
    firstValueFrom(this.http.patch<Me>('/api/v1/me/profile', input));
  requestGuardianConsent = (guardianEmail: string) =>
    firstValueFrom(this.http.post<void>('/api/v1/me/guardian-consent', { guardianEmail }));
  confirmGuardianConsent = (token: string) =>
    firstValueFrom(
      this.http.post<{ childName: string }>('/api/v1/guardian-consent/confirm', { token }),
    );
  providers = () => firstValueFrom(this.http.get<string[]>('/api/v1/auth/providers'));
  exportData = () => firstValueFrom(this.http.get('/api/v1/me/export', { responseType: 'blob' }));
  deleteAccount = (input: DeleteAccount) =>
    firstValueFrom(this.http.post<void>('/api/v1/me/delete', input));
}
