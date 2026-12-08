import { masteryProbability } from '@mmp/domain';
import type { AnalyticsReadModel } from '../../analytics/index.js';
import type { CurriculumRepository } from '../../curriculum/index.js';
import type { LearnerInsights } from '../application/ports.js';

/** Adapter: Classroom liest abgeleitete Lerndaten nur über die öffentliche Schnittstelle von Analytics. */
export const analyticsInsights = (
  read: AnalyticsReadModel,
  curriculum: CurriculumRepository,
): LearnerInsights => ({
  async lastActiveDay(userId) {
    const rows = await read.activity(userId, '2000-01-01');
    return rows.at(-1)?.day ?? null;
  },
  async answersSince(userId, sinceDay) {
    return (await read.activity(userId, sinceDay)).reduce((s, a) => s + a.answers, 0);
  },
  async mastery(userId) {
    return new Map(
      (await read.mastery(userId))
        .filter((r) => r.evidence > 0)
        .map((r) => [r.competenceCode, masteryProbability(r)]),
    );
  },
  async describe(codes) {
    const described = await curriculum.describeCompetences(codes);
    return new Map([...described].map(([code, d]) => [code, d.description]));
  },
});
