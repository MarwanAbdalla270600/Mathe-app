import { HttpErrorResponse } from '@angular/common/http';
import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  input,
  resource,
  signal,
} from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import type { StartSession } from '@mmp/contracts';
import { maturaExamFor, isSchoolType } from '@mmp/domain';
import { Button, Card, I18n, Skeleton, TranslatePipe } from '@mmp/ui';
import { PoolApi } from '../../core/api/pool-api';
import { PracticeApi } from '../../core/api/practice-api';
import { AuthService } from '../../core/auth/auth.service';
import { normalize } from '../pool/pool-filter';
import { urlState } from '../../shared/url/url-state';

type FormatChoice = '' | 'AHS_TYP_1' | 'AHS_TYP_2' | 'BHS_TEIL_A' | 'BHS_TEIL_B';

/**
 * Einstieg ins Üben: zufällige Aufgaben aus allen Themen oder aus einem bzw. mehreren gewählten
 * Themengebieten. Es kommen nur Aufgaben, die zur eigenen Matura passen (Schultyp im Profil).
 */
@Component({
  selector: 'mmp-practice-start-page',
  imports: [TranslatePipe, Button, Card, Skeleton, RouterLink],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'title.practice' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">{{ 'practice.lead' | t }}</p>
    @if (schoolType(); as st) {
      <p class="mt-1 text-sm text-fg-muted">
        {{ 'pool.forSchoolType' | t: { type: ('schoolType.' + st | t) } }}
        <a routerLink="/profil" class="text-primary underline">{{ 'pool.changeSchoolType' | t }}</a>
      </p>
    }

    <div class="mt-6 flex flex-wrap gap-x-8 gap-y-4">
      <fieldset>
        <legend class="text-sm font-medium">{{ 'practice.count' | t }}</legend>
        <div class="mt-2 flex gap-2">
          @for (n of counts; track n) {
            <button
              type="button"
              class="rounded-full border px-3 py-1 text-sm"
              [class]="chip(count() === n)"
              [attr.aria-pressed]="count() === n"
              (click)="count.set(n)"
            >
              {{ n }}
            </button>
          }
        </div>
      </fieldset>
      <fieldset>
        <legend class="text-sm font-medium">{{ 'practice.format' | t }}</legend>
        <div class="mt-2 flex flex-wrap gap-2">
          @for (f of formats(); track f) {
            <button
              type="button"
              class="rounded-full border px-3 py-1 text-sm"
              [class]="chip(format() === f)"
              [attr.aria-pressed]="format() === f"
              (click)="format.set(f)"
            >
              {{ (f ? 'pool.format.' + f : 'practice.formatAll') | t }}
            </button>
          }
        </div>
      </fieldset>
    </div>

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

    <section
      class="mt-6 flex flex-col gap-4 rounded-xl border border-primary/30 bg-primary-soft/40 p-5 sm:flex-row sm:items-center"
      aria-labelledby="random-h"
    >
      <div class="flex-1">
        <h2 id="random-h" class="text-lg font-semibold">{{ 'practice.random' | t }}</h2>
        <p class="mt-1 text-sm text-fg-muted">
          {{ 'practice.randomText' | t: { n: totalTasks() } }}
        </p>
      </div>
      <button mmpButton [loading]="busy()" (click)="start({ mode: 'mixed' })">
        {{ 'practice.randomGo' | t }}
      </button>
    </section>

    <section class="mt-8" aria-labelledby="topics-h">
      <div class="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h2 id="topics-h" class="text-lg font-semibold">{{ 'practice.topics' | t }}</h2>
          <p class="mt-1 text-sm text-fg-muted">{{ 'practice.topicsText' | t }}</p>
        </div>
        <input
          type="search"
          class="w-full rounded-md border border-border bg-surface px-3 py-1.5 text-sm sm:w-64"
          [placeholder]="'practice.topicSearch' | t"
          [attr.aria-label]="'practice.topicSearch' | t"
          [value]="query()"
          (input)="query.set($any($event.target).value)"
        />
      </div>

      @if (pool.value()) {
        <div
          class="mt-4 flex flex-wrap gap-2"
          role="group"
          [attr.aria-label]="'practice.topics' | t"
        >
          @for (tp of shownTopics(); track tp.name) {
            <button
              type="button"
              class="rounded-full border px-3 py-1.5 text-sm transition"
              [class]="chip(selected().has(tp.name))"
              [attr.aria-pressed]="selected().has(tp.name)"
              (click)="toggle(tp.name)"
            >
              {{ tp.name }} <span class="text-xs opacity-70">{{ tp.count }}</span>
            </button>
          } @empty {
            <p class="text-sm text-fg-muted">{{ 'practice.noTopicMatch' | t }}</p>
          }
        </div>
      } @else {
        <mmp-skeleton class="mt-4" height="8rem" />
      }

      <div
        class="sticky bottom-0 mt-4 flex flex-wrap items-center gap-3 border-t border-border bg-bg/95 py-3 backdrop-blur"
      >
        <button
          mmpButton
          [disabled]="selected().size === 0"
          [loading]="busy()"
          (click)="start({ mode: 'mixed', topics: [...selected()] })"
        >
          {{
            selected().size === 0
              ? ('practice.pickTopics' | t)
              : ('practice.startTopics' | t: { n: selected().size, tasks: selectedTasks() })
          }}
        </button>
        @if (selected().size) {
          <button mmpButton variant="ghost" (click)="picked.set(empty)">
            {{ 'practice.clearTopics' | t }}
          </button>
        }
      </div>
    </section>
  `,
})
export class PracticeStartPage {
  protected readonly i18n = inject(I18n);
  /** Query-Parameter `?kompetenz=AG 2.1` (Component Input Binding) */
  readonly kompetenz = input<string>();
  /** Query-Parameter `?thema=Kurvendiskussion` wählt ein Thema vor */
  readonly thema = input<string>();

  private readonly api = inject(PracticeApi);
  private readonly poolApi = inject(PoolApi);
  private readonly router = inject(Router);
  private readonly auth = inject(AuthService);

  protected readonly counts = [3, 5, 10, 20] as const;
  protected readonly count = signal<number>(5);
  protected readonly format = signal<FormatChoice>('');
  protected readonly query = urlState('q', '');
  protected readonly empty: ReadonlySet<string> = new Set();
  protected readonly picked = signal<ReadonlySet<string> | null>(null);
  protected readonly selected = computed<ReadonlySet<string>>(
    () => this.picked() ?? (this.thema() ? new Set([this.thema()!]) : this.empty),
  );
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);

  /** Aufgaben des eigenen Schultyps (der Server filtert nach Profil) */
  protected readonly pool = resource({ loader: () => this.poolApi.pool() });

  protected readonly schoolType = computed(() => this.auth.me()?.profile.schoolType ?? null);
  protected readonly formats = computed<FormatChoice[]>(() => {
    const st = this.schoolType();
    return st && isSchoolType(st) && maturaExamFor(st) === 'BHS_ANGEWANDTE_MATHEMATIK'
      ? ['', 'BHS_TEIL_A', 'BHS_TEIL_B']
      : ['', 'AHS_TYP_1', 'AHS_TYP_2'];
  });

  private readonly entries = computed(() => {
    const f = this.format();
    return (this.pool.value() ?? []).filter((e) => !f || e.format === f);
  });
  protected readonly totalTasks = computed(() => this.entries().length);
  protected readonly topics = computed(() => {
    const counts = new Map<string, number>();
    for (const e of this.entries())
      for (const t of e.topics) counts.set(t, (counts.get(t) ?? 0) + 1);
    return [...counts]
      .map(([name, count]) => ({ name, count }))
      .sort((a, b) => a.name.localeCompare(b.name, 'de'));
  });
  protected readonly shownTopics = computed(() => {
    const q = normalize(this.query().trim());
    const sel = this.selected();
    return this.topics().filter((t) => !q || sel.has(t.name) || normalize(t.name).includes(q));
  });
  protected readonly selectedTasks = computed(() => {
    const sel = this.selected();
    return this.entries().filter((e) => e.topics.some((t) => sel.has(t))).length;
  });

  protected chip(active: boolean): string {
    return active
      ? 'border-primary bg-primary text-primary-fg'
      : 'border-border bg-surface text-fg hover:border-primary';
  }

  protected toggle(topic: string): void {
    const next = new Set(this.selected());
    if (next.has(topic)) next.delete(topic);
    else next.add(topic);
    this.picked.set(next);
  }

  protected async start(input: Partial<StartSession>): Promise<void> {
    this.busy.set(true);
    this.error.set(null);
    try {
      const format = this.format() || undefined;
      const session = await this.api.start({ ...input, format, count: this.count() });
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
