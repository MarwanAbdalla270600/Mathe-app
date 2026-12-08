import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import type { EngagementDto } from '@mmp/contracts';
import { firstValueFrom } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class EngagementApi {
  private readonly http = inject(HttpClient);
  overview = () => firstValueFrom(this.http.get<EngagementDto>('/api/v1/engagement'));
}
