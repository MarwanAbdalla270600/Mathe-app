import type { CatalogDto, TheoryDto } from '@mmp/contracts';
import {
  type Database,
  catalogs,
  chapters,
  competences,
  contentAreas,
  prerequisites,
  theory,
} from '@mmp/db';
import { and, asc, desc, eq, inArray } from 'drizzle-orm';
import { alias } from 'drizzle-orm/pg-core';
import type { CurriculumRepository } from '../application/ports.js';

export const createDrizzleCurriculumRepository = (db: Database): CurriculumRepository => {
  const cache = new Map<string, CatalogDto>();
  return {
    async findTheory(exam, chapter) {
      const [row] = await db
        .select({ d: theory.document })
        .from(theory)
        .where(and(eq(theory.exam, exam), eq(theory.chapter, chapter)));
      return row ? (row.d as TheoryDto) : null;
    },
    async listCatalogs() {
      return db
        .select({ exam: catalogs.exam, version: catalogs.version, title: catalogs.title })
        .from(catalogs)
        .orderBy(asc(catalogs.exam));
    },

    async findCatalog(exam) {
      const cached = cache.get(exam);
      if (cached) return cached;
      const [catalog] = await db
        .select()
        .from(catalogs)
        .where(eq(catalogs.exam, exam))
        .orderBy(desc(catalogs.createdAt))
        .limit(1);
      if (!catalog) return null;
      const rows = await db
        .select({ area: contentAreas, chapter: chapters, competence: competences })
        .from(contentAreas)
        .innerJoin(chapters, eq(chapters.contentAreaId, contentAreas.id))
        .innerJoin(competences, eq(competences.chapterId, chapters.id))
        .where(eq(contentAreas.catalogId, catalog.id))
        .orderBy(asc(contentAreas.sortOrder), asc(chapters.sortOrder), asc(competences.sortOrder));
      const required = alias(competences, 'required');
      const prereqRows = await db
        .select({ competenceId: prerequisites.competenceId, code: required.code })
        .from(prerequisites)
        .innerJoin(required, eq(required.id, prerequisites.requiresCompetenceId));
      const requires = new Map<string, string[]>();
      for (const r of prereqRows)
        requires.set(r.competenceId, [...(requires.get(r.competenceId) ?? []), r.code]);

      const dto: CatalogDto = {
        exam: catalog.exam,
        version: catalog.version,
        title: catalog.title,
        sourceUrl: catalog.sourceUrl,
        areas: [],
      };
      for (const row of rows) {
        let area = dto.areas.find((a) => a.code === row.area.code);
        if (!area)
          dto.areas.push((area = { code: row.area.code, name: row.area.name, chapters: [] }));
        let chapter = area.chapters.find((ch) => ch.code === row.chapter.code);
        if (!chapter)
          area.chapters.push(
            (chapter = { code: row.chapter.code, title: row.chapter.title, competences: [] }),
          );
        chapter.competences.push({
          code: row.competence.code,
          description: row.competence.description,
          minGrade: row.competence.minGrade,
          maxGrade: row.competence.maxGrade,
          cluster: row.competence.cluster,
          requires: requires.get(row.competence.id) ?? [],
        });
      }
      cache.set(exam, dto);
      return dto;
    },

    async describeCompetences(codes) {
      if (codes.length === 0) return new Map();
      const rows = await db
        .select({
          code: competences.code,
          description: competences.description,
          area: contentAreas.code,
        })
        .from(competences)
        .innerJoin(chapters, eq(chapters.id, competences.chapterId))
        .innerJoin(contentAreas, eq(contentAreas.id, chapters.contentAreaId))
        .where(inArray(competences.code, [...codes]));
      return new Map(rows.map((r) => [r.code, { description: r.description, area: r.area }]));
    },
  };
};
