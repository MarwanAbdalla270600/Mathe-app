ALTER TABLE "identity"."guardian_requests" DISABLE ROW LEVEL SECURITY;--> statement-breakpoint
ALTER TABLE "classroom"."assignment_progress" DISABLE ROW LEVEL SECURITY;--> statement-breakpoint
ALTER TABLE "classroom"."assignments" DISABLE ROW LEVEL SECURITY;--> statement-breakpoint
ALTER TABLE "classroom"."classes" DISABLE ROW LEVEL SECURITY;--> statement-breakpoint
ALTER TABLE "classroom"."memberships" DISABLE ROW LEVEL SECURITY;--> statement-breakpoint
DROP TABLE "identity"."guardian_requests" CASCADE;--> statement-breakpoint
DROP TABLE "classroom"."assignment_progress" CASCADE;--> statement-breakpoint
DROP TABLE "classroom"."assignments" CASCADE;--> statement-breakpoint
DROP TABLE "classroom"."classes" CASCADE;--> statement-breakpoint
DROP TABLE "classroom"."memberships" CASCADE;--> statement-breakpoint
ALTER TABLE "identity"."profiles" DROP CONSTRAINT "profiles_grade_ck";--> statement-breakpoint
ALTER TABLE "identity"."profiles" DROP CONSTRAINT "profiles_birth_year_ck";--> statement-breakpoint
ALTER TABLE "identity"."users" ALTER COLUMN "role" SET DATA TYPE text;--> statement-breakpoint
-- ADR-0021: Lehrkräfte und Erziehungsberechtigte gibt es nicht mehr
UPDATE "identity"."users" SET "role" = 'student' WHERE "role" IN ('teacher', 'guardian');--> statement-breakpoint
ALTER TABLE "identity"."users" ALTER COLUMN "role" SET DEFAULT 'student'::text;--> statement-breakpoint
DROP TYPE "identity"."role";--> statement-breakpoint
CREATE TYPE "identity"."role" AS ENUM('student', 'editor', 'admin');--> statement-breakpoint
ALTER TABLE "identity"."users" ALTER COLUMN "role" SET DEFAULT 'student'::"identity"."role";--> statement-breakpoint
ALTER TABLE "identity"."users" ALTER COLUMN "role" SET DATA TYPE "identity"."role" USING "role"::"identity"."role";--> statement-breakpoint
ALTER TABLE "identity"."profiles" DROP COLUMN "school_grade";--> statement-breakpoint
ALTER TABLE "identity"."profiles" DROP COLUMN "bhs_cluster";--> statement-breakpoint
ALTER TABLE "identity"."profiles" DROP COLUMN "birth_year";--> statement-breakpoint
DROP SCHEMA "classroom";
