import { fileURLToPath } from 'node:url';

/** Wurzel des Content-Pakets (Aufgaben unter `tasks/`, Kataloge unter `curriculum/`). */
export const CONTENT_ROOT = fileURLToPath(new URL('..', import.meta.url));
export const TASKS_DIR = fileURLToPath(new URL('../tasks', import.meta.url));
export const CURRICULUM_DIR = fileURLToPath(new URL('../curriculum', import.meta.url));
export const EXAMS_DIR = fileURLToPath(new URL('../exams', import.meta.url));
export const THEORY_DIR = fileURLToPath(new URL('../theory', import.meta.url));
