import type { EventConsumer } from '../../../shared/events/outbox-dispatcher.js';
import type { ClassroomService } from '../application/classroom-service.js';

interface SessionCompleted {
  readonly userId: string;
  readonly assignmentId: string | null;
  readonly answered: number;
  readonly score: number;
  readonly maxScore: number;
  readonly completedAt: string;
}

/** Abgeschlossene Übungseinheiten zu einem Auftrag → Auftragsfortschritt (idempotent per Upsert). */
export const createAssignmentConsumer = (classroom: ClassroomService): EventConsumer => ({
  name: 'classroom',
  types: ['practice.session_completed'],
  async handle(event) {
    const p = event.payload as SessionCompleted;
    if (p.assignmentId) await classroom.recordCompletion({ ...p, assignmentId: p.assignmentId });
  },
});
