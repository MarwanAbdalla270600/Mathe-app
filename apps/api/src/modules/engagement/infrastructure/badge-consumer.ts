import type { EventConsumer } from '../../../shared/events/outbox-dispatcher.js';
import type { EngagementService } from '../application/engagement-service.js';

/**
 * Prüft nach jeder Antwort bzw. Simulation die Abzeichen. Läuft nach dem Analytics-Projektor
 * (Reihenfolge der Konsumenten) und liest dessen abgeleitete Daten. Idempotent.
 */
export const createBadgeConsumer = (
  engagement: EngagementService,
  totalAreasFor: (userId: string) => Promise<number>,
): EventConsumer => ({
  name: 'engagement',
  types: ['practice.answer_recorded', 'practice.session_completed', 'assessment.simulation_graded'],
  async handle(event) {
    const userId = (event.payload as { userId: string }).userId;
    await engagement.evaluateBadges(userId, await totalAreasFor(userId));
  },
});
