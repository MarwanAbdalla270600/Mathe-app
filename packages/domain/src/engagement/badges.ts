export interface EngagementStats {
  readonly totalAnswers: number;
  readonly longestStreak: number;
  readonly simulations: number;
  readonly bestSimulationGrade: number | null;
  readonly practicedCompetences: number;
  readonly masteredCompetences: number;
  readonly areasPracticed: number;
  readonly totalAreas: number;
}

export interface BadgeDefinition {
  readonly id: string;
  readonly title: string;
  readonly description: string;
  readonly icon: string;
  readonly earned: (s: EngagementStats) => boolean;
}

/** Abzeichen belohnen Lernverhalten (dranbleiben, breit üben), nicht nur Ergebnisse. */
export const BADGES: readonly BadgeDefinition[] = [
  {
    id: 'erste-antwort',
    title: 'Der erste Schritt',
    description: 'Erste Aufgabe beantwortet',
    icon: '🌱',
    earned: (s) => s.totalAnswers >= 1,
  },
  {
    id: 'fleissig-50',
    title: 'Fleißig',
    description: '50 Aufgaben beantwortet',
    icon: '📚',
    earned: (s) => s.totalAnswers >= 50,
  },
  {
    id: 'fleissig-250',
    title: 'Ausdauernd',
    description: '250 Aufgaben beantwortet',
    icon: '🏔️',
    earned: (s) => s.totalAnswers >= 250,
  },
  {
    id: 'serie-3',
    title: 'Dranbleiben',
    description: '3 Tage in Folge gelernt',
    icon: '🔥',
    earned: (s) => s.longestStreak >= 3,
  },
  {
    id: 'serie-7',
    title: 'Eine ganze Woche',
    description: '7 Tage in Folge gelernt',
    icon: '📅',
    earned: (s) => s.longestStreak >= 7,
  },
  {
    id: 'serie-30',
    title: 'Gewohnheit',
    description: '30 Tage in Folge gelernt',
    icon: '🏆',
    earned: (s) => s.longestStreak >= 30,
  },
  {
    id: 'erste-simulation',
    title: 'Ernstfall geprobt',
    description: 'Erste Prüfungssimulation abgegeben',
    icon: '⏱️',
    earned: (s) => s.simulations >= 1,
  },
  {
    id: 'simulation-gut',
    title: 'Prüfungsreif',
    description: 'Eine Simulation mit „Gut“ oder besser',
    icon: '🎓',
    earned: (s) => s.bestSimulationGrade !== null && s.bestSimulationGrade <= 2,
  },
  {
    id: 'breit-aufgestellt',
    title: 'Breit aufgestellt',
    description: 'In allen Inhaltsbereichen geübt',
    icon: '🧭',
    earned: (s) => s.totalAreas > 0 && s.areasPracticed >= s.totalAreas,
  },
  {
    id: 'kompetenzen-10',
    title: 'Zehn Kompetenzen',
    description: '10 Grundkompetenzen geübt',
    icon: '🧩',
    earned: (s) => s.practicedCompetences >= 10,
  },
  {
    id: 'sicher-5',
    title: 'Sattelfest',
    description: '5 Grundkompetenzen sicher beherrscht',
    icon: '💎',
    earned: (s) => s.masteredCompetences >= 5,
  },
];

export const earnedBadges = (stats: EngagementStats): string[] =>
  BADGES.filter((b) => b.earned(stats)).map((b) => b.id);
