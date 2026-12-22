import { z } from 'zod';

export const CompetenceProgressSchema = z.object({
  code: z.string(),
  description: z.string(),
  area: z.string(),
  /** 0–1, `null` = noch nicht geübt */
  mastery: z.number().nullable(),
  evidence: z.number(),
  attempts: z.number().int(),
  correct: z.number().int(),
  due: z.string().nullable(),
  /** Wenig Daten → Wert noch unsicher */
  uncertain: z.boolean(),
});

export const DashboardDtoSchema = z
  .object({
    exam: z.string(),
    readiness: z.object({
      overall: z.number(),
      practiced: z.number().int(),
      total: z.number().int(),
      byArea: z.array(
        z.object({
          area: z.string(),
          value: z.number(),
          practiced: z.number().int(),
          total: z.number().int(),
        }),
      ),
      simulationShare: z.number().nullable(),
      explanation: z.array(z.string()),
    }),
    competences: z.array(CompetenceProgressSchema),
    activity: z.array(
      z.object({
        day: z.string(),
        answers: z.number().int(),
        correct: z.number().int(),
        minutes: z.number(),
      }),
    ),
    totals: z.object({
      answers: z.number().int(),
      correct: z.number().int(),
      minutes: z.number(),
      activeDays: z.number().int(),
    }),
    dueCount: z.number().int(),
  })
  .meta({ id: 'Dashboard' });

export const RecommendationSchema = z
  .object({
    kind: z.enum(['review', 'weakness', 'next', 'simulation', 'start']),
    title: z.string(),
    reason: z.string(),
    competence: z.string().nullable(),
    action: z.object({
      type: z.enum(['practice', 'review', 'simulation', 'learn']),
      competence: z.string().nullable(),
    }),
  })
  .meta({ id: 'Recommendation' });

export const StudyPlanSchema = z
  .object({
    maturaDate: z.string().nullable(),
    weeklyMinutes: z.number().int(),
    assumptions: z.array(z.string()),
    weeks: z.array(
      z.object({
        weekStart: z.string(),
        label: z.string(),
        minutes: z.number().int(),
        focus: z.array(z.object({ code: z.string(), description: z.string() })),
        activities: z.array(z.string()),
      }),
    ),
  })
  .meta({ id: 'StudyPlan' });

export const TutorRequestSchema = z
  .object({
    taskId: z.uuid(),
    subtaskId: z.string().max(20),
    /** Seed der angezeigten Variante, damit der Tutor dieselben Zahlen sieht */
    variant: z.number().int().min(0).max(4294967295).optional(),
    question: z.string().trim().min(3).max(800),
  })
  .meta({ id: 'TutorRequest' });

export const TutorAnswerSchema = z
  .object({ answer: z.string(), disclaimer: z.string() })
  .meta({ id: 'TutorAnswer' });

/** Fortschritt je Themengebiet (z. B. „Kurvendiskussion“) – verständlicher als Kompetenzcodes. */
export const TopicProgressSchema = z.object({
  topic: z.string(),
  /** Aufgaben zu diesem Thema für den eigenen Schultyp */
  tasks: z.number().int(),
  /** davon mindestens einmal bearbeitet */
  attempted: z.number().int(),
  /** beantwortete Teilaufgaben */
  answers: z.number().int(),
  /** Anteil der erreichten Punkte (0–1), null = noch nicht geübt */
  accuracy: z.number().nullable(),
  /** Trefferquote der letzten 10 Antworten (0–1), null = noch nicht geübt */
  recent: z.number().nullable(),
  lastAnsweredAt: z.string().nullable(),
  /** neu | ueben | fast | sicher */
  status: z.enum(['neu', 'ueben', 'fast', 'sicher']),
});
export const TopicProgressDtoSchema = z
  .object({ topics: z.array(TopicProgressSchema) })
  .meta({ id: 'TopicProgress' });

export type DashboardDto = z.infer<typeof DashboardDtoSchema>;
export type TopicProgress = z.infer<typeof TopicProgressSchema>;
export type TopicProgressDto = z.infer<typeof TopicProgressDtoSchema>;
export type CompetenceProgress = z.infer<typeof CompetenceProgressSchema>;
export type Recommendation = z.infer<typeof RecommendationSchema>;
export type StudyPlan = z.infer<typeof StudyPlanSchema>;
export type TutorRequest = z.infer<typeof TutorRequestSchema>;
export type TutorAnswer = z.infer<typeof TutorAnswerSchema>;

const LearningStageSchema = z.enum(['verstehen', 'grundlagen', 'matura', 'anwenden', 'sicher']);
const LearningLevelSchema = z.enum(['basis', 'matura', 'anwenden']);

/** Lernpfad (ADR-0022): Stufe je Grundkompetenz und der nächste sinnvolle Schritt */
export const LearningPathSchema = z
  .object({
    exam: z.string(),
    /** breite: erst alle Grundkompetenzen auf Matura-Niveau, tiefe: Textaufgaben für die bessere Note */
    phase: z.enum(['breite', 'tiefe']),
    /** Anteil der Grundkompetenzen mindestens auf Stufe „anwenden“ (0–1) */
    passCoverage: z.number(),
    next: z
      .object({
        competence: z.string(),
        description: z.string(),
        chapter: z.string(),
        stage: LearningStageSchema,
        level: LearningLevelSchema,
        reason: z.string(),
      })
      .nullable(),
    areas: z.array(
      z.object({
        area: z.string(),
        competences: z.array(
          z.object({
            code: z.string(),
            description: z.string(),
            chapter: z.string(),
            stage: LearningStageSchema,
            mastery: z.number().nullable(),
            /** Voraussetzungen noch nicht auf Matura-Niveau */
            locked: z.boolean(),
          }),
        ),
      }),
    ),
  })
  .meta({ id: 'LearningPath' });

export type LearningPath = z.infer<typeof LearningPathSchema>;
