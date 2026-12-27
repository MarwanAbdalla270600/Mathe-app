import { DatePipe } from '@angular/common';
import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import { RouterLink } from '@angular/router';
import type { FeedbackCategory, FeedbackDto, FeedbackStatus } from '@mmp/contracts';
import {
  Badge,
  type BadgeTone,
  Button,
  FormField,
  I18n,
  Input,
  Skeleton,
  TranslatePipe,
} from '@mmp/ui';
import { FeedbackApi } from '../../core/api/feedback-api';
import { urlState } from '../../shared/url/url-state';
import { AdminTabs } from './admin-tabs';

const CATEGORIES: readonly FeedbackCategory[] = ['task', 'usability', 'idea', 'other'];
const CATEGORY_TONE: Record<FeedbackCategory, BadgeTone> = {
  task: 'danger',
  usability: 'warning',
  idea: 'primary',
  other: 'neutral',
};

/** Kurzbezeichnung des Geräts aus dem User-Agent (nur zur Orientierung). */
export const deviceLabel = (ua: string | null): string => {
  if (!ua) return '–';
  const os = /iPhone|iPad/.test(ua)
    ? 'iOS'
    : /Android/.test(ua)
      ? 'Android'
      : /Mac OS X/.test(ua)
        ? 'macOS'
        : /Windows/.test(ua)
          ? 'Windows'
          : /Linux/.test(ua)
            ? 'Linux'
            : '?';
  const browser = /Edg\//.test(ua)
    ? 'Edge'
    : /Firefox\//.test(ua)
      ? 'Firefox'
      : /Chrome\//.test(ua)
        ? 'Chrome'
        : /Safari\//.test(ua)
          ? 'Safari'
          : '?';
  return `${browser} · ${os}`;
};

/** Rückmeldungen aus der App (nur Administration): lesen, als erledigt markieren, löschen. */
@Component({
  selector: 'mmp-admin-feedback-page',
  imports: [
    TranslatePipe,
    DatePipe,
    RouterLink,
    Badge,
    Button,
    FormField,
    Input,
    Skeleton,
    AdminTabs,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-admin-tabs />
    <h1 class="text-2xl font-bold tracking-tight">{{ 'adminFeedback.heading' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">{{ 'adminFeedback.lead' | t }}</p>

    <div class="mt-4 flex flex-wrap items-end gap-3">
      <mmp-form-field [label]="'adminFeedback.status' | t" class="w-40">
        <select mmpInput [value]="status()" (change)="status.set($any($event.target).value)">
          <option value="new" [selected]="status() === 'new'">
            {{ 'adminFeedback.statusNew' | t }}
          </option>
          <option value="done" [selected]="status() === 'done'">
            {{ 'adminFeedback.statusDone' | t }}
          </option>
          <option value="all" [selected]="status() === 'all'">{{ 'adminFeedback.all' | t }}</option>
        </select>
      </mmp-form-field>
      <mmp-form-field [label]="'adminFeedback.category' | t" class="w-56">
        <select mmpInput [value]="category()" (change)="category.set($any($event.target).value)">
          <option value="" [selected]="category() === ''">{{ 'adminFeedback.all' | t }}</option>
          @for (c of categories; track c) {
            <option [value]="c" [selected]="c === category()">{{ 'feedback.cat.' + c | t }}</option>
          }
        </select>
      </mmp-form-field>
      @if (items.value(); as all) {
        <p class="pb-2 text-sm text-fg-muted">
          {{ 'adminFeedback.count' | t: { n: filtered().length, total: all.length } }}
        </p>
      }
    </div>

    @if (error()) {
      <p class="mt-4 rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
        {{ 'adminFeedback.failed' | t }}
      </p>
    }

    @if (items.value()) {
      <ul class="mt-4 grid gap-3">
        @for (f of filtered(); track f.id) {
          <li
            class="rounded-lg border border-border bg-surface p-4"
            [class.opacity-70]="f.status === 'done'"
          >
            <div class="flex flex-wrap items-center gap-2 text-sm">
              <mmp-badge [tone]="tone(f.category)">{{
                'feedback.cat.' + f.category | t
              }}</mmp-badge>
              @if (f.status === 'done') {
                <mmp-badge tone="success">{{ 'adminFeedback.statusDone' | t }}</mmp-badge>
              }
              <span class="text-fg-muted">{{ f.createdAt | date: 'dd.MM.yyyy HH:mm' }}</span>
              <span class="min-w-0 break-all text-fg-muted"
                >· {{ f.user.name }} ({{ f.user.email }})</span
              >
            </div>
            <p class="mt-3 whitespace-pre-wrap break-words">{{ f.message }}</p>
            <dl
              class="mt-3 grid grid-cols-[auto_minmax(0,1fr)] gap-x-3 gap-y-1 text-xs text-fg-muted"
            >
              @if (f.taskId) {
                <dt>{{ 'adminFeedback.task' | t }}</dt>
                <dd>
                  <a
                    class="text-primary underline"
                    [routerLink]="['/aufgaben', f.taskId]"
                    [queryParams]="f.variant !== null ? { v: f.variant } : {}"
                    >{{ f.taskTitle ?? ('adminFeedback.openTask' | t) }}</a
                  >
                  @if (f.variant !== null) {
                    · {{ 'adminFeedback.variant' | t: { v: f.variant } }}
                  }
                </dd>
              }
              <dt>{{ 'adminFeedback.page' | t }}</dt>
              <dd class="break-all">
                <a class="underline" [href]="f.path" target="_blank" rel="noopener">{{ f.path }}</a>
              </dd>
              <dt>{{ 'adminFeedback.device' | t }}</dt>
              <dd [attr.title]="f.userAgent">
                {{ device(f.userAgent) }} · {{ f.viewport ?? '–' }}
              </dd>
            </dl>
            <div class="mt-3 flex flex-wrap justify-end gap-2">
              <button
                mmpButton
                size="sm"
                variant="secondary"
                type="button"
                [loading]="busy() === f.id"
                (click)="toggle(f)"
              >
                {{ (f.status === 'done' ? 'adminFeedback.reopen' : 'adminFeedback.markDone') | t }}
              </button>
              <button
                mmpButton
                size="sm"
                variant="danger"
                type="button"
                [loading]="busy() === f.id"
                (click)="remove(f)"
              >
                {{ 'adminFeedback.delete' | t }}
              </button>
            </div>
          </li>
        } @empty {
          <li class="text-fg-muted">{{ 'adminFeedback.none' | t }}</li>
        }
      </ul>
    } @else if (items.isLoading()) {
      <div class="mt-4 grid gap-3">
        @for (i of [1, 2, 3]; track i) {
          <mmp-skeleton class="h-32" />
        }
      </div>
    }
  `,
})
export class AdminFeedbackPage {
  private readonly api = inject(FeedbackApi);
  private readonly i18n = inject(I18n);

  protected readonly categories = CATEGORIES;
  protected readonly items = resource({ loader: () => this.api.list() });
  protected readonly status = urlState<FeedbackStatus | 'all'>('status', 'new', [
    'new',
    'done',
    'all',
  ]);
  protected readonly category = urlState<FeedbackCategory | ''>('kategorie', '', [
    '',
    ...CATEGORIES,
  ]);
  protected readonly busy = signal<string | null>(null);
  protected readonly error = signal(false);

  protected readonly filtered = computed(() => {
    const s = this.status();
    const c = this.category();
    return (this.items.value() ?? []).filter(
      (f) => (s === 'all' || f.status === s) && (!c || f.category === c),
    );
  });

  protected tone(c: FeedbackCategory): BadgeTone {
    return CATEGORY_TONE[c];
  }
  protected device = deviceLabel;

  protected async toggle(f: FeedbackDto): Promise<void> {
    const status: FeedbackStatus = f.status === 'done' ? 'new' : 'done';
    await this.run(f.id, async () => {
      await this.api.setStatus(f.id, status);
      this.items.update((list) => list?.map((x) => (x.id === f.id ? { ...x, status } : x)));
    });
  }
  protected async remove(f: FeedbackDto): Promise<void> {
    if (!confirm(this.i18n.t('adminFeedback.confirmDelete'))) return;
    await this.run(f.id, async () => {
      await this.api.remove(f.id);
      this.items.update((list) => list?.filter((x) => x.id !== f.id));
    });
  }
  private async run(id: string, action: () => Promise<void>): Promise<void> {
    this.busy.set(id);
    this.error.set(false);
    try {
      await action();
    } catch {
      this.error.set(true);
      this.items.reload();
    } finally {
      this.busy.set(null);
    }
  }
}
