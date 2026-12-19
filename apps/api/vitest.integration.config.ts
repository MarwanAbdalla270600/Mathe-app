import { readFileSync } from 'node:fs';
import { defineConfig } from 'vitest/config';

/** DATABASE_URL aus der Umgebung (CI) oder aus der lokalen .env im Repo-Wurzelverzeichnis. */
const fromDotEnv = (): Record<string, string> => {
  try {
    return Object.fromEntries(
      readFileSync(new URL('../../.env', import.meta.url), 'utf8')
        .split('\n')
        .map((l) => l.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/))
        .filter((m): m is RegExpMatchArray => m !== null)
        .map((m) => [m[1]!, m[2]!]),
    );
  } catch {
    return {};
  }
};

export default defineConfig({
  test: {
    include: ['src/**/*.integration.test.ts'],
    fileParallelism: false,
    env: { ...fromDotEnv(), ...(process.env as Record<string, string>) },
  },
});
