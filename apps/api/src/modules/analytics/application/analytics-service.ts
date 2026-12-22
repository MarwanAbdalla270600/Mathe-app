import type { CompetenceProgress, DashboardDto, TopicProgressDto } from '@mmp/contracts';
import { MASTERY_CONFIG, computeReadiness, masteryProbability } from '@mmp/domain';
import type { Clock } from '../../../shared/clock.js';
import type { CurriculumRepository } from '../../curriculum/index.js';
import { viennaDay } from '../infrastructure/analytics-projector.js';
import type { AnalyticsReadModel, MasteryRow } from './ports.js';

export interface CatalogCompetence {
  readonly code: string;
  readonly description: string;
  readonly area: string;
  readonly chapter: string;
  readonly minGrade: number;
  readonly requires: readonly string[];
}

const DAY_MS = 24 * 3600 * 1000;

export class AnalyticsService {
  constructor(
    private readonly read: AnalyticsReadModel,
    private readonly curriculum: CurriculumRepository,
    private readonly clock: Clock,
  ) {}

  /**
   * Fortschritt je Themengebiet. Status: neu (nie geübt), ueben (< 60 % der letzten Antworten),
   * fast (60–85 % oder zu wenige Antworten), sicher (≥ 85 % bei mindestens 5 Antworten).
   */
  async topics(userId: string, schoolType: string | null): Promise<TopicProgressDto> {
    const rows = await this.read.topics(userId, schoolType);
    return {
      topics: rows
        .filter((r) => r.tasks > 0)
        .map((r) => {
          const accuracy = r.maxScore > 0 ? r.score / r.maxScore : null;
          const recent = r.recentMax > 0 ? r.recentScore / r.recentMax : null;
          const status =
            recent === null
              ? 'neu'
              : recent < 0.6
                ? 'ueben'
                : recent >= 0.85 && r.answers >= 5
                  ? 'sicher'
                  : 'fast';
          return {
            topic: r.topic,
            tasks: r.tasks,
            attempted: r.attempted,
            answers: r.answers,
            accuracy,
            recent,
            lastAnsweredAt: r.lastAnsweredAt?.toISOString() ?? null,
            status,
          } as const;
        })
        .sort((a, b) => a.topic.localeCompare(b.topic, 'de')),
    };
  }

  /** Kompetenzen der eigenen Klausur; bei BHS nur Teil A und der eigene Teil-B-Cluster. */
  async competencesOf(exam: string, cluster: string | null = null): Promise<CatalogCompetence[]> {
    const catalog = await this.curriculum.findCatalog(exam);
    if (!catalog) return [];
    return catalog.areas.flatMap((a) =>
      a.chapters.flatMap((ch) =>
        ch.competences
          .filter((c) => !c.cluster || c.cluster === cluster)
          .map((c) => ({
            code: c.code,
            description: c.description,
            area: a.code,
            chapter: ch.code,
            minGrade: c.minGrade,
            requires: c.requires,
          })),
      ),
    );
  }

  /** Fortschritt pro Kompetenz – Grundlage für Dashboard, Empfehlungen und Lehrkräfte-Ansichten. */
  progress(
    competences: readonly CatalogCompetence[],
    rows: readonly MasteryRow[],
  ): CompetenceProgress[] {
    const byCode = new Map(rows.map((r) => [r.competenceCode, r]));
    return competences.map((c) => {
      const r = byCode.get(c.code);
      return {
        code: c.code,
        description: c.description,
        area: c.area,
        mastery: r && r.evidence > 0 ? masteryProbability(r) : null,
        evidence: r?.evidence ?? 0,
        attempts: r?.attempts ?? 0,
        correct: r?.correct ?? 0,
        due: r?.due?.toISOString() ?? null,
        uncertain: (r?.evidence ?? 0) < MASTERY_CONFIG.coverageEvidence,
      };
    });
  }

  async dashboard(
    userId: string,
    exam: string,
    cluster: string | null = null,
  ): Promise<DashboardDto> {
    const now = this.clock.now();
    const competences = await this.competencesOf(exam, cluster);
    const rows = await this.read.mastery(userId);
    const mastery = new Map(rows.map((r) => [r.competenceCode, r]));
    // Gewichte: jeder Inhaltsbereich zählt gleich viel (ADR-0008, Startkonfiguration)
    const areaSize = new Map<string, number>();
    for (const c of competences) areaSize.set(c.area, (areaSize.get(c.area) ?? 0) + 1);
    const weights = competences.map((c) => ({
      code: c.code,
      area: c.area,
      weight: 1 / areaSize.get(c.area)!,
    }));
    const readiness = computeReadiness(
      weights,
      mastery,
      await this.read.simulationShare(userId, new Date(now.getTime() - 30 * DAY_MS)),
    );

    const since = viennaDay(new Date(now.getTime() - 29 * DAY_MS));
    const activityRows = new Map((await this.read.activity(userId, since)).map((a) => [a.day, a]));
    const activity = Array.from({ length: 30 }, (_, i) => {
      const day = viennaDay(new Date(now.getTime() - (29 - i) * DAY_MS));
      const a = activityRows.get(day);
      return {
        day,
        answers: a?.answers ?? 0,
        correct: a?.correct ?? 0,
        minutes: Math.round((a?.durationMs ?? 0) / 60000),
      };
    });

    const progress = this.progress(competences, rows);
    return {
      exam,
      readiness: {
        overall: readiness.overall,
        practiced: readiness.practiced,
        total: readiness.total,
        byArea: readiness.byArea.map((a) => ({
          area: a.area,
          value: a.value,
          practiced: a.practiced,
          total: a.total,
        })),
        simulationShare: readiness.simulationShare,
        explanation: [...readiness.explanation],
      },
      competences: progress,
      activity,
      totals: {
        answers: activity.reduce((s, a) => s + a.answers, 0),
        correct: activity.reduce((s, a) => s + a.correct, 0),
        minutes: activity.reduce((s, a) => s + a.minutes, 0),
        activeDays: activity.filter((a) => a.answers > 0).length,
      },
      dueCount: progress.filter((p) => p.due && new Date(p.due) <= now).length,
    };
  }

  /** Fällige Kompetenzen für den Wiederholungsmodus (FSRS), älteste zuerst. */
  async dueCompetences(userId: string): Promise<string[]> {
    const now = this.clock.now();
    return (await this.read.mastery(userId))
      .filter((r) => r.due && r.due <= now)
      .sort((a, b) => a.due!.getTime() - b.due!.getTime())
      .map((r) => r.competenceCode);
  }
}
