import angular from 'angular-eslint';
import { defineConfig } from 'eslint/config';
import { base } from '../../packages/config/eslint/base.mjs';

export default defineConfig(
  base,
  {
    files: ['**/*.ts'],
    processor: angular.processInlineTemplates,
    extends: [...angular.configs.tsRecommended],
    rules: {
      // Angular-Komponenten ohne Logik sind legitim (Dekorator trägt die Bedeutung).
      // `output<void>()` ist das Angular-Muster für Ereignisse ohne Nutzdaten.
      '@typescript-eslint/no-invalid-void-type': 'off',
      '@typescript-eslint/no-extraneous-class': ['error', { allowWithDecorator: true }],
      '@angular-eslint/component-selector': [
        'error',
        { type: 'element', prefix: 'mmp', style: 'kebab-case' },
      ],
      '@angular-eslint/directive-selector': [
        'error',
        { type: 'attribute', prefix: 'mmp', style: 'camelCase' },
      ],
      '@angular-eslint/prefer-on-push-component-change-detection': 'error',
    },
  },
  {
    files: ['**/*.html'],
    extends: [...angular.configs.templateRecommended, ...angular.configs.templateAccessibility],
  },
);
