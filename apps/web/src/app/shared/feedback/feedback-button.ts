import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { Router } from '@angular/router';
import type { FeedbackCategory } from '@mmp/contracts';
import { Button, Dialog, FormField, Input, ToastService, TranslatePipe } from '@mmp/ui';
import { FeedbackApi } from '../../core/api/feedback-api';
import { FeedbackContextService } from '../../core/feedback/feedback-context.service';
import { NavIcon } from '../../core/layout/nav-icon';

const CATEGORIES: readonly FeedbackCategory[] = ['task', 'usability', 'idea', 'other'];

/** Knopf in der Kopfzeile: Rückmeldung zur App senden (Seite, Aufgabe und Gerät gehen automatisch mit). */
@Component({
  selector: 'mmp-feedback-button',
  imports: [TranslatePipe, Button, Dialog, FormField, Input, NavIcon],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <button
      type="button"
      class="inline-flex h-9 min-w-9 shrink-0 items-center justify-center gap-1.5 rounded-md px-2 text-sm font-medium text-fg-muted hover:bg-surface-muted hover:text-fg sm:px-3"
      [attr.title]="'feedback.open' | t"
      (click)="openDialog()"
    >
      <mmp-nav-icon name="feedback" />
      <span class="sr-only whitespace-nowrap lg:not-sr-only">{{ 'feedback.button' | t }}</span>
    </button>
    <mmp-dialog [heading]="'feedback.heading' | t" [(open)]="open">
      <form id="feedback-form" class="grid gap-4" (submit)="$event.preventDefault(); send()">
        <p class="text-sm text-fg-muted">{{ 'feedback.lead' | t }}</p>
        <mmp-form-field [label]="'feedback.category' | t">
          <select mmpInput [value]="category()" (change)="category.set($any($event.target).value)">
            @for (c of categories; track c) {
              <option [value]="c" [selected]="c === category()">
                {{ 'feedback.cat.' + c | t }}
              </option>
            }
          </select>
        </mmp-form-field>
        <mmp-form-field [label]="'feedback.message' | t" [hint]="'feedback.messageHint' | t">
          <textarea
            mmpInput
            rows="5"
            maxlength="4000"
            required
            [value]="message()"
            (input)="message.set($any($event.target).value)"
          ></textarea>
        </mmp-form-field>
        <p class="rounded-md bg-surface-muted px-3 py-2 text-xs text-fg-muted">
          {{ 'feedback.attached' | t }}
          @if (task(); as t) {
            {{ 'feedback.attachedTask' | t: { title: t.title, v: t.variant } }}
          }
        </p>
        @if (error()) {
          <p class="text-sm text-danger" role="alert">{{ 'feedback.failed' | t }}</p>
        }
      </form>
      <ng-container dialogActions>
        <button mmpButton variant="secondary" type="button" (click)="open.set(false)">
          {{ 'feedback.cancel' | t }}
        </button>
        <button mmpButton type="submit" form="feedback-form" [disabled]="!canSend()">
          {{ (busy() ? 'feedback.sending' : 'feedback.send') | t }}
        </button>
      </ng-container>
    </mmp-dialog>
  `,
})
export class FeedbackButton {
  private readonly api = inject(FeedbackApi);
  private readonly router = inject(Router);
  private readonly toast = inject(ToastService);
  protected readonly task = inject(FeedbackContextService).task;
  protected readonly categories = CATEGORIES;
  protected readonly open = signal(false);
  protected readonly category = signal<FeedbackCategory>('other');
  protected readonly message = signal('');
  protected readonly busy = signal(false);
  protected readonly error = signal(false);
  protected readonly canSend = computed(() => !this.busy() && this.message().trim().length >= 3);

  protected openDialog(): void {
    this.error.set(false);
    // Auf einer Aufgabe ist die häufigste Meldung ein Fehler in genau dieser Aufgabe
    if (!this.message()) this.category.set(this.task() ? 'task' : 'usability');
    this.open.set(true);
  }

  protected async send(): Promise<void> {
    if (!this.canSend()) return;
    this.busy.set(true);
    this.error.set(false);
    const t = this.task();
    try {
      await this.api.submit({
        category: this.category(),
        message: this.message().trim(),
        path: this.router.url,
        taskId: t?.taskId ?? null,
        variant: t?.variant ?? null,
        viewport: `${window.innerWidth}×${window.innerHeight}`,
      });
      this.message.set('');
      this.open.set(false);
      this.toast.show('feedback.thanks', 'success');
    } catch {
      this.error.set(true);
    } finally {
      this.busy.set(false);
    }
  }
}
