import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import { CatalogDtoSchema, ProblemDetailsSchema } from '@mmp/contracts';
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
    params: z.object({ exam: z.enum(['AHS_MATHEMATIK', 'BHS_ANGEWANDTE_MATHEMATIK', 'SEK1']) }),
  },
  responses: {
    200: { description: 'Katalog', content: { 'application/json': { schema: CatalogDtoSchema } } },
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
    });
