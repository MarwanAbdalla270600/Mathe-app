import { ChangeDetectionStrategy, Component, inject, resource, signal } from '@angular/core';
import { DatePipe } from '@angular/common';
import { Router, RouterLink } from '@angular/router';
import type { AssignmentDto } from '@mmp/contracts';
import { Badge, Button, Card, FormField, Input, Skeleton, ToastService } from '@mmp/ui';
import { ClassroomApi } from '../../core/api/classroom-api';
import { PracticeApi } from '../../core/api/practice-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';

/** Lehrkraft: Klassen anlegen und verwalten. Schüler:in: mit Code beitreten, Aufträge bearbeiten. */
@Component({
  selector: 'mmp-classes-page',
  imports: [DatePipe, RouterLink, Badge, Button, Card, FormField, Input, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">Klassen</h1>

    @if (isTeacher) {
      <p class="mt-2 max-w-prose text-fg-muted">
        Lege eine Klasse an und gib den Beitrittscode weiter. Du siehst Aktivität und erledigte
        Aufträge deiner Schüler:innen; Kompetenz-Durchschnitte erscheinen erst ab fünf Personen,
        damit niemand einzeln erkennbar ist.
      </p>
      <div class="mt-6 grid gap-6 lg:grid-cols-3">
        <mmp-card heading="Neue Klasse" class="lg:col-span-1">
          <form class="space-y-3" (submit)="$event.preventDefault(); createClass()">
            <mmp-form-field label="Name" hint="z. B. 8B Mathematik">
              <input
                mmpInput
                required
                maxlength="60"
                [value]="name()"
                (input)="name.set($any($event.target).value)"
              />
            </mmp-form-field>
            <mmp-form-field label="Schuljahr" hint="Format: 2026/27">
              <input
                mmpInput
                required
                pattern="\\d{4}/\\d{2}"
                [value]="schoolYear()"
                (input)="schoolYear.set($any($event.target).value)"
              />
            </mmp-form-field>
            <button mmpButton type="submit" [loading]="busy()">Klasse anlegen</button>
          </form>
        </mmp-card>
        <div class="space-y-3 lg:col-span-2">
          @if (teacherClasses.value(); as list) {
            @for (c of list; track c.id) {
              <a
                [routerLink]="['/klassen', c.id]"
                class="block rounded-xl border border-border bg-surface p-4 shadow-[var(--shadow-card)] hover:border-primary"
              >
                <div class="flex items-center justify-between gap-2">
                  <span class="font-semibold">{{ c.name }}</span>
                  <mmp-badge>{{ c.schoolYear }}</mmp-badge>
                </div>
                <p class="mt-1 text-sm text-fg-muted">
                  {{ c.memberCount }} Mitglieder · Code
                  <span class="font-mono">{{ c.joinCode }}</span>
                </p>
              </a>
            } @empty {
              <p class="text-fg-muted">Noch keine Klassen.</p>
            }
          } @else {
            <mmp-skeleton height="6rem" />
          }
        </div>
      </div>
    } @else {
      <mmp-card class="mt-6" heading="Einer Klasse beitreten">
        <form class="flex flex-wrap items-end gap-3" (submit)="$event.preventDefault(); join()">
          <mmp-form-field label="Beitrittscode" hint="Den Code bekommst du von deiner Lehrkraft.">
            <input
              mmpInput
              required
              autocomplete="off"
              class="font-mono uppercase"
              [value]="code()"
              (input)="code.set($any($event.target).value)"
            />
          </mmp-form-field>
          <button mmpButton type="submit" [loading]="busy()">Beitreten</button>
        </form>
        <p class="mt-3 text-sm text-fg-muted">
          Deine Lehrkraft sieht deinen Namen, wann du zuletzt geübt hast und welche Aufträge du
          erledigt hast – nicht deine einzelnen Antworten.
        </p>
      </mmp-card>

      @if (studentClasses.value(); as list) {
        @for (c of list; track c.id) {
          <mmp-card class="mt-6" [heading]="c.name + ' · ' + c.teacherName">
            <ul class="space-y-3">
              @for (a of c.assignments; track a.id) {
                <li
                  class="flex flex-wrap items-center justify-between gap-3 rounded-lg border border-border p-3"
                >
                  <div>
                    <p class="font-medium">{{ a.title }}</p>
                    <p class="text-sm text-fg-muted">
                      {{ a.taskCount }} Aufgaben · {{ a.competences.join(', ') }}
                      @if (a.dueAt) {
                        · fällig {{ a.dueAt | date: 'shortDate' }}
                      }
                    </p>
                  </div>
                  @if (a.done) {
                    <mmp-badge tone="success">Erledigt · {{ a.score }}/{{ a.maxScore }}</mmp-badge>
                  } @else {
                    <button mmpButton size="sm" [loading]="busy()" (click)="startAssignment(a)">
                      Starten
                    </button>
                  }
                </li>
              } @empty {
                <li class="text-fg-muted">Derzeit keine Aufträge.</li>
              }
            </ul>
            <button mmpButton variant="ghost" size="sm" class="mt-3" (click)="leave(c.id, c.name)">
              Klasse verlassen
            </button>
          </mmp-card>
        }
      }
    }
  `,
})
export class ClassesPage {
  private readonly auth = inject(AuthService);
  private readonly api = inject(ClassroomApi);
  private readonly practice = inject(PracticeApi);
  private readonly router = inject(Router);
  private readonly toast = inject(ToastService);

  protected readonly isTeacher = this.auth.can('classroom:manage');
  protected readonly busy = signal(false);
  protected readonly name = signal('');
  protected readonly schoolYear = signal(currentSchoolYear(new Date()));
  protected readonly code = signal('');

  protected readonly teacherClasses = resource({
    params: () => this.isTeacher || undefined,
    loader: () => this.api.classes(),
  });
  protected readonly studentClasses = resource({
    params: () => !this.isTeacher || undefined,
    loader: () => this.api.mine(),
  });

  protected createClass(): Promise<void> {
    return this.run(async () => {
      const c = await this.api.create({ name: this.name(), schoolYear: this.schoolYear() });
      this.name.set('');
      this.teacherClasses.reload();
      this.toast.show(`Klasse angelegt. Beitrittscode: ${c.joinCode}`, 'success');
    });
  }

  protected join(): Promise<void> {
    return this.run(async () => {
      const c = await this.api.join(this.code());
      this.code.set('');
      this.studentClasses.reload();
      this.toast.show(`Du bist jetzt in „${c.name}“.`, 'success');
    });
  }

  protected leave(id: string, name: string): Promise<void> {
    if (!confirm(`Klasse „${name}“ wirklich verlassen?`)) return Promise.resolve();
    return this.run(async () => {
      await this.api.leave(id);
      this.studentClasses.reload();
    });
  }

  protected startAssignment(a: AssignmentDto): Promise<void> {
    return this.run(async () => {
      const s = await this.practice.start({ mode: 'assignment', assignmentId: a.id });
      await this.router.navigate(['/ueben/sitzung', s.id]);
    });
  }

  private async run(fn: () => Promise<void>): Promise<void> {
    this.busy.set(true);
    try {
      await fn();
    } catch (e) {
      this.toast.show(problemMessage(e), 'error');
    } finally {
      this.busy.set(false);
    }
  }
}

/** Schuljahr beginnt in Österreich im September. */
export const currentSchoolYear = (d: Date): string => {
  const start = d.getMonth() >= 8 ? d.getFullYear() : d.getFullYear() - 1;
  return `${start}/${String((start + 1) % 100).padStart(2, '0')}`;
};
