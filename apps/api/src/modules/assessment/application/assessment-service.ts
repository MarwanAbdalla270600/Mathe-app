import type { Blueprint } from '@mmp/content';
import type {
  BlueprintDto,
  PrintExamDto,
  SimulationDto,
  SimulationItemResult,
  SimulationSummaryDto,
} from '@mmp/contracts';
import {
  type AnswerInput,
  type DomainError,
  type EquivalenceChecker,
  type GradingScheme,
  type Result,
  acceptsAnswers,
  deadlineFor,
  domainError,
  err,
  mustAutoSubmit,
  ok,
} from '@mmp/domain';
import type { Clock } from '../../../shared/clock.js';
import { openness, randomSeed, variantSeed } from '@mmp/content';
import {
  instantiate,
  type StoredTask,
  type TaskRepository,
  toLearnerTask,
  toPrintableTaskDto,
} from '../../content/index.js';
import { gradeSimulation } from './grade-simulation.js';
import type { AssessmentRepository, SimulationItem, SimulationRecord } from './ports.js';

export type AssessmentError = DomainError<
  | 'bauplan-nicht-gefunden'
  | 'simulation-nicht-gefunden'
  | 'zu-wenige-aufgaben'
  | 'ungueltige-auswahl'
  | 'zeit-abgelaufen'
  | 'bereits-abgegeben'
  | 'nicht-abgegeben'
  | 'konflikt'
>;

type SelfAssessment = 'correct' | 'partial' | 'incorrect';

/** Auswahl für eine eigene Klausur */
export interface CustomSelection {
  readonly topics: readonly string[];
  readonly counts: Readonly<Record<string, number>>;
}

/** Passt eine Kompetenz zu einem Thema? „AG“ → alle AG-Kompetenzen, „FA 1“ → FA 1.x, „FA 1.4“ genau. */
export const matchesTopic = (code: string, topic: string): boolean =>
  code === topic || code.startsWith(`${topic} `) || code.startsWith(`${topic}.`);

export class AssessmentService {
  constructor(
    private readonly repo: AssessmentRepository,
    private readonly tasks: TaskRepository,
    private readonly checker: EquivalenceChecker,
    private readonly clock: Clock,
    private readonly random: () => number = Math.random,
  ) {}

  /** Baupläne der eigenen Zentralmatura-Klausur. */
  async blueprints(exam: string): Promise<BlueprintDto[]> {
    const pairs = await this.repo.listBlueprints(exam);
    return pairs.map(({ blueprint, scheme }) => toBlueprintDto(blueprint, scheme));
  }

  async start(
    userId: string,
    blueprintId: string,
    schoolType: string | null,
    cluster: string | null = null,
    custom?: CustomSelection,
  ): Promise<Result<SimulationDto, AssessmentError>> {
    const found = await this.repo.findBlueprint(blueprintId);
    if (!found)
      return err(domainError('bauplan-nicht-gefunden', 'Diese Simulation gibt es nicht.'));
    if (found.blueprint.custom !== !!custom)
      return err(
        domainError(
          'ungueltige-auswahl',
          custom
            ? 'Für diese Simulation kann man keine Themen wählen.'
            : 'Bitte wähle Themen und die Anzahl der Aufgaben.',
        ),
      );
    if (custom) return this.startCustom(userId, found, schoolType, cluster, custom);
    const { blueprint } = found;

    const items: SimulationItem[] = [];
    for (const part of blueprint.parts) {
      const candidates = await this.tasks.list({
        format: part.format,
        schoolType: schoolType ?? undefined,
        examOnly: true,
      });
      // Teil B: nur Aufgaben aus dem eigenen Cluster
      const clusterArea = part.format === 'BHS_TEIL_B' && cluster ? `B-${cluster}` : null;
      const pool = clusterArea
        ? candidates.filter((t) => t.competenceCodes.some((c) => c.startsWith(`${clusterArea} `)))
        : candidates;
      const chosen = this.pick(pool, part.count, part.areas);
      // Zu wenige Teil-B-Aufgaben im eigenen Cluster: mit Teil-B-Aufgaben anderer Cluster auffüllen
      if (clusterArea && chosen.length < part.count)
        chosen.push(
          ...this.pick(
            candidates.filter((t) => !pool.includes(t)),
            part.count - chosen.length,
            [],
          ),
        );
      if (chosen.length < part.count) {
        return err(
          domainError(
            'zu-wenige-aufgaben',
            `Für „${part.label}“ gibt es erst ${chosen.length} von ${part.count} nötigen Aufgaben.`,
          ),
        );
      }
      items.push(...chosen.map((t) => ({ taskId: t.id, version: t.version, part: part.id })));
    }

    const now = this.clock.now();
    const sim = await this.repo.create({
      userId,
      blueprintId,
      gradingSchemeId: blueprint.gradingSchemeId,
      startedAt: now,
      deadline: deadlineFor(now, blueprint.durationMinutes),
      items,
      customBlueprint: null,
    });
    return ok(await this.toDto(sim, found));
  }

  /**
   * Eigene Klausur: nur Aufgaben, deren Kompetenzen zu den gewählten Themen passen. Gibt es
   * weniger Aufgaben als gewünscht, nehmen wir alle passenden; die Dauer folgt aus der
   * tatsächlichen Anzahl (Minuten je Aufgabe wie in der Matura).
   */
  private async startCustom(
    userId: string,
    found: { blueprint: Blueprint; scheme: GradingScheme },
    schoolType: string | null,
    cluster: string | null,
    custom: CustomSelection,
  ): Promise<Result<SimulationDto, AssessmentError>> {
    const selected = await this.selectCustom(found.blueprint, schoolType, cluster, custom);
    if (!selected.ok) return selected;
    const { blueprint, items } = selected.value;
    const now = this.clock.now();
    const sim = await this.repo.create({
      userId,
      blueprintId: found.blueprint.id,
      gradingSchemeId: found.blueprint.gradingSchemeId,
      startedAt: now,
      deadline: deadlineFor(now, blueprint.durationMinutes),
      items,
      customBlueprint: blueprint,
    });
    return ok(await this.toDto(sim, { blueprint, scheme: found.scheme }));
  }

  /**
   * Eigene Klausur zum Ausdrucken: gleiche Auswahl wie bei der Simulation, aber als Papierfassung
   * mit freien Antworten und eigenem Lösungsteil. Bevorzugt Aufgaben, die sich ganz ohne
   * Auswahlmöglichkeiten stellen lassen.
   */
  async print(
    blueprintId: string,
    schoolType: string | null,
    cluster: string | null,
    custom: CustomSelection,
  ): Promise<Result<PrintExamDto, AssessmentError>> {
    const found = await this.repo.findBlueprint(blueprintId);
    if (!found)
      return err(domainError('bauplan-nicht-gefunden', 'Diese Klausurvorlage gibt es nicht.'));
    if (!found.blueprint.custom)
      return err(domainError('ungueltige-auswahl', 'Nur eigene Klausuren lassen sich drucken.'));
    const selected = await this.selectCustom(found.blueprint, schoolType, cluster, custom, true);
    if (!selected.ok) return selected;
    const { blueprint, items, tasks } = selected.value;
    const printable = items.map((item) =>
      toPrintableTaskDto(tasks.get(item.taskId)!, randomSeed(), item.part),
    );
    return ok({
      title: blueprint.title,
      description: blueprint.description,
      durationMinutes: blueprint.durationMinutes,
      parts: blueprint.parts.map((p) => ({ id: p.id, label: p.label })),
      maxPoints: printable.reduce(
        (sum, t) => sum + t.subtasks.reduce((s, st) => s + st.points, 0),
        0,
      ),
      tasks: printable,
    });
  }

  /**
   * Nur Aufgaben, deren Kompetenzen zu den gewählten Themen passen. Gibt es weniger Aufgaben als
   * gewünscht, nehmen wir alle passenden; die Dauer folgt aus der tatsächlichen Anzahl (Minuten je
   * Aufgabe wie in der Matura).
   */
  private async selectCustom(
    template: Blueprint,
    schoolType: string | null,
    cluster: string | null,
    custom: CustomSelection,
    preferOpen = false,
  ): Promise<
    Result<
      { blueprint: Blueprint; items: SimulationItem[]; tasks: Map<string, StoredTask> },
      AssessmentError
    >
  > {
    const topics = [...new Set(custom.topics)];
    const items: SimulationItem[] = [];
    const tasks = new Map<string, StoredTask>();
    const parts: Blueprint['parts'] = [];
    let minutes = 0;
    for (const part of template.parts) {
      const wanted = Math.min(custom.counts[part.id] ?? 0, part.maxCount ?? part.count);
      if (wanted <= 0) continue;
      const candidates = await this.tasks.list({
        format: part.format,
        schoolType: schoolType ?? undefined,
        examOnly: true,
      });
      const clusterArea = part.format === 'BHS_TEIL_B' && cluster ? `B-${cluster}` : null;
      const pool = candidates.filter(
        (t) =>
          (!clusterArea || t.competenceCodes.some((c) => c.startsWith(`${clusterArea} `))) &&
          t.competenceCodes.some((c) => topics.some((topic) => matchesTopic(c, topic))),
      );
      let chosen: StoredTask[];
      if (preferOpen) {
        const open = pool.filter((t) => openness(instantiate(t, 1)) === 1);
        chosen = this.pick(open, wanted, []);
        if (chosen.length < wanted)
          chosen.push(
            ...this.pick(
              pool.filter((t) => !open.includes(t)),
              wanted - chosen.length,
              [],
            ),
          );
      } else chosen = this.pick(pool, wanted, []);
      if (chosen.length === 0) continue;
      for (const t of chosen) tasks.set(t.id, t);
      items.push(...chosen.map((t) => ({ taskId: t.id, version: t.version, part: part.id })));
      parts.push({ ...part, count: chosen.length, areas: [] });
      minutes += chosen.length * (part.minutesPerTask ?? 5);
    }
    if (items.length === 0)
      return err(
        domainError(
          'zu-wenige-aufgaben',
          'Zu diesen Themen gibt es noch keine passenden Aufgaben. Wähle mehr Themen oder einen anderen Teil.',
        ),
      );
    const shown = topics.slice(0, 6).join(', ') + (topics.length > 6 ? ' …' : '');
    const blueprint: Blueprint = {
      ...template,
      title: `Eigene Klausur: ${shown}`,
      description: `${items.length} Aufgaben zu ${topics.length === 1 ? 'dem Thema' : 'den Themen'} ${topics.join(', ')}.`,
      durationMinutes: Math.max(5, Math.ceil(minutes / 5) * 5),
      parts,
    };
    return ok({ blueprint, items, tasks });
  }

  /** Bauplan einer laufenden oder abgeschlossenen Simulation (eigene Klausur oder fester Bauplan). */
  private async blueprintOf(
    sim: SimulationRecord,
  ): Promise<{ blueprint: Blueprint; scheme: GradingScheme }> {
    const base = (await this.repo.findBlueprint(sim.blueprintId))!;
    const scheme = (await this.repo.findScheme(sim.gradingSchemeId)) ?? base.scheme;
    return { blueprint: sim.customBlueprint ?? base.blueprint, scheme };
  }

  async list(userId: string): Promise<SimulationSummaryDto[]> {
    const sims = await this.repo.list(userId);
    const titles = new Map<string, string>();
    for (const s of sims) {
      if (s.customBlueprint) titles.set(s.id, s.customBlueprint.title);
      else if (!titles.has(s.blueprintId))
        titles.set(
          s.blueprintId,
          (await this.repo.findBlueprint(s.blueprintId))?.blueprint.title ?? s.blueprintId,
        );
    }
    return Promise.all(
      sims.map(async (s) => {
        const current = mustAutoSubmit(s.status, s.deadline, this.clock.now())
          ? await this.autoSubmit(s)
          : s;
        return {
          id: current.id,
          blueprintId: current.blueprintId,
          title: titles.get(current.id) ?? titles.get(current.blueprintId)!,
          status: current.status,
          startedAt: current.startedAt.toISOString(),
          deadline: current.deadline.toISOString(),
          grade: current.result?.grade ?? null,
          share: current.result?.share ?? null,
        };
      }),
    );
  }

  async get(userId: string, id: string): Promise<Result<SimulationDto, AssessmentError>> {
    let sim = await this.repo.find(id, userId);
    if (!sim) return err(domainError('simulation-nicht-gefunden', 'Simulation nicht gefunden.'));
    if (mustAutoSubmit(sim.status, sim.deadline, this.clock.now()))
      sim = await this.autoSubmit(sim);
    return ok(await this.toDto(sim, await this.blueprintOf(sim)));
  }

  async save(
    userId: string,
    id: string,
    revision: number,
    answers: Record<string, AnswerInput>,
  ): Promise<Result<{ revision: number }, AssessmentError>> {
    const sim = await this.repo.find(id, userId);
    if (!sim) return err(domainError('simulation-nicht-gefunden', 'Simulation nicht gefunden.'));
    if (!acceptsAnswers(sim.status, sim.deadline, this.clock.now()))
      return err(
        domainError(
          'zeit-abgelaufen',
          'Die Zeit ist abgelaufen – Antworten können nicht mehr geändert werden.',
        ),
      );
    const next = await this.repo.saveAnswers(
      id,
      revision,
      this.onlyKnownKeys(sim, { ...sim.answers, ...answers }),
    );
    if (next === null)
      return err(
        domainError(
          'konflikt',
          'Die Simulation wurde zwischenzeitlich auf einem anderen Gerät geändert.',
        ),
      );
    return ok({ revision: next });
  }

  async submit(
    userId: string,
    id: string,
    answers: Record<string, AnswerInput> = {},
  ): Promise<Result<SimulationDto, AssessmentError>> {
    const sim = await this.repo.find(id, userId);
    if (!sim) return err(domainError('simulation-nicht-gefunden', 'Simulation nicht gefunden.'));
    if (sim.status !== 'in_progress')
      return err(domainError('bereits-abgegeben', 'Diese Simulation wurde bereits abgegeben.'));
    const now = this.clock.now();
    // Nach Ablauf der Kulanzzeit zählen nur die zuletzt gespeicherten Antworten
    const merged = acceptsAnswers(sim.status, sim.deadline, now)
      ? { ...sim.answers, ...answers }
      : { ...sim.answers };
    const finished = await this.finish(
      sim,
      acceptsAnswers(sim.status, sim.deadline, now) ? 'submitted' : 'expired',
      this.onlyKnownKeys(sim, merged),
      now,
    );
    return ok(await this.toDto(finished, await this.blueprintOf(finished)));
  }

  async selfAssess(
    userId: string,
    id: string,
    assessments: Record<string, SelfAssessment>,
  ): Promise<Result<SimulationDto, AssessmentError>> {
    const sim = await this.repo.find(id, userId);
    if (!sim) return err(domainError('simulation-nicht-gefunden', 'Simulation nicht gefunden.'));
    if (sim.status === 'in_progress' || !sim.result)
      return err(domainError('nicht-abgegeben', 'Erst nach der Abgabe möglich.'));
    const found = await this.blueprintOf(sim);
    const { scheme } = found;
    const previous = Object.fromEntries(
      sim.result.items.filter((i) => i.selfAssessment).map((i) => [i.key, i.selfAssessment!]),
    );
    const openKeys = new Set(
      sim.result.items.filter((i) => i.sampleAnswer !== null).map((i) => i.key),
    );
    const merged = {
      ...previous,
      ...Object.fromEntries(Object.entries(assessments).filter(([k]) => openKeys.has(k))),
    };
    const gradable = await this.gradable(sim);
    const result = {
      ...gradeSimulation(found.blueprint, scheme, gradable, sim.answers, this.checker, merged),
      previous: sim.result.previous,
    };
    const newlyAssessed = result.items.filter((i) => assessments[i.key] && !previous[i.key]);
    await this.repo.finalize(
      sim.id,
      { status: sim.status, submittedAt: sim.submittedAt!, answers: { ...sim.answers }, result },
      newlyAssessed.length
        ? this.event(
            'assessment.self_assessed',
            sim,
            newlyAssessed,
            gradable,
            result.grade,
            result.share,
          )
        : null,
    );
    return ok(await this.toDto({ ...sim, result }, found));
  }

  /* ---------------- intern ---------------- */

  private async autoSubmit(sim: SimulationRecord): Promise<SimulationRecord> {
    return this.finish(sim, 'expired', { ...sim.answers }, this.clock.now());
  }

  private async finish(
    sim: SimulationRecord,
    status: 'submitted' | 'expired',
    answers: Record<string, AnswerInput>,
    now: Date,
  ): Promise<SimulationRecord> {
    const found = await this.blueprintOf(sim);
    const { scheme } = found;
    const gradable = await this.gradable(sim);
    // Eigene Klausuren haben unterschiedliche Themen – kein Vergleich mit der letzten
    const prev = sim.customBlueprint
      ? null
      : await this.repo.previous(sim.userId, sim.blueprintId, sim.startedAt);
    const result = {
      ...gradeSimulation(found.blueprint, scheme, gradable, answers, this.checker),
      previous: prev?.result
        ? {
            grade: prev.result.grade,
            share: prev.result.share,
            submittedAt: prev.submittedAt!.toISOString(),
          }
        : null,
    };
    const evidence = result.items.filter((i) => i.status !== 'needs_self_assessment');
    await this.repo.finalize(
      sim.id,
      { status, submittedAt: now, answers, result },
      this.event(
        'assessment.simulation_graded',
        sim,
        evidence,
        gradable,
        result.grade,
        result.share,
      ),
    );
    return { ...sim, status, submittedAt: now, answers, result };
  }

  private event(
    type: string,
    sim: SimulationRecord,
    items: readonly SimulationItemResult[],
    gradable: readonly { taskId: string; task: { difficulty: number } }[],
    grade: number,
    share: number,
  ) {
    const difficulty = new Map(gradable.map((g) => [g.taskId, g.task.difficulty]));
    return {
      type,
      occurredAt: this.clock.now(),
      payload: {
        simulationId: sim.id,
        userId: sim.userId,
        grade,
        share,
        items: items.map((i) => ({
          taskId: i.taskId,
          subtaskId: i.subtaskId,
          competenceCodes: i.competences,
          score: i.score,
          maxScore: i.maxScore,
          difficulty: difficulty.get(i.taskId) ?? 3,
        })),
      },
    };
  }

  private async gradable(sim: SimulationRecord) {
    const stored = await this.tasks.findByIds(sim.items.map((i) => i.taskId));
    const byId = new Map(stored.map((t) => [t.id, t]));
    return sim.items.flatMap((i) => {
      const t = byId.get(i.taskId);
      return t
        ? [{ taskId: t.id, part: i.part, task: instantiate(t, variantSeed(sim.id, t.id)) }]
        : [];
    });
  }

  private onlyKnownKeys(
    sim: SimulationRecord,
    answers: Record<string, AnswerInput>,
  ): Record<string, AnswerInput> {
    const ids = new Set(sim.items.map((i) => i.taskId));
    return Object.fromEntries(Object.entries(answers).filter(([k]) => ids.has(k.split('/')[0]!)));
  }

  /** Zufällige Auswahl, bei Inhaltsbereichen reihum (AG, FA, AN, WS, AG, …). */
  private pick(
    candidates: readonly StoredTask[],
    count: number,
    areas: readonly string[],
  ): StoredTask[] {
    const shuffled = [...candidates]
      .map((t) => ({ t, r: this.random() }))
      .sort((a, b) => a.r - b.r)
      .map((x) => x.t);
    if (areas.length === 0) return shuffled.slice(0, count);
    const pools = areas.map((a) =>
      shuffled.filter((t) => t.competenceCodes.some((c) => c.startsWith(`${a} `))),
    );
    const chosen: StoredTask[] = [];
    const used = new Set<string>();
    for (let round = 0; chosen.length < count && round < count * areas.length; round++) {
      const pool = pools[round % areas.length]!;
      const next = pool.find((t) => !used.has(t.id));
      if (next) {
        chosen.push(next);
        used.add(next.id);
      } else if (pools.every((p) => p.every((t) => used.has(t.id)))) break;
    }
    for (const t of shuffled) if (chosen.length < count && !used.has(t.id)) chosen.push(t);
    return chosen;
  }

  private async toDto(
    sim: SimulationRecord,
    found: { blueprint: Blueprint; scheme: GradingScheme },
  ): Promise<SimulationDto> {
    const stored = await this.tasks.findByIds(sim.items.map((i) => i.taskId));
    const byId = new Map(stored.map((t) => [t.id, t]));
    return {
      id: sim.id,
      blueprint: toBlueprintDto(found.blueprint, found.scheme),
      status: sim.status,
      startedAt: sim.startedAt.toISOString(),
      deadline: sim.deadline.toISOString(),
      submittedAt: sim.submittedAt?.toISOString() ?? null,
      serverNow: this.clock.now().toISOString(),
      revision: sim.revision,
      items: sim.items.flatMap((i) => {
        const t = byId.get(i.taskId);
        return t ? [{ part: i.part, task: toLearnerTask(t, variantSeed(sim.id, t.id)) }] : [];
      }),
      answers: { ...sim.answers } as SimulationDto['answers'],
      result: sim.result,
    };
  }
}

const toBlueprintDto = (b: Blueprint, scheme: GradingScheme): BlueprintDto => ({
  id: b.id,
  title: b.title,
  description: b.description,
  durationMinutes: b.durationMinutes,
  custom: b.custom,
  parts: b.parts.map((p) => ({
    id: p.id,
    label: p.label,
    count: p.count,
    minutesPerTask: p.minutesPerTask ?? null,
    maxCount: p.maxCount ?? null,
  })),
  gradingScheme: {
    label: scheme.label,
    official: scheme.official,
    validFromYear: scheme.validFromYear,
  },
});
