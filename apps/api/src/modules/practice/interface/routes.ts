import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  AnswerResultDtoSchema,
  PracticeSessionDtoSchema,
  ProblemDetailsSchema,
  SessionSummaryDtoSchema,
  StartSessionSchema,
  SubmitAnswerSchema,
  SyncAnswersSchema,
  SyncResultDtoSchema,
} from '@mmp/contracts';
import type { Context } from 'hono';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import { type ProfileService, requireAuth, requireLearningAccess } from '../../identity/index.js';
import type { PracticeError, PracticeService } from '../application/practice-service.js';

const problemContent = { 'application/problem+json': { schema: ProblemDetailsSchema } };
const json = <T extends z.ZodType>(schema: T, description: string) => ({
  description,
  content: { 'application/json': { schema } },
});
const errors = {
  404: { description: 'Nicht gefunden', content: problemContent },
  409: { description: 'Konflikt', content: problemContent },
};
const SessionParams = z.object({ id: z.uuid() });

const startRoute = createRoute({
  method: 'post',
  path: '/api/v1/practice/sessions',
  tags: ['Practice'],
  summary: 'Übungseinheit starten (Aufgaben nach Kompetenz, Inhaltsbereich oder gemischt)',
  request: {
    body: { content: { 'application/json': { schema: StartSessionSchema } }, required: true },
  },
  responses: { 201: json(PracticeSessionDtoSchema, 'Gestartet'), ...errors },
});

const getSessionRoute = createRoute({
  method: 'get',
  path: '/api/v1/practice/sessions/{id}',
  tags: ['Practice'],
  summary: 'Übungseinheit fortsetzen',
  request: { params: SessionParams },
  responses: { 200: json(PracticeSessionDtoSchema, 'Sitzung'), ...errors },
});

const completeRoute = createRoute({
  method: 'post',
  path: '/api/v1/practice/sessions/{id}/complete',
  tags: ['Practice'],
  summary: 'Übungseinheit abschließen und Zusammenfassung abrufen',
  request: { params: SessionParams },
  responses: { 200: json(SessionSummaryDtoSchema, 'Zusammenfassung'), ...errors },
});

const answerRoute = createRoute({
  method: 'post',
  path: '/api/v1/practice/answers',
  tags: ['Practice'],
  summary: 'Antwort abgeben – idempotent über die vom Client erzeugte ID',
  request: {
    body: { content: { 'application/json': { schema: SubmitAnswerSchema } }, required: true },
  },
  responses: {
    200: json(AnswerResultDtoSchema, 'Bewertung'),
    ...errors,
  },
});

const syncRoute = createRoute({
  method: 'post',
  path: '/api/v1/practice/answers/sync',
  tags: ['Practice'],
  summary: 'Offline gesammelte Antworten nachreichen (ADR-0011)',
  request: {
    body: { content: { 'application/json': { schema: SyncAnswersSchema } }, required: true },
  },
  responses: { 200: json(SyncResultDtoSchema, 'Ergebnisse pro Antwort') },
});

const STATUS: Record<PracticeError['code'], 404 | 409> = {
  'aufgabe-nicht-gefunden': 404,
  'teilaufgabe-nicht-gefunden': 404,
  'sitzung-nicht-gefunden': 404,
  'keine-aufgaben': 404,
  'antwort-gehoert-anderem-konto': 409,
};
const fail = (c: Context<AppEnv>, e: PracticeError) =>
  STATUS[e.code] === 409 ? problem(c, 409, e.code, e.message) : problem(c, 404, e.code, e.message);

export const practiceRoutes = (practice: PracticeService, profiles: ProfileService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/practice/*', requireAuth, requireLearningAccess(profiles));
  return app
    .openapi(startRoute, async (c) => {
      const user = c.get('user')!;
      const me = await profiles.getMe(user.id);
      const r = await practice.startSession(
        user.id,
        me?.profile.schoolType ?? null,
        c.req.valid('json'),
      );
      return r.ok ? c.json(r.value, 201) : fail(c, r.error);
    })
    .openapi(getSessionRoute, async (c) => {
      const r = await practice.getSession(c.get('user')!.id, c.req.valid('param').id);
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    })
    .openapi(completeRoute, async (c) => {
      const r = await practice.completeSession(c.get('user')!.id, c.req.valid('param').id);
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    })
    .openapi(answerRoute, async (c) => {
      const r = await practice.submitAnswer(c.get('user')!.id, c.req.valid('json'));
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    })
    .openapi(syncRoute, async (c) => {
      return c.json(
        await practice.syncAnswers(c.get('user')!.id, c.req.valid('json').answers),
        200,
      );
    });
};
