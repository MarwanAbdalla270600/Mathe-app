import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Button, Card } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';

/** Wird in Schritt 7 zum vollständigen Dashboard ausgebaut. */
@Component({
  selector: 'mmp-dashboard-page',
  imports: [RouterLink, Button, Card],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">Servus, {{ auth.me()?.name }}!</h1>
    <mmp-card class="mt-6" heading="Los geht's">
      <a routerLink="/lernen" mmpButton>Themen ansehen</a>
    </mmp-card>
  `,
})
export class DashboardPage {
  protected readonly auth = inject(AuthService);
}
