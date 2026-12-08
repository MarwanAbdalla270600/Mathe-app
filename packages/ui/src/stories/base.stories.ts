import { type Meta, type StoryObj, moduleMetadata } from '@storybook/angular';
import {
  AreaBadge,
  Badge,
  Button,
  Card,
  Choice,
  Dialog,
  EmptyState,
  FormField,
  Input,
  ProgressBar,
  ProgressRing,
  Skeleton,
  Tab,
  Tabs,
  ToastHost,
  Tooltip,
} from '../index';
import type { ToastService } from '../index';

const meta: Meta = {
  title: 'Basis',
  decorators: [
    moduleMetadata({
      imports: [
        Button,
        Card,
        Badge,
        AreaBadge,
        FormField,
        Input,
        Choice,
        Tabs,
        Tab,
        Dialog,
        ToastHost,
        Tooltip,
        ProgressBar,
        ProgressRing,
        Skeleton,
        EmptyState,
      ],
    }),
  ],
};
export default meta;
type Story = StoryObj;

export const Buttons: Story = {
  render: () => ({
    template: `
      <div class="flex flex-wrap items-center gap-3">
        <button mmpButton>Weiter üben</button>
        <button mmpButton variant="secondary">Hinweis anzeigen</button>
        <button mmpButton variant="ghost">Überspringen</button>
        <button mmpButton variant="danger">Konto löschen</button>
        <button mmpButton [loading]="true">Wird gespeichert</button>
        <button mmpButton disabled>Deaktiviert</button>
        <button mmpButton size="sm">Klein</button>
        <button mmpButton size="lg">Groß</button>
      </div>
      <p class="mt-6 max-w-prose text-sm text-fg-muted">
        <strong>Do:</strong> Ein Primär-Button pro Bereich, Beschriftung als Verb („Antwort prüfen“).<br />
        <strong>Don't:</strong> Mehrere Primär-Buttons nebeneinander; „OK“ oder „Hier klicken“ als Beschriftung.
      </p>`,
  }),
};

export const Formulare: Story = {
  render: () => ({
    template: `
      <form class="grid max-w-md gap-4">
        <mmp-form-field label="E-Mail-Adresse" hint="Wir schicken dir einen Bestätigungslink.">
          <input mmpInput type="email" autocomplete="email" />
        </mmp-form-field>
        <mmp-form-field label="Passwort" error="Mindestens 10 Zeichen.">
          <input mmpInput type="password" autocomplete="new-password" />
        </mmp-form-field>
        <mmp-form-field label="Schultyp">
          <select mmpInput><option>AHS</option><option>HTL</option><option>HAK</option><option>HUM</option><option>BAfEP</option></select>
        </mmp-form-field>
        <mmp-form-field label="Lernziel" [optional]="true">
          <textarea mmpInput rows="2"></textarea>
        </mmp-form-field>
        <label class="flex items-center gap-2"><input type="checkbox" mmpCheckbox /> Erinnerungen per E-Mail</label>
        <fieldset class="flex gap-4"><legend class="mb-1 text-sm font-medium">Modus</legend>
          <label class="flex items-center gap-2"><input type="radio" name="m" mmpRadio checked /> Hell</label>
          <label class="flex items-center gap-2"><input type="radio" name="m" mmpRadio /> Dunkel</label>
        </fieldset>
      </form>`,
  }),
};

export const KartenUndBadges: Story = {
  render: () => ({
    template: `
      <div class="grid max-w-2xl gap-4 sm:grid-cols-2">
        <mmp-card heading="Funktionale Abhängigkeiten">
          <div class="flex gap-2"><mmp-area-badge code="FA" label="Funktionale Abhängigkeiten" /><mmp-badge tone="success">12 von 20 sicher</mmp-badge></div>
          <p class="mt-3 text-fg-muted">Lineare Funktionen, Potenzfunktionen, Exponentialfunktionen …</p>
        </mmp-card>
        <mmp-card heading="Badges">
          <div class="flex flex-wrap gap-2">
            <mmp-badge>neutral</mmp-badge><mmp-badge tone="primary">neu</mmp-badge><mmp-badge tone="success">richtig</mmp-badge>
            <mmp-badge tone="warning">mit Hinweis</mmp-badge><mmp-badge tone="danger">falsch</mmp-badge>
          </div>
          <div class="mt-3 flex gap-2"><mmp-area-badge code="AG" /><mmp-area-badge code="FA" /><mmp-area-badge code="AN" /><mmp-area-badge code="WS" /><mmp-area-badge code="BHS" /><mmp-area-badge code="SEK1" /></div>
        </mmp-card>
      </div>`,
  }),
};

export const Registerkarten: Story = {
  render: () => ({
    template: `
      <mmp-tabs label="Auswertung">
        <mmp-tab label="Übersicht"><p>Gesamtpunkte und Note.</p></mmp-tab>
        <mmp-tab label="Pro Kompetenz"><p>Punkte je Grundkompetenz.</p></mmp-tab>
        <mmp-tab label="Verlauf"><p>Vergleich mit früheren Versuchen.</p></mmp-tab>
      </mmp-tabs>`,
  }),
};

export const DialogUndToast: Story = {
  render: () => ({
    props: { open: false, toast: null as ToastService | null },
    template: `
      <button mmpButton (click)="open = true">Prüfung abgeben …</button>
      <mmp-dialog heading="Prüfung wirklich abgeben?" [(open)]="open">
        Du hast noch 3 unbeantwortete Teilaufgaben. Nach der Abgabe kannst du nichts mehr ändern.
        <ng-container dialogActions>
          <button mmpButton variant="secondary" (click)="open = false">Weiterarbeiten</button>
          <button mmpButton (click)="open = false">Jetzt abgeben</button>
        </ng-container>
      </mmp-dialog>
      <mmp-toast-host />`,
  }),
};

export const Fortschritt: Story = {
  render: () => ({
    template: `
      <div class="grid max-w-xl gap-6">
        <mmp-progress-bar label="Algebra und Geometrie" [value]="0.72" color="var(--color-area-ag)" />
        <mmp-progress-bar label="Analysis" [value]="0.35" color="var(--color-area-an)" />
        <mmp-progress-ring label="Matura-Bereitschaft" [value]="0.58" />
        <div class="space-y-2" aria-busy="true" aria-label="Wird geladen"><mmp-skeleton height="1.5rem" width="60%" /><mmp-skeleton /><mmp-skeleton width="80%" /></div>
      </div>`,
  }),
};

export const LeererZustand: Story = {
  render: () => ({
    template: `
      <mmp-empty-state heading="Noch keine Simulation" icon="⏱">
        Starte eine Kurz-Simulation mit 30 Minuten, um zu sehen, wo du unter Prüfungsbedingungen stehst.
        <button emptyActions mmpButton>Kurz-Simulation starten</button>
      </mmp-empty-state>`,
  }),
};

export const Tooltips: Story = {
  render: () => ({
    template: `<button mmpButton variant="secondary" mmpTooltip="Erlaubt: GeoGebra, TI-Nspire, Formelsammlung">Hilfsmittel</button>`,
  }),
};
