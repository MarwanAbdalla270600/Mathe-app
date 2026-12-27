import { DestroyRef, Injectable, inject } from '@angular/core';
import { NavigationStart, Router } from '@angular/router';
import { SwUpdate } from '@angular/service-worker';
import { filter } from 'rxjs';

const CHECK_INTERVAL_MS = 15 * 60 * 1000;

/**
 * Hält die installierte App aktuell: Der Service Worker liefert sonst nach einem Deployment
 * weiter die alte Fassung aus, bis alle Tabs geschlossen sind – alte Oberfläche mit neuen
 * Daten wirkt dann wie „falsch gecacht“. Neue Fassungen werden beim nächsten Seitenwechsel
 * aktiviert (keine Eingaben gehen verloren); ein kaputter Cache lädt sofort neu.
 */
@Injectable({ providedIn: 'root' })
export class AppUpdateService {
  private readonly sw = inject(SwUpdate);
  private readonly router = inject(Router);
  private ready = false;

  constructor() {
    if (!this.sw.isEnabled) return;
    const destroyRef = inject(DestroyRef);
    const versions = this.sw.versionUpdates
      .pipe(filter((e) => e.type === 'VERSION_READY'))
      .subscribe(() => (this.ready = true));
    const broken = this.sw.unrecoverable.subscribe(() => location.reload());
    const nav = this.router.events
      .pipe(filter((e) => e instanceof NavigationStart))
      .subscribe((e) => {
        if (!this.ready) return;
        this.ready = false;
        // Ziel direkt mit der neuen Fassung laden
        void this.sw.activateUpdate().then(() => location.assign(e.url));
      });
    const check = () => void this.sw.checkForUpdate().catch(() => undefined);
    const timer = setInterval(check, CHECK_INTERVAL_MS);
    const onVisible = () => document.visibilityState === 'visible' && check();
    document.addEventListener('visibilitychange', onVisible);
    destroyRef.onDestroy(() => {
      versions.unsubscribe();
      broken.unsubscribe();
      nav.unsubscribe();
      clearInterval(timer);
      document.removeEventListener('visibilitychange', onVisible);
    });
  }
}
