import {
  ChangeDetectionStrategy,
  Component,
  computed,
  effect,
  inject,
  resource,
  signal,
  untracked,
} from '@angular/core';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
import type { TaskPoolEntryDto } from '@mmp/contracts';
import { isSchoolType, maturaExamFor } from '@mmp/domain';
import { AreaBadge, Badge, Button, FormField, I18n, Input, Skeleton, TranslatePipe } from '@mmp/ui';
import { CurriculumApi } from '../../core/api/curriculum-api';
import { PoolApi } from '../../core/api/pool-api';
import { AuthService } from '../../core/auth/auth.service';
import { areaOf } from '../practice/area';
import {
  applyFilter,
  areaOfCode,
  EMPTY_FILTER,
  type FacetKey,
  facetCounts,
  isSrdp,
  type PoolFilter,
  type PoolSort,
} from './pool-filter';
import { PoolStateService } from './pool-state.service';

const PAGE = 30;
const FORMATS = ['AHS_TYP_1', 'AHS_TYP_2', 'BHS_TEIL_A', 'BHS_TEIL_B'];
const KINDS = ['multiple_choice', 'gap_fill', 'matching', 'math_input', 'open', 'construction'];
const SORTS: PoolSort[] = [
  'relevance',
  'competence',
  'title',
  'difficulty',
  'difficultyDesc',
  'minutes',
];

interface Option {
  readonly value: string;
  readonly label: string;
  readonly count: number;
}

/** Aufgabenpool: alle Aufgaben durchsuchen, filtern, sortieren und öffnen – ähnlich dem SRDP-Aufgabenpool. */
@Component({
  selector: 'mmp-pool-list-page',
  imports: [TranslatePipe, RouterLink, AreaBadge, Badge, Button, FormField, Input, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">{{ 'pool.heading' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">{{ 'pool.lead' | t }}</p>

    <form class="mt-5 grid gap-3" role="search" (submit)="$event.preventDefault()">
      <mmp-form-field [label]="'pool.search' | t" [hint]="'pool.searchHint' | t">
        <input
          mmpInput
          type="search"
          [value]="filter().q"
          (input)="set('q', $any($event.target).value)"
        />
      </mmp-form-field>

      <div class="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <mmp-form-field [label]="'pool.f.topic' | t">
          <select
            mmpInput
            [value]="filter().topic"
            (change)="set('topic', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().topic; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.matura' | t">
          <select
            mmpInput
            [value]="filter().matura"
            (change)="set('matura', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().matura; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.level' | t">
          <select
            mmpInput
            [value]="filter().level"
            (change)="set('level', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().level; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.format' | t">
          <select
            mmpInput
            [value]="filter().format"
            (change)="set('format', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().format; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.area' | t">
          <select mmpInput [value]="filter().area" (change)="setArea($any($event.target).value)">
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().area; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field
          [label]="'pool.f.competence' | t"
          [hint]="filter().area ? undefined : ('pool.competenceHint' | t)"
        >
          <select
            mmpInput
            [value]="filter().competence"
            [disabled]="!filter().area"
            (change)="set('competence', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().competence; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.kind' | t">
          <select
            mmpInput
            [value]="filter().kind"
            (change)="set('kind', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().kind; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.difficulty' | t">
          <select
            mmpInput
            [value]="filter().difficulty"
            (change)="set('difficulty', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().difficulty; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.grade' | t">
          <select
            mmpInput
            [value]="filter().grade"
            (change)="set('grade', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().grade; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'pool.f.source' | t">
          <select
            mmpInput
            [value]="filter().source"
            (change)="set('source', $any($event.target).value)"
          >
            <option value="">{{ 'pool.all' | t }}</option>
            @for (o of options().source; track o.value) {
              <option [value]="o.value">{{ o.label }} ({{ o.count }})</option>
            }
          </select>
        </mmp-form-field>
      </div>

      <div class="flex flex-wrap items-end justify-between gap-3">
        <mmp-form-field [label]="'pool.sort' | t" class="w-56">
          <select
            mmpInput
            [value]="filter().sort"
            (change)="set('sort', $any($event.target).value)"
          >
            @for (s of sorts; track s) {
              <option [value]="s">{{ 'pool.sorts.' + s | t }}</option>
            }
          </select>
        </mmp-form-field>
        <button mmpButton type="button" variant="ghost" [disabled]="!active()" (click)="reset()">
          {{ 'pool.reset' | t }}
        </button>
      </div>
    </form>

    @if (pool.value(); as all) {
      <p class="mt-6 text-sm text-fg-muted" aria-live="polite">
        {{ 'pool.count' | t: { count: results().length, total: all.length } }}
      </p>
      @if (results().length === 0) {
        <p class="mt-4 rounded-md border border-border bg-surface-muted p-4">
          {{ 'pool.empty' | t }}
        </p>
      }
      <ul class="mt-3 grid gap-3">
        @for (e of visible(); track e.id) {
          <li>
            <a
              [routerLink]="['/aufgaben', e.id]"
              class="block rounded-lg border border-border bg-surface p-4 transition hover:border-primary hover:shadow-sm focus-visible:border-primary"
            >
              <div class="flex flex-wrap items-center gap-2">
                <mmp-area-badge [code]="areaOf(e.competenceCodes[0])" [text]="areaText(e)" />
                <span class="font-semibold text-fg">{{ e.title }}</span>
                @if (e.srdpRef) {
                  <mmp-badge tone="primary">SRDP {{ e.srdpRef }}</mmp-badge>
                }
                @if (e.level === 'basis') {
                  <mmp-badge tone="success" [attr.title]="'pool.basisHint' | t">{{
                    'pool.levels.basis' | t
                  }}</mmp-badge>
                }
                <span class="ml-auto text-xs text-fg-muted">
                  {{ 'pool.format.' + e.format | t }} ·
                  {{ 'pool.minutes' | t: { n: e.estimatedMinutes } }}
                </span>
              </div>
              <p class="mt-2 line-clamp-2 text-sm text-fg-muted">{{ e.excerpt }}</p>
              <div class="mt-2 flex flex-wrap items-center gap-1.5 text-xs">
                @for (tp of e.topics; track tp) {
                  <mmp-badge tone="primary">{{ tp }}</mmp-badge>
                }
                @for (c of e.competenceCodes; track c) {
                  <mmp-badge [attr.title]="competenceName(c)">{{ c }}</mmp-badge>
                }
                <span
                  class="ml-1 tracking-widest text-fg-muted"
                  [attr.aria-label]="'pool.difficultyN' | t: { n: e.difficulty }"
                  [attr.title]="'pool.difficultyN' | t: { n: e.difficulty }"
                  >{{ dots(e.difficulty) }}</span
                >
                @for (k of e.responseKinds; track k) {
                  <span class="text-fg-muted">· {{ 'pool.kinds.' + k | t }}</span>
                }
              </div>
            </a>
          </li>
        }
      </ul>
      @if (visible().length < results().length) {
        <div class="mt-4 flex justify-center">
          <button mmpButton variant="secondary" (click)="shown.update((n) => n + page)">
            {{ 'pool.more' | t: { n: results().length - visible().length } }}
          </button>
        </div>
      }
    } @else if (pool.error()) {
      <p class="mt-6 text-danger" role="alert">{{ 'pool.loadError' | t }}</p>
    } @else {
      <div class="mt-6 space-y-3" aria-busy="true">
        <mmp-skeleton height="6rem" /><mmp-skeleton height="6rem" /><mmp-skeleton height="6rem" />
      </div>
    }
  `,
})
export class PoolListPage {
  private readonly api = inject(PoolApi);
  private readonly curriculum = inject(CurriculumApi);
  private readonly auth = inject(AuthService);
  private readonly route = inject(ActivatedRoute);
  private readonly router = inject(Router);
  private readonly state = inject(PoolStateService);
  private readonly i18n = inject(I18n);

  protected readonly page = PAGE;
  protected readonly sorts = SORTS;
  protected readonly areaOf = areaOf;

  protected readonly pool = resource({ loader: () => this.api.pool() });
  private readonly catalogs = resource({
    loader: () =>
      Promise.all([
        this.curriculum.catalog('AHS_MATHEMATIK'),
        this.curriculum.catalog('BHS_ANGEWANDTE_MATHEMATIK'),
      ]),
  });

  /** Bereichs- und Kompetenznamen aus den Katalogen */
  private readonly names = computed(() => {
    const areas = new Map<string, string>();
    const competences = new Map<string, string>();
    for (const cat of this.catalogs.value() ?? []) {
      for (const a of cat.areas) {
        areas.set(a.code, a.name);
        for (const ch of a.chapters)
          for (const c of ch.competences) competences.set(c.code, c.description);
      }
    }
    return { areas, competences };
  });

  protected readonly filter = signal<PoolFilter>(this.initialFilter());
  protected readonly shown = signal(PAGE);

  protected readonly results = computed(() => applyFilter(this.pool.value() ?? [], this.filter()));
  protected readonly visible = computed(() => this.results().slice(0, this.shown()));
  protected readonly active = computed(() =>
    (Object.keys(EMPTY_FILTER) as (keyof PoolFilter)[]).some(
      (k) => k !== 'sort' && this.filter()[k] !== EMPTY_FILTER[k],
    ),
  );

  protected readonly options = computed(() => {
    const all = this.pool.value() ?? [];
    const f = this.filter();
    const t = (key: string, params?: Record<string, string | number>) => this.i18n.t(key, params);
    const build = (
      key: FacetKey,
      values: readonly string[],
      label: (v: string) => string,
    ): Option[] => {
      const counts = facetCounts(all, f, key);
      return values
        .filter((v) => (counts.get(v) ?? 0) > 0 || f[key] === v)
        .map((v) => ({ value: v, label: label(v), count: counts.get(v) ?? 0 }));
    };
    const areaCodes = [...new Set(all.flatMap((e) => e.competenceCodes.map(areaOfCode)))].sort(
      (a, b) => a.localeCompare(b, 'de', { numeric: true }),
    );
    const competenceCodes = f.area
      ? [...new Set(all.flatMap((e) => e.competenceCodes))]
          .filter((c) => areaOfCode(c) === f.area)
          .sort((a, b) => a.localeCompare(b, 'de', { numeric: true }))
      : [];
    const topics = [...new Set(all.flatMap((e) => e.topics))].sort((a, b) =>
      a.localeCompare(b, 'de'),
    );
    return {
      topic: build('topic', topics, (v) => v),
      matura: build('matura', ['AHS', 'BHS'], (v) => t(`pool.matura.${v}`)),
      format: build('format', FORMATS, (v) => t(`pool.format.${v}`)),
      area: build('area', areaCodes, (v) => {
        const name = this.names().areas.get(v);
        return name ? `${v} – ${name}` : v;
      }),
      competence: build('competence', competenceCodes, (v) => {
        const name = this.names().competences.get(v);
        return name ? `${v} – ${name.length > 70 ? `${name.slice(0, 68)}…` : name}` : v;
      }),
      kind: build('kind', KINDS, (v) => t(`pool.kinds.${v}`)),
      difficulty: build('difficulty', ['1', '2', '3', '4', '5'], (v) =>
        t('pool.difficultyN', { n: v }),
      ),
      grade: build('grade', ['9', '10', '11', '12', '13'], (v) => t('pool.gradeN', { n: v })),
      source: build('source', ['altmatura', 'srdp', 'original'], (v) => t(`pool.sources.${v}`)),
      level: build('level', ['basis', 'matura'], (v) => t(`pool.levels.${v}`)),
    };
  });

  constructor() {
    // Filter in der URL halten (teilbar, „Zurück“ stellt sie wieder her)
    effect(() => {
      const f = this.filter();
      const queryParams = Object.fromEntries(
        Object.entries(f).filter(([k, v]) => v !== EMPTY_FILTER[k as keyof PoolFilter]),
      );
      untracked(() => {
        this.shown.set(PAGE);
        this.state.queryParams.set(queryParams);
        void this.router.navigate([], { relativeTo: this.route, queryParams, replaceUrl: true });
      });
    });
    effect(() => this.state.ids.set(this.results().map((e) => e.id)));
  }

  protected set<K extends keyof PoolFilter>(key: K, value: PoolFilter[K]): void {
    this.filter.update((f) => ({ ...f, [key]: value }));
  }
  protected setArea(area: string): void {
    this.filter.update((f) => ({ ...f, area, competence: '' }));
  }
  protected reset(): void {
    this.filter.set({ ...EMPTY_FILTER, sort: this.filter().sort });
  }

  protected areaText(e: TaskPoolEntryDto): string {
    return areaOfCode(e.competenceCodes[0] ?? '');
  }
  protected competenceName(code: string): string | null {
    return this.names().competences.get(code) ?? null;
  }
  protected dots(n: number): string {
    return '●'.repeat(n) + '○'.repeat(Math.max(0, 5 - n));
  }
  protected isSrdp = isSrdp;

  /** Aus der URL; ohne Filter: die eigene Matura vorauswählen. */
  private initialFilter(): PoolFilter {
    const p = this.route.snapshot.queryParamMap;
    if (p.keys.length === 0) {
      const st = this.auth.me()?.profile.schoolType;
      return {
        ...EMPTY_FILTER,
        matura:
          st && isSchoolType(st) ? (maturaExamFor(st) === 'AHS_MATHEMATIK' ? 'AHS' : 'BHS') : '',
      };
    }
    const f = { ...EMPTY_FILTER } as Record<string, string>;
    for (const k of Object.keys(EMPTY_FILTER)) {
      const v = p.get(k);
      if (v !== null) f[k] = v;
    }
    if (!SORTS.includes(f['sort'] as PoolSort)) f['sort'] = 'relevance';
    return f as unknown as PoolFilter;
  }
}
