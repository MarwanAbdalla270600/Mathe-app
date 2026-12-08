import { writeFile } from 'node:fs/promises';
import { z } from 'zod';
import { TaskSchema } from '../task-schema.js';

// JSON Schema für Editor-Autovervollständigung (VS Code YAML-Extension, siehe content-guide).
const out = process.argv[2] ?? 'schema/task.schema.json';
const jsonSchema = z.toJSONSchema(TaskSchema, { io: 'input', unrepresentable: 'any' });
await writeFile(out, `${JSON.stringify(jsonSchema, null, 2)}\n`);
console.warn(`JSON Schema geschrieben: ${out}`);
