import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Button, EmptyState } from '@mmp/ui';

@Component({
  selector: 'mmp-not-found-page',
  imports: [RouterLink, Button, EmptyState],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="sr-only">Seite nicht gefunden</h1>
    <mmp-empty-state heading="Diese Seite gibt es nicht" icon="?">
      Vielleicht hat sich ein Tippfehler eingeschlichen – wie ein Vorzeichenfehler.
      <a emptyActions routerLink="/" mmpButton>Zur Startseite</a>
    </mmp-empty-state>
  `,
})
export class NotFoundPage {}
