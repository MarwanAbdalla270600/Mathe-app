import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Button, EmptyState, TranslatePipe } from '@mmp/ui';

@Component({
  selector: 'mmp-not-found-page',
  imports: [TranslatePipe, RouterLink, Button, EmptyState],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="sr-only">{{ 'title.notFound' | t }}</h1>
    <mmp-empty-state [heading]="'notFound.heading' | t" icon="?">
      {{ 'notFound.text' | t }}
      <a emptyActions routerLink="/" mmpButton>{{ 'notFound.home' | t }}</a>
    </mmp-empty-state>
  `,
})
export class NotFoundPage {}
