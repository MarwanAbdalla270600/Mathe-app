import { HttpErrorResponse } from '@angular/common/http';
import type { ProblemDetails } from '@mmp/contracts';

/**
 * Liest eine verständliche Fehlermeldung aus einer RFC-9457-Antwort (Text des Servers) oder
 * liefert einen Übersetzungsschlüssel. Anzeige immer über `| t` bzw. `i18n.t()`.
 */
export const problemMessage = (error: unknown, fallback = 'error.generic'): string => {
  if (error instanceof HttpErrorResponse) {
    if (error.status === 0) return 'error.offline';
    const body = error.error as Partial<ProblemDetails> | null;
    if (body?.errors?.length) return body.errors.map((e) => e.message).join(' ');
    if (body?.title) return body.title;
  }
  return fallback;
};

export const problemType = (error: unknown): string | null => {
  if (!(error instanceof HttpErrorResponse)) return null;
  const type = (error.error as Partial<ProblemDetails> | null)?.type;
  return type ? (type.split('/').pop() ?? null) : null;
};
