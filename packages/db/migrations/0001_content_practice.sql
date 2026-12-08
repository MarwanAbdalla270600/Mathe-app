CREATE SCHEMA "platform";
--> statement-breakpoint
CREATE TABLE "content"."task_revisions" (
	"task_id" uuid NOT NULL,
	"version" integer NOT NULL,
	"document" jsonb NOT NULL,
	"content_hash" text NOT NULL,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	CONSTRAINT "task_revisions_task_id_version_pk" PRIMARY KEY("task_id","version")
);
--> statement-breakpoint
CREATE TABLE "content"."tasks" (
	"id" uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
	"slug" text NOT NULL,
	"version" integer NOT NULL,
	"status" text NOT NULL,
	"title" text NOT NULL,
	"format" text NOT NULL,
	"school_types" text[] NOT NULL,
	"school_grade" smallint NOT NULL,
	"difficulty" smallint NOT NULL,
	"estimated_minutes" smallint NOT NULL,
	"tags" text[] DEFAULT '{}'::text[] NOT NULL,
	"competence_codes" text[] NOT NULL,
	"license_source" text NOT NULL,
	"license_name" text NOT NULL,
	"attribution" text NOT NULL,
	"source_url" text,
	"document" jsonb NOT NULL,
	"content_hash" text NOT NULL,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	"updated_at" timestamp with time zone DEFAULT now() NOT NULL
);
--> statement-breakpoint
CREATE TABLE "practice"."attempts" (
	"id" uuid PRIMARY KEY NOT NULL,
	"user_id" uuid NOT NULL,
	"session_id" uuid,
	"task_id" uuid NOT NULL,
	"task_version" integer NOT NULL,
	"subtask_id" text NOT NULL,
	"competence_codes" text[] NOT NULL,
	"response" jsonb NOT NULL,
	"status" text NOT NULL,
	"score" numeric(5, 2) NOT NULL,
	"max_score" numeric(5, 2) NOT NULL,
	"hints_used" smallint DEFAULT 0 NOT NULL,
	"solution_viewed" boolean DEFAULT false NOT NULL,
	"duration_ms" integer,
	"answered_at" timestamp with time zone NOT NULL,
	"received_at" timestamp with time zone DEFAULT now() NOT NULL,
	"origin" text DEFAULT 'online' NOT NULL
);
--> statement-breakpoint
CREATE TABLE "practice"."sessions" (
	"id" uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
	"user_id" uuid NOT NULL,
	"mode" text NOT NULL,
	"filter" jsonb DEFAULT '{}'::jsonb NOT NULL,
	"task_ids" uuid[] NOT NULL,
	"status" text DEFAULT 'active' NOT NULL,
	"started_at" timestamp with time zone DEFAULT now() NOT NULL,
	"completed_at" timestamp with time zone,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	"updated_at" timestamp with time zone DEFAULT now() NOT NULL
);
--> statement-breakpoint
CREATE TABLE "platform"."outbox" (
	"position" bigserial PRIMARY KEY NOT NULL,
	"event_id" uuid NOT NULL,
	"type" text NOT NULL,
	"aggregate_id" uuid NOT NULL,
	"payload" jsonb NOT NULL,
	"occurred_at" timestamp with time zone NOT NULL,
	"published_at" timestamp with time zone,
	CONSTRAINT "outbox_eventId_unique" UNIQUE("event_id")
);
--> statement-breakpoint
ALTER TABLE "content"."task_revisions" ADD CONSTRAINT "task_revisions_task_id_tasks_id_fk" FOREIGN KEY ("task_id") REFERENCES "content"."tasks"("id") ON DELETE cascade ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "practice"."attempts" ADD CONSTRAINT "attempts_user_id_users_id_fk" FOREIGN KEY ("user_id") REFERENCES "identity"."users"("id") ON DELETE cascade ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "practice"."attempts" ADD CONSTRAINT "attempts_session_id_sessions_id_fk" FOREIGN KEY ("session_id") REFERENCES "practice"."sessions"("id") ON DELETE set null ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "practice"."attempts" ADD CONSTRAINT "attempts_task_id_tasks_id_fk" FOREIGN KEY ("task_id") REFERENCES "content"."tasks"("id") ON DELETE restrict ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "practice"."sessions" ADD CONSTRAINT "sessions_user_id_users_id_fk" FOREIGN KEY ("user_id") REFERENCES "identity"."users"("id") ON DELETE cascade ON UPDATE no action;--> statement-breakpoint
CREATE UNIQUE INDEX "tasks_slug_uq" ON "content"."tasks" USING btree ("slug");--> statement-breakpoint
CREATE INDEX "tasks_competences_gin" ON "content"."tasks" USING gin ("competence_codes");--> statement-breakpoint
CREATE INDEX "tasks_status_idx" ON "content"."tasks" USING btree ("status");--> statement-breakpoint
CREATE INDEX "attempts_user_time_idx" ON "practice"."attempts" USING btree ("user_id","answered_at");--> statement-breakpoint
CREATE INDEX "attempts_user_task_idx" ON "practice"."attempts" USING btree ("user_id","task_id");--> statement-breakpoint
CREATE INDEX "attempts_session_idx" ON "practice"."attempts" USING btree ("session_id");--> statement-breakpoint
CREATE INDEX "sessions_user_idx" ON "practice"."sessions" USING btree ("user_id","started_at");--> statement-breakpoint
CREATE INDEX "outbox_unpublished_idx" ON "platform"."outbox" USING btree ("position") WHERE published_at is null;