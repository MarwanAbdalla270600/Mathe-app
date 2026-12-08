import type { EngagementDto } from '@mmp/contracts';
import { BADGES, type EngagementStats, computeStreak, earnedBadges } from '@mmp/domain';
import type { Clock } from '../../../shared/clock.js';
import { viennaDay } from '../../analytics/index.js';

export interface EngagementRepository {
  activeDays(userId: string): Promise<string[]>;
  todayAnswers(userId: string, day: string): Promise<number>;
  stats(userId: string, totalAreas: number): Promise<Omit<EngagementStats, 'longestStreak'>>;
  badges(userId: string): Promise<Map<string, Date>>;
  award(userId: string, badgeIds: readonly string[]): Promise<string[]>;
}

export interface EngagementProfile {
  readonly dailyGoal: number | null;
  readonly remindersEnabled: boolean;
  readonly totalAreas: number;
}

export const DEFAULT_DAILY_GOAL = 5;

export class EngagementService {
  constructor(
    private readonly repo: EngagementRepository,
    private readonly clock: Clock,
  ) {}

  async overview(userId: string, profile: EngagementProfile): Promise<EngagementDto> {
    const today = viennaDay(this.clock.now());
    const streak = computeStreak(await this.repo.activeDays(userId), today);
    const earned = await this.repo.badges(userId);
    return {
      streak,
      dailyGoal: profile.dailyGoal ?? DEFAULT_DAILY_GOAL,
      today: { answers: await this.repo.todayAnswers(userId, today) },
      badges: BADGES.map((b) => ({
        id: b.id,
        title: b.title,
        description: b.description,
        icon: b.icon,
        earnedAt: earned.get(b.id)?.toISOString() ?? null,
      })),
      remindersEnabled: profile.remindersEnabled,
    };
  }

  /** Prüft alle Abzeichen-Regeln und vergibt neue (idempotent). */
  async evaluateBadges(userId: string, totalAreas: number): Promise<string[]> {
    const today = viennaDay(this.clock.now());
    const streak = computeStreak(await this.repo.activeDays(userId), today);
    const stats = { ...(await this.repo.stats(userId, totalAreas)), longestStreak: streak.longest };
    return this.repo.award(userId, earnedBadges(stats));
  }
}
