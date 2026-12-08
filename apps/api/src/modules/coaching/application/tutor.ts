/** Port: KI-Tutor (optional, standardmäßig deaktiviert – ADR-0018). */
export interface TutorPort {
  readonly enabled: boolean;
  explain(input: {
    readonly prompt: string;
    readonly hints: readonly string[];
    readonly question: string;
  }): Promise<string>;
}

export const disabledTutor: TutorPort = {
  enabled: false,
  explain: () => Promise.reject(new Error('KI-Tutor ist deaktiviert')),
};
