import type { Brand } from '../shared-kernel/brand.js';
import { domainError, type DomainError } from '../shared-kernel/domain-error.js';
import { err, ok, type Result } from '../shared-kernel/result.js';
import { CONTENT_AREAS, type ContentArea } from './content-area.js';

/**
 * Kanonische Schreibweise einer Kompetenz, z. B. „AG 2.1“ (AHS), „A3 1.2“ (BHS Teil A),
 * „B-HTL 2.1“ (BHS Teil B, Cluster) oder „S1-G 1.3“ (Unterstufe).
 * Eingaben wie „ag2.1“ oder „AG-2.1“ werden normalisiert.
 */
export type CompetenceCode = Brand<string, 'CompetenceCode'>;

export interface CompetenceCodeParts {
  readonly area: ContentArea;
  readonly topic: number;
  readonly item: number;
}

const PATTERN = /^\s*(AG|FA|AN|WS|A[1-5]|B-[A-Z]+|S1-[A-Z])\s*[-_ ]?\s*(\d{1,2})\.(\d{1,2})\s*$/i;

export type InvalidCompetenceCode = DomainError<'INVALID_COMPETENCE_CODE'>;

export const parseCompetenceCode = (
  raw: string,
): Result<CompetenceCodeParts & { readonly code: CompetenceCode }, InvalidCompetenceCode> => {
  const match = PATTERN.exec(raw);
  const area = match?.[1]?.toUpperCase();
  if (!match || !area || !(CONTENT_AREAS as readonly string[]).includes(area)) {
    return err(
      domainError(
        'INVALID_COMPETENCE_CODE',
        `„${raw}“ ist kein gültiger Grundkompetenz-Code (z. B. „AG 2.1“).`,
      ),
    );
  }
  const topic = Number(match[2]);
  const item = Number(match[3]);
  if (topic < 1 || item < 1) {
    return err(domainError('INVALID_COMPETENCE_CODE', `„${raw}“: Nummern beginnen bei 1.`));
  }
  return ok({
    area: area as ContentArea,
    topic,
    item,
    code: `${area} ${topic}.${item}` as CompetenceCode,
  });
};
