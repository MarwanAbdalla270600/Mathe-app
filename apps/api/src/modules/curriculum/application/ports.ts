import type { CatalogDto } from '@mmp/contracts';

export interface CurriculumRepository {
  findCatalog(exam: string): Promise<CatalogDto | null>;
  listCatalogs(): Promise<{ exam: string; version: string; title: string }[]>;
  /** Kompetenz-Codes → Beschreibung, für andere Contexts (Published Language). */
  describeCompetences(
    codes: readonly string[],
  ): Promise<Map<string, { description: string; area: string }>>;
}
