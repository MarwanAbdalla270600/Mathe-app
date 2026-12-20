// Öffentliche Schnittstelle des Content-Moduls.
export type { StoredTask, TaskFilter, TaskRepository } from './application/ports.js';
export {
  instantiate,
  revealSolution,
  toLearnerTask,
  toPrintableTaskDto,
  toTaskSummary,
} from './application/task-mapper.js';
export { createDrizzleTaskRepository } from './infrastructure/drizzle-task-repository.js';
export { contentRoutes } from './interface/routes.js';
export { editorRoutes, type TaskStatistics } from './interface/editor-routes.js';
