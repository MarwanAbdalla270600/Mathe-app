import type { TutorPort } from '../application/tutor.js';

const SYSTEM = `Du bist ein geduldiger Mathematik-Tutor für österreichische Schüler:innen, die sich auf die Matura vorbereiten.
Regeln:
- Antworte auf Deutsch (österreichische Begriffe), kurz und klar, mit LaTeX in $…$.
- Verrate NICHT die Endlösung. Gib Denkanstöße, stelle Rückfragen, erkläre Begriffe.
- Bleib beim Thema Mathematik und bei der gestellten Aufgabe.
- Frage niemals nach persönlichen Daten.`;

/**
 * Adapter für die Anthropic Messages API. Es werden **nur** Aufgabentext, Hinweise und die Frage
 * übertragen – keine personenbezogenen Daten. Aktivierung nur nach Datenschutz-Folgenabschätzung.
 */
export const createAnthropicTutor = (config: {
  apiKey: string;
  model: string;
  fetchFn?: typeof fetch;
}): TutorPort => ({
  enabled: true,
  async explain({ prompt, hints, question }) {
    const res = await (config.fetchFn ?? fetch)('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: {
        'content-type': 'application/json',
        'x-api-key': config.apiKey,
        'anthropic-version': '2023-06-01',
      },
      body: JSON.stringify({
        model: config.model,
        max_tokens: 600,
        system: SYSTEM,
        messages: [
          {
            role: 'user',
            content: `Aufgabe:\n${prompt}\n\nVorhandene Hinweise:\n${hints.join('\n') || '–'}\n\nMeine Frage: ${question}`,
          },
        ],
      }),
      signal: AbortSignal.timeout(20_000),
    });
    if (!res.ok) throw new Error(`Tutor-Anfrage fehlgeschlagen (${res.status})`);
    const data = (await res.json()) as { content?: { type: string; text?: string }[] };
    return (data.content ?? [])
      .filter((b) => b.type === 'text')
      .map((b) => b.text ?? '')
      .join('\n')
      .trim();
  },
});
