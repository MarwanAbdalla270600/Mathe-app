import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  AssignmentDtoSchema,
  ClassDetailDtoSchema,
  ClassDtoSchema,
  CreateAssignmentSchema,
  CreateClassSchema,
  JoinClassSchema,
  ProblemDetailsSchema,
  StudentClassDtoSchema,
} from '@mmp/contracts';
import type { Context } from 'hono';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import { requireAuth, requirePermission } from '../../identity/index.js';
import type { ClassroomError, ClassroomService } from '../application/classroom-service.js';

const problemContent = { 'application/problem+json': { schema: ProblemDetailsSchema } };
const errors = {
  404: { description: 'Nicht gefunden', content: problemContent },
  409: { description: 'Nicht möglich', content: problemContent },
};
const json = <T extends z.ZodType>(schema: T, description: string) => ({
  description,
  content: { 'application/json': { schema } },
});
const body = <T extends z.ZodType>(schema: T) => ({
  body: { content: { 'application/json': { schema } }, required: true },
});
const ClassParams = z.object({ id: z.uuid() });
const tags = ['Classroom'];

const r = {
  list: createRoute({
    method: 'get',
    path: '/api/v1/classroom/classes',
    tags,
    summary: 'Eigene Klassen (Lehrkraft)',
    responses: { 200: json(z.array(ClassDtoSchema), 'Klassen') },
  }),
  create: createRoute({
    method: 'post',
    path: '/api/v1/classroom/classes',
    tags,
    summary: 'Klasse anlegen',
    request: body(CreateClassSchema),
    responses: { 201: json(ClassDtoSchema, 'Angelegt') },
  }),
  detail: createRoute({
    method: 'get',
    path: '/api/v1/classroom/classes/{id}',
    tags,
    summary: 'Klasse mit Mitgliedern, Aufträgen und anonymisierter Auswertung',
    request: { params: ClassParams },
    responses: { 200: json(ClassDetailDtoSchema, 'Klasse'), ...errors },
  }),
  code: createRoute({
    method: 'post',
    path: '/api/v1/classroom/classes/{id}/join-code',
    tags,
    summary: 'Neuen Beitrittscode erzeugen',
    request: { params: ClassParams },
    responses: { 200: json(ClassDtoSchema, 'Neuer Code'), ...errors },
  }),
  archive: createRoute({
    method: 'post',
    path: '/api/v1/classroom/classes/{id}/archive',
    tags,
    summary: 'Klasse archivieren',
    request: { params: ClassParams },
    responses: { 204: { description: 'Archiviert' }, ...errors },
  }),
  removeMember: createRoute({
    method: 'delete',
    path: '/api/v1/classroom/classes/{id}/members/{studentId}',
    tags,
    summary: 'Mitglied entfernen',
    request: { params: z.object({ id: z.uuid(), studentId: z.uuid() }) },
    responses: { 204: { description: 'Entfernt' }, ...errors },
  }),
  assign: createRoute({
    method: 'post',
    path: '/api/v1/classroom/classes/{id}/assignments',
    tags,
    summary: 'Auftrag erteilen',
    request: { params: ClassParams, ...body(CreateAssignmentSchema) },
    responses: { 201: json(AssignmentDtoSchema, 'Erteilt'), ...errors },
  }),
  unassign: createRoute({
    method: 'delete',
    path: '/api/v1/classroom/assignments/{id}',
    tags,
    summary: 'Auftrag löschen',
    request: { params: ClassParams },
    responses: { 204: { description: 'Gelöscht' }, ...errors },
  }),
  mine: createRoute({
    method: 'get',
    path: '/api/v1/classroom/my-classes',
    tags,
    summary: 'Meine Klassen und Aufträge (Schüler:in)',
    responses: { 200: json(z.array(StudentClassDtoSchema), 'Klassen') },
  }),
  join: createRoute({
    method: 'post',
    path: '/api/v1/classroom/my-classes',
    tags,
    summary: 'Mit Code einer Klasse beitreten',
    request: body(JoinClassSchema),
    responses: { 200: json(StudentClassDtoSchema, 'Beigetreten'), ...errors },
  }),
  leave: createRoute({
    method: 'delete',
    path: '/api/v1/classroom/my-classes/{id}',
    tags,
    summary: 'Klasse verlassen',
    request: { params: ClassParams },
    responses: { 204: { description: 'Verlassen' } },
  }),
};

const fail = (c: Context<AppEnv>, e: ClassroomError) =>
  e.code === 'klasse-archiviert'
    ? problem(c, 409, e.code, e.message)
    : problem(c, 404, e.code, e.message);

export const classroomRoutes = (classroom: ClassroomService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/classroom/*', requireAuth);
  app.use('/api/v1/classroom/classes', requirePermission('classroom:manage'));
  app.use('/api/v1/classroom/classes/*', requirePermission('classroom:manage'));
  app.use('/api/v1/classroom/assignments/*', requirePermission('classroom:manage'));
  app.use('/api/v1/classroom/my-classes', requirePermission('classroom:join'));
  app.use('/api/v1/classroom/my-classes/*', requirePermission('classroom:join'));

  return app
    .openapi(r.list, async (c) => c.json(await classroom.classesOf(c.get('user')!), 200))
    .openapi(r.create, async (c) =>
      c.json(await classroom.createClass(c.get('user')!, c.req.valid('json')), 201),
    )
    .openapi(r.detail, async (c) => {
      const res = await classroom.detail(c.get('user')!, c.req.valid('param').id);
      c.header('Cache-Control', 'private, no-store');
      return res.ok ? c.json(res.value, 200) : fail(c, res.error);
    })
    .openapi(r.code, async (c) => {
      const res = await classroom.regenerateCode(c.get('user')!, c.req.valid('param').id);
      return res.ok ? c.json(res.value, 200) : fail(c, res.error);
    })
    .openapi(r.archive, async (c) => {
      const res = await classroom.archive(c.get('user')!, c.req.valid('param').id);
      return res.ok ? c.body(null, 204) : fail(c, res.error);
    })
    .openapi(r.removeMember, async (c) => {
      const { id, studentId } = c.req.valid('param');
      const res = await classroom.removeMember(c.get('user')!, id, studentId);
      return res.ok ? c.body(null, 204) : fail(c, res.error);
    })
    .openapi(r.assign, async (c) => {
      const res = await classroom.createAssignment(
        c.get('user')!,
        c.req.valid('param').id,
        c.req.valid('json'),
      );
      return res.ok ? c.json(res.value, 201) : fail(c, res.error);
    })
    .openapi(r.unassign, async (c) => {
      const res = await classroom.deleteAssignment(c.get('user')!, c.req.valid('param').id);
      return res.ok ? c.body(null, 204) : fail(c, res.error);
    })
    .openapi(r.mine, async (c) => c.json(await classroom.myClasses(c.get('user')!), 200))
    .openapi(r.join, async (c) => {
      const res = await classroom.join(c.get('user')!, c.req.valid('json').code);
      return res.ok ? c.json(res.value, 200) : fail(c, res.error);
    })
    .openapi(r.leave, async (c) => {
      await classroom.leave(c.get('user')!, c.req.valid('param').id);
      return c.body(null, 204);
    });
};
