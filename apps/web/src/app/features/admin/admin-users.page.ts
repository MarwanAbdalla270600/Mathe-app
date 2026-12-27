import { DatePipe } from '@angular/common';
import { HttpErrorResponse } from '@angular/common/http';
import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import type { AdminUserDto } from '@mmp/contracts';
import { ROLES, type Role } from '@mmp/domain';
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
import { AdminApi } from '../../core/api/admin-api';
import { AuthService } from '../../core/auth/auth.service';
import { urlState } from '../../shared/url/url-state';
import { AdminTabs } from './admin-tabs';

const ROLE_TONE: Record<Role, BadgeTone> = {
  student: 'neutral',
  editor: 'warning',
  admin: 'primary',
};

/** Kontoverwaltung (nur Administration): Konten ansehen, Rollen vergeben, bestätigen, löschen. */
@Component({
  selector: 'mmp-admin-users-page',
  imports: [TranslatePipe, DatePipe, Badge, Button, FormField, Input, Skeleton, AdminTabs],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-admin-tabs />
    <h1 class="text-2xl font-bold tracking-tight">{{ 'admin.heading' | t }}</h1>
    <p class="mt-2 max-w-prose text-fg-muted">{{ 'admin.lead' | t }}</p>

    <div class="mt-4 flex flex-wrap items-end gap-3">
      <mmp-form-field [label]="'admin.search' | t" class="w-64">
        <input
          mmpInput
          type="search"
          [value]="query()"
          (input)="query.set($any($event.target).value)"
        />
      </mmp-form-field>
      <mmp-form-field [label]="'profile.role' | t" class="w-48">
        <select
          mmpInput
          [value]="roleFilter()"
          (change)="roleFilter.set($any($event.target).value)"
        >
          <option value="">{{ 'admin.allRoles' | t }}</option>
          @for (r of roles; track r) {
            <option [value]="r" [selected]="r === roleFilter()">{{ 'role.' + r | t }}</option>
          }
        </select>
      </mmp-form-field>
      @if (users.value(); as all) {
        <p class="pb-2 text-sm text-fg-muted">
          {{ 'admin.count' | t: { n: filtered().length, total: all.length } }}
        </p>
      }
    </div>

    @if (error()) {
      <p class="mt-4 rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
        {{ error() }}
      </p>
    }

    @if (users.value()) {
      <ul class="mt-4 grid gap-3">
        @for (u of filtered(); track u.id) {
          <li class="rounded-lg border border-border bg-surface p-4">
            <div class="flex flex-wrap items-start justify-between gap-3">
              <div class="min-w-0">
                <p class="font-medium">
                  {{ u.name }}
                  @if (u.id === meId()) {
                    <span class="text-sm text-fg-muted">({{ 'admin.you' | t }})</span>
                  }
                </p>
                <p class="break-all text-sm text-fg-muted">{{ u.email }}</p>
                <div class="mt-2 flex flex-wrap gap-1.5">
                  <mmp-badge [tone]="roleTone(u.role)">{{ 'role.' + u.role | t }}</mmp-badge>
                  @if (u.emailVerified) {
                    <mmp-badge tone="success">{{ 'admin.verified' | t }}</mmp-badge>
                  } @else {
                    <mmp-badge tone="warning">{{ 'admin.unverified' | t }}</mmp-badge>
                  }
                  @if (u.schoolType) {
                    <mmp-badge tone="neutral">{{ 'schoolType.' + u.schoolType | t }}</mmp-badge>
                  }
                  @for (p of u.providers; track p) {
                    <mmp-badge tone="neutral">{{ providerLabel(p) }}</mmp-badge>
                  }
                </div>
                <p class="mt-2 text-xs text-fg-muted">
                  {{ 'admin.created' | t }} {{ u.createdAt | date: 'dd.MM.yyyy' }} ·
                  {{ 'admin.lastSeen' | t }}
                  {{ u.lastSeenAt ? (u.lastSeenAt | date: 'dd.MM.yyyy HH:mm') : '–' }}
                </p>
              </div>
              <div class="flex flex-wrap items-end gap-2">
                <mmp-form-field [label]="'admin.changeRole' | t" class="w-44">
                  <select
                    mmpInput
                    [value]="u.role"
                    [disabled]="busy() === u.id || u.id === meId()"
                    (change)="setRole(u, $any($event.target).value)"
                  >
                    @for (r of roles; track r) {
                      <option [value]="r" [selected]="r === u.role">{{ 'role.' + r | t }}</option>
                    }
                  </select>
                </mmp-form-field>
                @if (!u.emailVerified) {
                  <button
                    mmpButton
                    variant="secondary"
                    type="button"
                    [loading]="busy() === u.id"
                    (click)="verify(u)"
                  >
                    {{ 'admin.verify' | t }}
                  </button>
                }
                @if (u.id !== meId()) {
                  <button
                    mmpButton
                    variant="danger"
                    type="button"
                    [loading]="busy() === u.id"
                    (click)="remove(u)"
                  >
                    {{ 'admin.delete' | t }}
                  </button>
                }
              </div>
            </div>
          </li>
        } @empty {
          <li class="text-fg-muted">{{ 'admin.none' | t }}</li>
        }
      </ul>
    } @else if (users.isLoading()) {
      <div class="mt-4 grid gap-3">
        @for (i of [1, 2, 3]; track i) {
          <mmp-skeleton class="h-28" />
        }
      </div>
    }
  `,
})
export class AdminUsersPage {
  private readonly api = inject(AdminApi);
  private readonly auth = inject(AuthService);
  private readonly i18n = inject(I18n);

  protected readonly roles = ROLES;
  protected readonly users = resource({ loader: () => this.api.users() });
  protected readonly query = urlState('q', '');
  protected readonly roleFilter = urlState('rolle', '');
  protected readonly busy = signal<string | null>(null);
  protected readonly error = signal<string | null>(null);
  protected readonly meId = computed(() => this.auth.me()?.id ?? null);

  protected readonly filtered = computed(() => {
    const q = this.query().trim().toLowerCase();
    const role = this.roleFilter();
    return (this.users.value() ?? []).filter(
      (u) =>
        (!role || u.role === role) &&
        (!q || u.name.toLowerCase().includes(q) || u.email.toLowerCase().includes(q)),
    );
  });

  protected roleTone(role: Role): BadgeTone {
    return ROLE_TONE[role];
  }
  protected providerLabel(p: string): string {
    return p === 'credential' ? this.i18n.t('admin.password') : p[0]!.toUpperCase() + p.slice(1);
  }

  protected async setRole(u: AdminUserDto, role: Role): Promise<void> {
    if (role === u.role) return;
    await this.run(u.id, async () => this.replace(await this.api.update(u.id, { role })));
  }
  protected async verify(u: AdminUserDto): Promise<void> {
    await this.run(u.id, async () =>
      this.replace(await this.api.update(u.id, { emailVerified: true })),
    );
  }
  protected async remove(u: AdminUserDto): Promise<void> {
    if (!confirm(this.i18n.t('admin.confirmDelete', { email: u.email }))) return;
    await this.run(u.id, async () => {
      await this.api.remove(u.id);
      this.users.update((list) => list?.filter((x) => x.id !== u.id));
    });
  }

  private replace(updated: AdminUserDto): void {
    this.users.update((list) => list?.map((x) => (x.id === updated.id ? updated : x)));
  }
  private async run(id: string, action: () => Promise<void>): Promise<void> {
    this.busy.set(id);
    this.error.set(null);
    try {
      await action();
    } catch (e) {
      const detail =
        e instanceof HttpErrorResponse ? (e.error?.detail as string | undefined) : null;
      this.error.set(detail ?? this.i18n.t('admin.failed'));
      this.users.reload();
    } finally {
      this.busy.set(null);
    }
  }
}
