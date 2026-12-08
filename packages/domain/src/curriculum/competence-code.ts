import type { Brand } from '../shared-kernel/brand.js';
import { domainError, type DomainError } from '../shared-kernel/domain-error.js';
import { err, ok, type Result } from '../shared-kernel/result.js';
import { AHS_CONTENT_AREAS, type AhsContentArea } from './content-area.js';

/**
 * Kanonische Schreibweise einer AHS-Grundkompetenz, z. B. „AG 2.1“ oder „WS 3.4“.
 * Eingaben wie „ag2.1“ oder „AG-2.1“ werden normalisiert.
 */
export type CompetenceCode = Brand<string, 'CompetenceCode'>;

export interface CompetenceCodeParts {
  readonly area: AhsContentArea;
  readonly topic: number;
  readonly item: number;
}

const PATTERN = /^\s*(AG|FA|AN|WS)\s*[-_ ]?\s*(\d{1,2})\.(\d{1,2})\s*$/i;

export type InvalidCompetenceCode = DomainError<'INVALID_COMPETENCE_CODE'>;

export const parseCompetenceCode = (
  raw: string,
): Result<CompetenceCodeParts & { readonly code: CompetenceCode }, InvalidCompetenceCode> => {
  const match = PATTERN.exec(raw);
  const area = match?.[1]?.toUpperCase();
  if (!match || !area || !(AHS_CONTENT_AREAS as readonly string[]).includes(area)) {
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
    area: area as AhsContentArea,
    topic,
    item,
    code: `${area} ${topic}.${item}` as CompetenceCode,
  });
};
