import js from '@eslint/js';
import prettier from 'eslint-config-prettier';
import globals from 'globals';
import tseslint from 'typescript-eslint';

/**
 * Gemeinsame ESLint-Basis für alle TypeScript-Projekte.
 * Typ-bewusste Regeln sind bewusst nicht aktiv, damit `lint` schnell bleibt;
 * Typfehler fängt `typecheck` ab.
 */
export const base = tseslint.config(
  {
    ignores: ['**/dist/**', '**/coverage/**', '**/.angular/**', '**/.turbo/**', '**/migrations/**'],
  },
  {
    // Nur Code-Dateien – HTML-Templates bekommen eigene (Angular-)Regeln.
    files: ['**/*.{ts,mts,cts,js,mjs,cjs}'],
    extends: [js.configs.recommended, ...tseslint.configs.strict, ...tseslint.configs.stylistic],
    languageOptions: { globals: { ...globals.node } },
    rules: {
      '@typescript-eslint/consistent-type-imports': 'error',
      '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
      // Erlaubt, wo eine Invariante außerhalb des Typsystems garantiert ist (z. B. `c.get('user')!` hinter requireAuth).
      '@typescript-eslint/no-non-null-assertion': 'off',
      eqeqeq: ['error', 'always'],
      'no-console': ['warn', { allow: ['warn', 'error'] }],
    },
  },
  prettier,
);

export default base;
