import type { CatalogDto, TheoryDto } from '@mmp/contracts';

export interface CurriculumRepository {
  findCatalog(exam: string): Promise<CatalogDto | null>;
  /** Lernmodul des Kapitels, zu dem die Kompetenz bzw. das Kapitel gehört */
  findTheory(exam: string, chapter: string): Promise<TheoryDto | null>;
  listCatalogs(): Promise<{ exam: string; version: string; title: string }[]>;
  /** Kompetenz-Codes → Beschreibung, für andere Contexts (Published Language). */
  describeCompetences(
    codes: readonly string[],
  ): Promise<Map<string, { description: string; area: string }>>;
}
