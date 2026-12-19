import { HttpErrorResponse } from '@angular/common/http';
import { ChangeDetectionStrategy, Component, computed, inject, input, signal } from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import type { StartSession } from '@mmp/contracts';
import { AHS_CONTENT_AREAS, BHS_A_AREAS, bhsClusterOf, maturaExamFor } from '@mmp/domain';
import { AreaBadge, Button, Card, I18n, TranslatePipe } from '@mmp/ui';
import { PracticeApi } from '../../core/api/practice-api';
import { AuthService } from '../../core/auth/auth.service';
import { areaOf } from './area';

interface AreaChoice {
  readonly code: string;
  readonly name: string;
}

/** Einstieg ins Üben: gezielt (Kompetenz), nach Inhaltsbereich, gemischt oder im Typ-2-Format. */
@Component({
  selector: 'mmp-practice-start-page',
  imports: [TranslatePipe, AreaBadge, Button, Card, RouterLink],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'title.practice' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      {{ 'practice.lead' | t }}
    </p>

    <fieldset class="mt-6">
      <legend class="font-medium">{{ 'practice.count' | t }}</legend>
      <div class="mt-2 flex gap-2">
        @for (n of counts; track n) {
          <button
            type="button"
            class="rounded-full border px-3 py-1 text-sm"
            [class]="
              count() === n
                ? 'border-primary bg-primary-soft text-primary'
                : 'border-border text-fg-muted'
            "
            [attr.aria-pressed]="count() === n"
            (click)="count.set(n)"
          >
            {{ n }}
          </button>
        }
      </div>
    </fieldset>

    @if (error()) {
      <p class="mt-4 text-danger" role="alert">{{ error()! | t }}</p>
    }

    @if (kompetenz()) {
      <mmp-card class="mt-6" [heading]="'practice.targeted' | t: { code: kompetenz() }">
        <p class="text-fg-muted">{{ 'practice.targetedText' | t }}</p>
        <button
          mmpButton
          class="mt-3"
          [loading]="busy()"
          (click)="start({ mode: 'competence', competence: kompetenz() })"
        >
          {{ 'practice.go' | t }}
        </button>
      </mmp-card>
    }

    <h2 class="mt-8 text-xl font-semibold">{{ 'practice.byArea' | t }}</h2>
    <div class="mt-3 grid gap-3 sm:grid-cols-2">
      @for (a of areas(); track a.code) {
        <button
          type="button"
          class="flex items-center gap-3 rounded-xl border border-border bg-surface p-4 text-left shadow-[var(--shadow-card)] hover:border-primary"
          [disabled]="busy()"
          (click)="start({ mode: 'area', area: a.code })"
        >
          <mmp-area-badge [code]="areaOf(a.code)" [text]="a.code" />
          <span class="font-medium">{{ a.name }}</span>
        </button>
      }
    </div>

    <h2 class="mt-8 text-xl font-semibold">{{ 'practice.more' | t }}</h2>
    <div class="mt-3 flex flex-wrap gap-3">
      <button mmpButton variant="secondary" [loading]="busy()" (click)="start({ mode: 'mixed' })">
        {{ 'practice.mixed' | t }}
      </button>
      @if (isAhs()) {
        <button
          mmpButton
          variant="secondary"
          [loading]="busy()"
          (click)="start({ mode: 'mixed', format: 'AHS_TYP_2' })"
        >
          {{ 'practice.typ2' | t }}
        </button>
      }
      <a mmpButton variant="ghost" routerLink="/lernen">{{ 'practice.chooseCompetence' | t }}</a>
    </div>
  `,
})
export class PracticeStartPage {
  protected readonly i18n = inject(I18n);
  /** Query-Parameter `?kompetenz=AG 2.1` (Component Input Binding) */
  readonly kompetenz = input<string>();

  private readonly api = inject(PracticeApi);
  private readonly router = inject(Router);
  private readonly auth = inject(AuthService);

  protected readonly counts = [3, 5, 10] as const;
  protected readonly count = signal<number>(5);
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly areaOf = areaOf;

  private readonly exam = computed(() => {
    const p = this.auth.me()?.profile;
    return p?.schoolType ? maturaExamFor(p.schoolType) : 'AHS_MATHEMATIK';
  });
  protected readonly areas = computed<readonly AreaChoice[]>(() => {
    const t = (key: string, params?: Record<string, string>) => this.i18n.t(key, params);
    if (this.exam() !== 'BHS_ANGEWANDTE_MATHEMATIK') {
      return AHS_CONTENT_AREAS.map((code) => ({ code, name: t(`area.${code}`) }));
    }
    const p = this.auth.me()?.profile;
    const cluster = bhsClusterOf(p?.schoolType ?? null) ?? 'HTL';
    return [
      ...BHS_A_AREAS.map((code) => ({
        code,
        name: t('practice.partA', { name: t(`area.${code}`) }),
      })),
      { code: `B-${cluster}`, name: t('practice.partB', { cluster }) },
    ];
  });
  protected readonly isAhs = computed(() => this.exam() === 'AHS_MATHEMATIK');

  protected async start(input: Partial<StartSession>): Promise<void> {
    this.busy.set(true);
    this.error.set(null);
    try {
      const session = await this.api.start({ ...input, count: this.count() });
      await this.router.navigate(['/ueben/sitzung', session.id]);
    } catch (e) {
      this.error.set(
        e instanceof HttpErrorResponse && e.status === 404
          ? (e.error?.title ?? 'practice.noTasks')
          : 'practice.startError',
      );
    } finally {
      this.busy.set(false);
    }
  }
}
