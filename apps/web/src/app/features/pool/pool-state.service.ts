import { Injectable, signal } from '@angular/core';
import type { Params } from '@angular/router';

/** Merkt sich die zuletzt gefilterte Liste: Blättern in der Detailansicht und „Zurück zur Liste“. */
@Injectable({ providedIn: 'root' })
export class PoolStateService {
  readonly ids = signal<readonly string[]>([]);
  readonly queryParams = signal<Params>({});
}
