import { httpResource } from '@angular/common/http';
import { Injectable } from '@angular/core';
import type { HealthResponse } from '@mmp/contracts';

/** Zugriff auf System-Endpunkte der API; Typen kommen direkt aus @mmp/contracts. */
@Injectable({ providedIn: 'root' })
export class SystemApi {
  readiness() {
    return httpResource<HealthResponse>(() => '/health/ready');
  }
}
