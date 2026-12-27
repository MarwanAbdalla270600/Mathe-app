import type { TaskTemplate } from '@mmp/content';

/** Eine importierte Aufgabe (Projektion aus `content.tasks`). */
export interface StoredTask {
  readonly id: string;
  readonly slug: string;
  readonly version: number;
  /** Prüfsumme des Inhalts: Caches erkennen daran neu eingespielte Fassungen derselben Version */
  readonly contentHash?: string | undefined;
  readonly status: string;
  readonly competenceCodes: readonly string[];
  /** Vorlage mit Parametern; konkrete Varianten über `instantiate()` */
  readonly document: TaskTemplate;
}

export interface TaskFilter {
  readonly competence?: string | undefined;
  /** Mindestens eine dieser Kompetenzen (z. B. fällige Wiederholungen) */
  readonly competences?: readonly string[] | undefined;
  /** Inhaltsbereich als Code-Präfix, z. B. „AG“ */
  readonly area?: string | undefined;
  readonly format?: string | undefined;
  /** Mindestens eines dieser Themengebiete (`topics` der Aufgabe) */
  readonly topics?: readonly string[] | undefined;
  readonly schoolType?: string | undefined;
  readonly ids?: readonly string[] | undefined;
  /** Nur Aufgaben auf Prüfungsniveau (ohne `level: basis`) – für Simulationen und Klausuren */
  readonly examOnly?: boolean | undefined;
}

export interface TaskRepository {
  list(filter: TaskFilter): Promise<StoredTask[]>;
  findById(id: string): Promise<StoredTask | null>;
  findByIds(ids: readonly string[]): Promise<StoredTask[]>;
  /** Redaktion: alle Aufgaben unabhängig vom Status */
  listAll(): Promise<StoredTask[]>;
}
