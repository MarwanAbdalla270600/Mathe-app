import { describe, expect, it } from 'vitest';
import { FeedbackService, type FeedbackRepository, type NewFeedback } from './feedback-service.js';

const fakeRepo = () => {
  const created: NewFeedback[] = [];
  const repo: FeedbackRepository = {
    create: async (f) => void created.push(f),
    list: async () => [],
    setStatus: async (id) => id === 'x',
    delete: async (id) => id === 'x',
  };
  return { repo, created };
};

describe('FeedbackService', () => {
  it('speichert Rückmeldung mit Konto, normalisiertem Pfad und gekürztem User-Agent', async () => {
    const { repo, created } = fakeRepo();
    await new FeedbackService(repo).submit(
      'u1',
      { category: 'task', message: 'Lösung stimmt nicht', path: 'aufgaben/1?v=3', variant: 3 },
      'A'.repeat(500),
    );
    expect(created[0]).toMatchObject({ userId: 'u1', path: '/aufgaben/1?v=3', variant: 3 });
    expect(created[0]!.userAgent).toHaveLength(300);
  });

  it('macht aus „//fremde-seite“ einen Pfad innerhalb der App', async () => {
    const { repo, created } = fakeRepo();
    await new FeedbackService(repo).submit(
      'u1',
      { category: 'idea', message: 'abc', path: '//evil.example/x' },
      null,
    );
    expect(created[0]!.path).toBe('/evil.example/x');
  });

  it('meldet unbekannte Rückmeldungen beim Ändern und Löschen', async () => {
    const service = new FeedbackService(fakeRepo().repo);
    expect(await service.setStatus('y', 'done')).toBe(false);
    expect(await service.delete('x')).toBe(true);
  });
});
