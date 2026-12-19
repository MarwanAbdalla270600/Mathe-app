-- ADR-0021: Unterstufe (SEK1) entfernen. Die Inhalte werden nicht mehr eingespielt, daher
-- räumen wir Aufgaben, Katalog, Bauplan, Notenschlüssel und davon abhängige Lerndaten auf.
CREATE TEMP TABLE "sek1_tasks" AS
  SELECT "id" FROM "content"."tasks" WHERE "format" = 'SEK1';
--> statement-breakpoint
CREATE TEMP TABLE "sek1_simulations" AS
  SELECT "id" FROM "assessment"."simulations"
  WHERE "blueprint_id" = 'sek1-check' OR "grading_scheme_id" = 'sek1-demo';
--> statement-breakpoint
DELETE FROM "practice"."attempts" WHERE "task_id" IN (SELECT "id" FROM "sek1_tasks");
--> statement-breakpoint
UPDATE "practice"."sessions"
  SET "task_ids" = ARRAY(SELECT x FROM unnest("task_ids") AS x WHERE x NOT IN (SELECT "id" FROM "sek1_tasks"))
  WHERE "task_ids" && ARRAY(SELECT "id" FROM "sek1_tasks");
--> statement-breakpoint
DELETE FROM "analytics"."subtask_difficulty" WHERE "task_id" IN (SELECT "id" FROM "sek1_tasks");
--> statement-breakpoint
DELETE FROM "analytics"."competence_mastery" WHERE "competence_code" LIKE 'S1-%';
--> statement-breakpoint
DELETE FROM "analytics"."simulation_results"
  WHERE "simulation_id" IN (SELECT "id" FROM "sek1_simulations");
--> statement-breakpoint
DELETE FROM "assessment"."simulations" WHERE "id" IN (SELECT "id" FROM "sek1_simulations");
--> statement-breakpoint
DELETE FROM "assessment"."blueprints" WHERE "id" = 'sek1-check' OR "exam" = 'SEK1';
--> statement-breakpoint
DELETE FROM "assessment"."grading_schemes" WHERE "id" = 'sek1-demo';
--> statement-breakpoint
DELETE FROM "content"."tasks" WHERE "id" IN (SELECT "id" FROM "sek1_tasks");
--> statement-breakpoint
DELETE FROM "curriculum"."catalogs" WHERE "exam" = 'SEK1';
--> statement-breakpoint
DROP TABLE "sek1_tasks";
--> statement-breakpoint
DROP TABLE "sek1_simulations";
