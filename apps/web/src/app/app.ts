import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { Shell } from './core/layout/shell';
import { ThemeService } from './core/theme/theme.service';
import { AppUpdateService } from './core/update/app-update.service';

@Component({
  selector: 'mmp-root',
  imports: [Shell],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: '<mmp-shell />',
})
export class App {
  // Theme so früh wie möglich anwenden.
  protected readonly theme = inject(ThemeService);
  // Neue App-Fassungen nach einem Deployment zuverlässig übernehmen
  protected readonly updates = inject(AppUpdateService);
}
