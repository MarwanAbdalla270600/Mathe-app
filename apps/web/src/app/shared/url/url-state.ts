import { type WritableSignal, effect, inject, signal, untracked } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';

/**
 * Signal, das seinen Wert im Query-Parameter `key` der URL hält: Neuladen, Zurück und
 * geteilte Links zeigen denselben Zustand. Der Standardwert steht nicht in der URL.
 * Nur im Injektionskontext (Feldinitialisierer einer Komponente) aufrufen.
 */
export function urlState<T extends string = string>(
  key: string,
  fallback: NoInfer<T>,
  allowed?: readonly T[],
): WritableSignal<T> {
  const route = inject(ActivatedRoute);
  const router = inject(Router);
  const raw = route.snapshot.queryParamMap.get(key);
  const initial = raw !== null && (!allowed || allowed.includes(raw as T)) ? (raw as T) : fallback;
  const state = signal<T>(initial);
  let first = true;
  effect(() => {
    const value = state();
    if (first) {
      first = false;
      return;
    }
    untracked(() => {
      void router.navigate([], {
        relativeTo: route,
        queryParams: { [key]: value === fallback ? null : value },
        queryParamsHandling: 'merge',
        replaceUrl: true,
      });
    });
  });
  return state;
}
