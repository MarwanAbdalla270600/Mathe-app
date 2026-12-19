import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import { RouterLink } from '@angular/router';
import { maturaExamFor } from '@mmp/domain';
import { AreaBadge, type AreaCode, Badge, Card, Skeleton, TranslatePipe } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AnalyticsApi } from '../../core/api/analytics-api';
import { CurriculumApi, type ExamCode } from '../../core/api/curriculum-api';

/** Themenübersicht nach Lehrplan: Inhaltsbereich → Kapitel → Grundkompetenz, mit Lernpfad-Stufe. */
@Component({
  selector: 'mmp-learn-page',
  imports: [TranslatePipe, RouterLink, AreaBadge, Badge, Card, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'learn.heading' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      {{ 'learn.lead' | t }}
    </p>

    <div class="mt-5 flex flex-wrap gap-2" role="group" [attr.aria-label]="'learn.catalog' | t">
      @for (e of exams; track e.code) {
        <button
          type="button"
          class="rounded-full border px-3 py-1 text-sm"
          [class]="
            exam() === e.code
              ? 'border-primary bg-primary-soft text-primary'
              : 'border-border text-fg-muted'
          "
          [attr.aria-pressed]="exam() === e.code"
          (click)="exam.set(e.code)"
        >
          {{ e.label | t }}
        </button>
      }
    </div>
    <label class="mt-4 flex max-w-md items-center gap-2">
      <span class="sr-only">{{ 'learn.search' | t }}</span>
      <input
        type="search"
        [placeholder]="'learn.searchPlaceholder' | t"
        class="w-full rounded-md border border-border-strong bg-surface px-3 py-2"
        [value]="query()"
        (input)="query.set($any($event.target).value)"
      />
    </label>

    @if (catalog.isLoading()) {
      <div class="mt-6 grid gap-3" aria-busy="true">
        <mmp-skeleton height="6rem" /><mmp-skeleton height="6rem" />
      </div>
    } @else if (catalog.error()) {
      <p class="mt-6 text-danger" role="alert">{{ 'learn.error' | t }}</p>
    } @else {
      @for (area of filtered(); track area.code) {
        <section class="mt-8" [attr.aria-labelledby]="'area-' + area.code">
          <h2 [id]="'area-' + area.code" class="flex items-center gap-2 text-xl font-semibold">
            <mmp-area-badge [code]="areaCode(area.code)" [text]="area.code" /> {{ area.name }}
          </h2>
          <div class="mt-3 grid gap-4 md:grid-cols-2">
            @for (chapter of area.chapters; track chapter.code) {
              <mmp-card [heading]="chapter.code + ' · ' + chapter.title" [level]="3">
                <ul class="divide-y divide-border">
                  @for (c of chapter.competences; track c.code) {
                    <li class="flex items-start gap-3 py-2">
                      <mmp-badge class="mt-0.5 shrink-0">{{ c.code }}</mmp-badge>
                      <span class="flex-1 text-sm">
                        {{ c.description }}
                        @if (stages().get(c.code); as st) {
                          <span class="mt-1 flex flex-wrap gap-1">
                            <mmp-badge [tone]="st.stage === 'sicher' ? 'success' : 'primary'">{{
                              'stage.' + st.stage | t
                            }}</mmp-badge>
                            @if (st.locked) {
                              <mmp-badge tone="warning">{{ 'learn.locked' | t }}</mmp-badge>
                            }
                          </span>
                        }
                      </span>
                      <a
                        [routerLink]="['/lernen/kompetenz', c.code]"
                        class="shrink-0 text-sm font-medium text-primary underline"
                        [attr.aria-label]="'learn.learnAria' | t: { code: c.code }"
                        >{{ 'learn.learnLink' | t }}</a
                      >
                      <a
                        [routerLink]="['/ueben']"
                        [queryParams]="{ kompetenz: c.code }"
                        class="shrink-0 text-sm font-medium text-primary underline"
                        [attr.aria-label]="'learn.practiceAria' | t: { code: c.code }"
                        >{{ 'title.practice' | t }}</a
                      >
                    </li>
                  }
                </ul>
              </mmp-card>
            }
          </div>
        </section>
      } @empty {
        <p class="mt-6 text-fg-muted">{{ 'learn.none' | t }}</p>
      }
    }
  `,
})
export class LearnPage {
  private readonly api = inject(CurriculumApi);
  private readonly auth = inject(AuthService);
  private readonly analytics = inject(AnalyticsApi);
  protected readonly exams: { code: ExamCode; label: string }[] = [
    { code: 'AHS_MATHEMATIK', label: 'exam.AHS_MATHEMATIK' },
    { code: 'BHS_ANGEWANDTE_MATHEMATIK', label: 'exam.BHS_ANGEWANDTE_MATHEMATIK' },
  ];
  private readonly profileType = this.auth.me()?.profile.schoolType;
  protected readonly exam = signal<ExamCode>(
    this.profileType ? maturaExamFor(this.profileType) : 'AHS_MATHEMATIK',
  );
  protected readonly query = signal('');
  protected readonly catalog = resource({
    params: () => this.exam(),
    loader: ({ params }) => this.api.catalog(params),
  });

  /** Lernpfad-Stufen der eigenen Prüfung (nur für Schüler:innen, sonst leer) */
  private readonly path = resource({
    params: () => (this.auth.me()?.role === 'student' ? true : undefined),
    loader: () => this.analytics.path(),
  });
  protected readonly stages = computed(() => {
    const path = this.path.value();
    const out = new Map<string, { stage: string; locked: boolean }>();
    if (path?.exam !== this.exam()) return out;
    for (const a of path.areas) for (const c of a.competences) out.set(c.code, c);
    return out;
  });

  protected readonly filtered = computed(() => {
    const cat = this.catalog.value();
    if (!cat) return [];
    const q = this.query().trim().toLowerCase();
    if (!q) return cat.areas;
    return cat.areas
      .map((a) => ({
        ...a,
        chapters: a.chapters
          .map((ch) => ({
            ...ch,
            competences: ch.competences.filter((c) =>
              `${c.code} ${c.description}`.toLowerCase().includes(q),
            ),
          }))
          .filter((ch) => ch.competences.length),
      }))
      .filter((a) => a.chapters.length);
  });

  protected areaCode(code: string): AreaCode {
    return (['AG', 'FA', 'AN', 'WS'].includes(code) ? code : 'BHS') as AreaCode;
  }
}
