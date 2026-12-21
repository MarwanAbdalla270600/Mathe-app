import type { TaskPoolEntryDto } from '@mmp/contracts';

/** Filter des Aufgabenpools – so stehen sie auch in der URL. */
export interface PoolFilter {
  readonly q: string;
  readonly topic: string;
  readonly matura: '' | 'AHS' | 'BHS';
  readonly format: string;
  readonly area: string;
  readonly competence: string;
  readonly kind: string;
  readonly difficulty: string;
  readonly grade: string;
  readonly source: '' | 'srdp' | 'altmatura' | 'original';
  readonly level: '' | 'basis' | 'matura';
  readonly sort: PoolSort;
}

export type PoolSort =
  'relevance' | 'title' | 'difficulty' | 'difficultyDesc' | 'minutes' | 'competence';

export const EMPTY_FILTER: PoolFilter = {
  q: '',
  topic: '',
  matura: '',
  format: '',
  area: '',
  competence: '',
  kind: '',
  difficulty: '',
  grade: '',
  source: '',
  level: '',
  sort: 'relevance',
};

export type FacetKey = Exclude<keyof PoolFilter, 'q' | 'sort'>;

/** Kleinbuchstaben ohne Akzente („Änderung“ findet man auch mit „anderung“). */
export const normalize = (s: string): string =>
  s.toLowerCase().replace(/ß/g, 'ss').normalize('NFD').replace(/\p{M}/gu, '');

export const areaOfCode = (code: string): string => code.split(' ')[0] ?? code;
export const maturaOf = (e: TaskPoolEntryDto): 'AHS' | 'BHS' =>
  e.format.startsWith('AHS') ? 'AHS' : 'BHS';
/** Für welche Matura eine Aufgabe geeignet ist (nach Schultypen; eine Aufgabe kann beides sein). */
export const maturasOf = (e: TaskPoolEntryDto): readonly ('AHS' | 'BHS')[] => {
  const m: ('AHS' | 'BHS')[] = [];
  if (e.schoolTypes.includes('AHS')) m.push('AHS');
  if (e.schoolTypes.some((t) => t !== 'AHS')) m.push('BHS');
  return m.length ? m : [maturaOf(e)];
};
export const isSrdp = (e: TaskPoolEntryDto): boolean => e.srdpRef !== null || e.source === 'srdp';
export const isAltmatura = (e: TaskPoolEntryDto): boolean => e.source === 'altmatura';

/** Wert eines Eintrags für eine Facette (mehrere Werte möglich, z. B. Kompetenzen). */
export const facetValues = (e: TaskPoolEntryDto, key: FacetKey): readonly string[] => {
  switch (key) {
    case 'matura':
      return maturasOf(e);
    case 'topic':
      return e.topics;
    case 'format':
      return [e.format];
    case 'area':
      return [...new Set(e.competenceCodes.map(areaOfCode))];
    case 'competence':
      return e.competenceCodes;
    case 'kind':
      return e.responseKinds;
    case 'difficulty':
      return [String(e.difficulty)];
    case 'grade':
      return [String(e.schoolGrade)];
    case 'source':
      return [isAltmatura(e) ? 'altmatura' : isSrdp(e) ? 'srdp' : 'original'];
    case 'level':
      return [e.level];
  }
};

export const FACETS: readonly FacetKey[] = [
  'topic',
  'matura',
  'level',
  'format',
  'area',
  'competence',
  'kind',
  'difficulty',
  'grade',
  'source',
];

/** Suchtext je Eintrag (einmal berechnet). */
const haystacks = new WeakMap<TaskPoolEntryDto, string>();
const haystack = (e: TaskPoolEntryDto): string => {
  let h = haystacks.get(e);
  if (h === undefined) {
    h = normalize(
      [
        e.title,
        e.slug,
        e.srdpRef ?? '',
        ...e.topics,
        ...e.tags,
        ...e.competenceCodes,
        e.excerpt,
      ].join(' '),
    );
    haystacks.set(e, h);
  }
  return h;
};

/** Trefferwert der Suche: 0 = kein Treffer; Titel und Schlagwörter zählen mehr als der Text. */
export const score = (e: TaskPoolEntryDto, terms: readonly string[]): number => {
  if (terms.length === 0) return 1;
  const title = normalize(`${e.title} ${e.srdpRef ?? ''} ${e.topics.join(' ')}`);
  const tags = normalize([...e.tags, ...e.competenceCodes].join(' '));
  const all = haystack(e);
  let s = 0;
  for (const t of terms) {
    if (!all.includes(t)) return 0;
    s += 1 + (title.includes(t) ? 4 : 0) + (tags.includes(t) ? 2 : 0);
  }
  return s;
};

export const terms = (q: string): string[] => normalize(q).split(/\s+/).filter(Boolean);

export const matches = (e: TaskPoolEntryDto, f: PoolFilter, except?: FacetKey): boolean =>
  FACETS.every((k) => k === except || !f[k] || facetValues(e, k).includes(f[k]));

const BY: Record<
  Exclude<PoolSort, 'relevance'>,
  (a: TaskPoolEntryDto, b: TaskPoolEntryDto) => number
> = {
  title: (a, b) => a.title.localeCompare(b.title, 'de'),
  difficulty: (a, b) => a.difficulty - b.difficulty || a.title.localeCompare(b.title, 'de'),
  difficultyDesc: (a, b) => b.difficulty - a.difficulty || a.title.localeCompare(b.title, 'de'),
  minutes: (a, b) =>
    a.estimatedMinutes - b.estimatedMinutes || a.title.localeCompare(b.title, 'de'),
  competence: (a, b) =>
    (a.competenceCodes[0] ?? '').localeCompare(b.competenceCodes[0] ?? '', 'de', {
      numeric: true,
    }) || a.title.localeCompare(b.title, 'de'),
};

/** Gefilterte und sortierte Liste. */
export const applyFilter = (
  entries: readonly TaskPoolEntryDto[],
  f: PoolFilter,
): TaskPoolEntryDto[] => {
  const t = terms(f.q);
  const scored = entries
    .filter((e) => matches(e, f))
    .map((e) => ({ e, s: score(e, t) }))
    .filter((x) => x.s > 0);
  if (f.sort === 'relevance') scored.sort((a, b) => b.s - a.s || BY.competence(a.e, b.e));
  else scored.sort((a, b) => BY[f.sort as Exclude<PoolSort, 'relevance'>](a.e, b.e));
  return scored.map((x) => x.e);
};

/** Anzahl je Option einer Facette unter allen übrigen Filtern (inkl. Suche). */
export const facetCounts = (
  entries: readonly TaskPoolEntryDto[],
  f: PoolFilter,
  key: FacetKey,
): Map<string, number> => {
  const t = terms(f.q);
  const counts = new Map<string, number>();
  for (const e of entries) {
    if (!matches(e, f, key) || score(e, t) === 0) continue;
    for (const v of facetValues(e, key)) counts.set(v, (counts.get(v) ?? 0) + 1);
  }
  return counts;
};
