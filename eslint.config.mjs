import { base } from './packages/config/eslint/base.mjs';

export default [
  ...base,
  {
    // Architekturregel: Die Domänenschicht bleibt frei von Frameworks und Infrastruktur.
    files: ['packages/domain/src/**/*.ts'],
    rules: {
      'no-restricted-imports': [
        'error',
        {
          patterns: [
            {
              group: [
                'hono',
                'hono/*',
                '@angular/*',
                'drizzle-orm*',
                'pg',
                'postgres',
                '@mmp/db',
                'node:*',
              ],
              message:
                'packages/domain muss framework- und infrastrukturfrei bleiben (siehe ADR-0004).',
            },
          ],
        },
      ],
    },
  },
];
