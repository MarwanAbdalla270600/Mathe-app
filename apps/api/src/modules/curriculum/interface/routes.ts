import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import { CatalogDtoSchema, ProblemDetailsSchema, TheoryDtoSchema } from '@mmp/contracts';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import type { CurriculumRepository } from '../application/ports.js';

const listRoute = createRoute({
  method: 'get',
  path: '/api/v1/curriculum/catalogs',
  tags: ['Curriculum'],
  summary: 'Verfügbare Kompetenzkataloge',
  responses: {
    200: {
      description: 'Kataloge',
      content: {
        'application/json': {
          schema: z.array(z.object({ exam: z.string(), version: z.string(), title: z.string() })),
        },
      },
    },
  },
});

const catalogRoute = createRoute({
  method: 'get',
  path: '/api/v1/curriculum/catalogs/{exam}',
  tags: ['Curriculum'],
  summary: 'Kompetenzkatalog als Baum (Inhaltsbereich → Kapitel → Kompetenz)',
  request: {
    params: z.object({ exam: z.enum(['AHS_MATHEMATIK', 'BHS_ANGEWANDTE_MATHEMATIK']) }),
  },
  responses: {
    200: { description: 'Katalog', content: { 'application/json': { schema: CatalogDtoSchema } } },
    404: {
      description: 'Nicht gefunden',
      content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
    },
  },
});

const theoryRoute = createRoute({
  method: 'get',
  path: '/api/v1/curriculum/catalogs/{exam}/theory/{chapter}',
  tags: ['Curriculum'],
  summary: 'Lernmodul eines Kapitels: Theorie, Musterbeispiele, typische Fehler',
  request: {
    params: z.object({
      exam: z.enum(['AHS_MATHEMATIK', 'BHS_ANGEWANDTE_MATHEMATIK']),
      chapter: z.string().min(1).max(20),
    }),
  },
  responses: {
    200: { description: 'Lernmodul', content: { 'application/json': { schema: TheoryDtoSchema } } },
    404: {
      description: 'Nicht gefunden',
      content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
    },
  },
});

export const curriculumRoutes = (repo: CurriculumRepository) =>
  new OpenAPIHono<AppEnv>()
    .openapi(listRoute, async (c) => {
      c.header('Cache-Control', 'public, max-age=300');
      return c.json(await repo.listCatalogs(), 200);
    })
    .openapi(catalogRoute, async (c) => {
      const catalog = await repo.findCatalog(c.req.valid('param').exam);
      if (!catalog) return problem(c, 404, 'nicht-gefunden', 'Katalog nicht gefunden.');
      c.header('Cache-Control', 'public, max-age=300');
      return c.json(catalog, 200);
    })
    .openapi(theoryRoute, async (c) => {
      const { exam, chapter } = c.req.valid('param');
      const doc = await repo.findTheory(exam, chapter);
      if (!doc)
        return problem(c, 404, 'nicht-gefunden', 'Zu diesem Kapitel gibt es noch kein Lernmodul.');
      c.header('Cache-Control', 'public, max-age=300');
      return c.json(doc, 200);
    });
