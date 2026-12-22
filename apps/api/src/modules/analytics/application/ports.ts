export interface MasteryRow {
  readonly competenceCode: string;
  readonly theta: number;
  readonly evidence: number;
  readonly attempts: number;
  readonly correct: number;
  readonly lastAnsweredAt: Date | null;
  readonly due: Date | null;
}

export interface ActivityRow {
  readonly day: string;
  readonly answers: number;
  readonly correct: number;
  readonly points: number;
  readonly durationMs: number;
}

export interface TopicRow {
  readonly topic: string;
  readonly tasks: number;
  readonly attempted: number;
  readonly answers: number;
  readonly score: number;
  readonly maxScore: number;
  readonly recentScore: number;
  readonly recentMax: number;
  readonly lastAnsweredAt: Date | null;
}

export interface AnalyticsReadModel {
  /** Je Themengebiet: verfügbare Aufgaben (Schultyp) und eigene Antworten */
  topics(userId: string, schoolType: string | null): Promise<TopicRow[]>;
  mastery(userId: string): Promise<MasteryRow[]>;
  activity(userId: string, sinceDay: string): Promise<ActivityRow[]>;
  /** Durchschnittlicher Punkteanteil der Simulationen seit `since` (null = keine) */
  simulationShare(userId: string, since: Date): Promise<number | null>;
  lastSimulationAt(userId: string): Promise<Date | null>;
  /** Pro Aufgabe: Anzahl Antworten und mittlere kalibrierte Schwierigkeit β */
  taskStatistics(): Promise<Map<string, { answers: number; beta: number }>>;
}
