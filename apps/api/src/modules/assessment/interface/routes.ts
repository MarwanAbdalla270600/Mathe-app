import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  BlueprintDtoSchema,
  ProblemDetailsSchema,
  SaveAnswersSchema,
  PrintExamDtoSchema,
  PrintExamRequestSchema,
  SelfAssessSchema,
  SimulationDtoSchema,
  SimulationSummaryDtoSchema,
  StartSimulationSchema,
  SubmitSimulationSchema,
} from '@mmp/contracts';
import { bhsClusterOf, isSchoolType, maturaExamFor } from '@mmp/domain';
import type { Context } from 'hono';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import { type ProfileService, requireAuth, requireLearningAccess } from '../../identity/index.js';
import type { AssessmentError, AssessmentService } from '../application/assessment-service.js';

const problemContent = { 'application/problem+json': { schema: ProblemDetailsSchema } };
const errors = {
  404: { description: 'Nicht gefunden', content: problemContent },
  409: { description: 'Konflikt', content: problemContent },
  422: { description: 'Nicht möglich', content: problemContent },
};
const json = <T extends z.ZodType>(schema: T, description: string) => ({
  description,
  content: { 'application/json': { schema } },
});
const body = <T extends z.ZodType>(schema: T) => ({
  body: { content: { 'application/json': { schema } }, required: true },
});
const Params = z.object({ id: z.uuid() });
const tags = ['Assessment'];

const routes = {
  blueprints: createRoute({
    method: 'get',
    path: '/api/v1/assessment/blueprints',
    tags,
    summary: 'Verfügbare Simulationen',
    responses: { 200: json(z.array(BlueprintDtoSchema), 'Baupläne') },
  }),
  list: createRoute({
    method: 'get',
    path: '/api/v1/assessment/simulations',
    tags,
    summary: 'Eigene Simulationen (Verlauf)',
    responses: { 200: json(z.array(SimulationSummaryDtoSchema), 'Verlauf') },
  }),
  start: createRoute({
    method: 'post',
    path: '/api/v1/assessment/simulations',
    tags,
    summary: 'Simulation starten – die Zeit läuft ab sofort (Serverzeit)',
    request: body(StartSimulationSchema),
    responses: { 201: json(SimulationDtoSchema, 'Gestartet'), ...errors },
  }),
  get: createRoute({
    method: 'get',
    path: '/api/v1/assessment/simulations/{id}',
    tags,
    summary: 'Simulation fortsetzen bzw. Ergebnis ansehen',
    request: { params: Params },
    responses: { 200: json(SimulationDtoSchema, 'Simulation'), ...errors },
  }),
  save: createRoute({
    method: 'put',
    path: '/api/v1/assessment/simulations/{id}/answers',
    tags,
    summary: 'Zwischenstand speichern (optimistisches Sperren über revision)',
    request: { params: Params, ...body(SaveAnswersSchema) },
    responses: { 200: json(z.object({ revision: z.number().int() }), 'Gespeichert'), ...errors },
  }),
  submit: createRoute({
    method: 'post',
    path: '/api/v1/assessment/simulations/{id}/submit',
    tags,
    summary: 'Abgeben und bewerten',
    request: { params: Params, ...body(SubmitSimulationSchema) },
    responses: { 200: json(SimulationDtoSchema, 'Bewertet'), ...errors },
  }),
  selfAssess: createRoute({
    method: 'post',
    path: '/api/v1/assessment/simulations/{id}/self-assessment',
    tags,
    summary: 'Offene Antworten selbst einschätzen',
    request: { params: Params, ...body(SelfAssessSchema) },
    responses: { 200: json(SimulationDtoSchema, 'Neu bewertet'), ...errors },
  }),
  print: createRoute({
    method: 'post',
    path: '/api/v1/assessment/print',
    tags,
    summary: 'Eigene Klausur zum Ausdrucken (freie Antworten) samt Lösungsteil',
    request: body(PrintExamRequestSchema),
    responses: { 200: json(PrintExamDtoSchema, 'Klausur'), ...errors },
  }),
};

const STATUS: Record<AssessmentError['code'], 404 | 409 | 422> = {
  'bauplan-nicht-gefunden': 404,
  'simulation-nicht-gefunden': 404,
  'zu-wenige-aufgaben': 422,
  'ungueltige-auswahl': 422,
  'zeit-abgelaufen': 409,
  'bereits-abgegeben': 409,
  'nicht-abgegeben': 409,
  konflikt: 409,
};
const fail = (c: Context<AppEnv>, e: AssessmentError) => {
  const status = STATUS[e.code];
  return status === 404
    ? problem(c, 404, e.code, e.message)
    : status === 409
      ? problem(c, 409, e.code, e.message)
      : problem(c, 422, e.code, e.message);
};

export const assessmentRoutes = (assessment: AssessmentService, profiles: ProfileService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/assessment/*', requireAuth, requireLearningAccess(profiles));
  const schoolType = async (userId: string) => {
    const st = (await profiles.getMe(userId))?.profile.schoolType ?? null;
    return st && isSchoolType(st) ? st : null;
  };
  return app
    .openapi(routes.blueprints, async (c) => {
      const st = await schoolType(c.get('user')!.id);
      return c.json(await assessment.blueprints(st ? maturaExamFor(st) : 'AHS_MATHEMATIK'), 200);
    })
    .openapi(routes.list, async (c) => c.json(await assessment.list(c.get('user')!.id), 200))
    .openapi(routes.start, async (c) => {
      const user = c.get('user')!;
      const { blueprintId, custom } = c.req.valid('json');
      const st = await schoolType(user.id);
      const r = await assessment.start(user.id, blueprintId, st, bhsClusterOf(st), custom);
      return r.ok ? c.json(r.value, 201) : fail(c, r.error);
    })
    .openapi(routes.get, async (c) => {
      const r = await assessment.get(c.get('user')!.id, c.req.valid('param').id);
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    })
    .openapi(routes.save, async (c) => {
      const { revision, answers } = c.req.valid('json');
      const r = await assessment.save(
        c.get('user')!.id,
        c.req.valid('param').id,
        revision,
        answers,
      );
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    })
    .openapi(routes.submit, async (c) => {
      const r = await assessment.submit(
        c.get('user')!.id,
        c.req.valid('param').id,
        c.req.valid('json').answers,
      );
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    })
    .openapi(routes.print, async (c) => {
      const { blueprintId, topics, counts } = c.req.valid('json');
      const st = await schoolType(c.get('user')!.id);
      const r = await assessment.print(blueprintId, st, bhsClusterOf(st), { topics, counts });
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    })
    .openapi(routes.selfAssess, async (c) => {
      const r = await assessment.selfAssess(
        c.get('user')!.id,
        c.req.valid('param').id,
        c.req.valid('json').assessments,
      );
      return r.ok ? c.json(r.value, 200) : fail(c, r.error);
    });
};
