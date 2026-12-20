import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';
import { Router } from '@angular/router';
import type { Recommendation } from '@mmp/contracts';
import { Button, TranslatePipe } from '@mmp/ui';
import { PracticeApi } from '../../core/api/practice-api';

/** Farbmarke je Art der Empfehlung (statt Emojis) */
const TONE: Record<Recommendation['kind'], string> = {
  review: 'bg-success',
  weakness: 'bg-danger',
  next: 'bg-primary',
  simulation: 'bg-warning',
  start: 'bg-fg-muted',
};

/** Empfehlungen mit Begründung und direktem Einstieg. */
@Component({
  selector: 'mmp-recommendation-list',
  imports: [TranslatePipe, Button],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <ul class="divide-y divide-border">
      @for (r of items(); track $index) {
        <li class="flex items-center gap-3 py-3 first:pt-0 last:pb-0">
          <span
            aria-hidden="true"
            class="mt-0.5 size-2 shrink-0 self-start rounded-full"
            [class]="tone(r)"
          ></span>
          <div class="min-w-0 flex-1">
            <p class="text-xs font-medium tracking-wide text-fg-muted uppercase">
              {{ 'recs.kind.' + r.kind | t }}
            </p>
            <p class="font-medium">{{ r.title }}</p>
            <p class="text-sm text-fg-muted">{{ r.reason }}</p>
          </div>
          <button mmpButton size="sm" variant="secondary" (click)="go(r)">
            {{ 'recs.go' | t }}
          </button>
        </li>
      } @empty {
        <li class="text-sm text-fg-muted">
          {{ 'recs.empty' | t }}
        </li>
      }
    </ul>
  `,
})
export class RecommendationList {
  readonly items = input.required<readonly Recommendation[]>();
  private readonly router = inject(Router);
  private readonly practice = inject(PracticeApi);

  protected tone(r: Recommendation): string {
    return TONE[r.kind];
  }

  protected async go(r: Recommendation): Promise<void> {
    switch (r.action.type) {
      case 'simulation':
        await this.router.navigate(['/simulation']);
        return;
      case 'learn':
        await this.router.navigate(
          r.action.competence ? ['/lernen/kompetenz', r.action.competence] : ['/lernen'],
        );
        return;
      case 'review': {
        const s = await this.practice.start({ mode: 'review', count: 5 });
        await this.router.navigate(['/ueben/sitzung', s.id]);
        return;
      }
      case 'practice': {
        const s = await this.practice.start(
          r.action.competence
            ? { mode: 'competence', competence: r.action.competence, count: 5 }
            : { mode: 'mixed', count: 5 },
        );
        await this.router.navigate(['/ueben/sitzung', s.id]);
      }
    }
  }
}
