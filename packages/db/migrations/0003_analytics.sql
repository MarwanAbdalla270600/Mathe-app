CREATE TABLE "analytics"."competence_mastery" (
	"user_id" uuid NOT NULL,
	"competence_code" text NOT NULL,
	"theta" double precision DEFAULT 0 NOT NULL,
	"evidence" double precision DEFAULT 0 NOT NULL,
	"attempts" integer DEFAULT 0 NOT NULL,
	"correct" integer DEFAULT 0 NOT NULL,
	"last_answered_at" timestamp with time zone,
	"card" jsonb,
	"due" timestamp with time zone,
	"updated_at" timestamp with time zone DEFAULT now() NOT NULL,
	CONSTRAINT "competence_mastery_user_id_competence_code_pk" PRIMARY KEY("user_id","competence_code")
);
--> statement-breakpoint
CREATE TABLE "analytics"."daily_activity" (
	"user_id" uuid NOT NULL,
	"day" date NOT NULL,
	"answers" integer DEFAULT 0 NOT NULL,
	"correct" integer DEFAULT 0 NOT NULL,
	"points" real DEFAULT 0 NOT NULL,
	"duration_ms" integer DEFAULT 0 NOT NULL,
	CONSTRAINT "daily_activity_user_id_day_pk" PRIMARY KEY("user_id","day")
);
--> statement-breakpoint
CREATE TABLE "analytics"."processed_events" (
	"consumer" text NOT NULL,
	"event_id" uuid NOT NULL,
	"processed_at" timestamp with time zone DEFAULT now() NOT NULL,
	CONSTRAINT "processed_events_consumer_event_id_pk" PRIMARY KEY("consumer","event_id")
);
--> statement-breakpoint
CREATE TABLE "analytics"."subtask_difficulty" (
	"task_id" uuid NOT NULL,
	"subtask_id" text NOT NULL,
	"beta" real NOT NULL,
	"answers" integer DEFAULT 0 NOT NULL,
	CONSTRAINT "subtask_difficulty_task_id_subtask_id_pk" PRIMARY KEY("task_id","subtask_id")
);
--> statement-breakpoint
ALTER TABLE "analytics"."competence_mastery" ADD CONSTRAINT "competence_mastery_user_id_users_id_fk" FOREIGN KEY ("user_id") REFERENCES "identity"."users"("id") ON DELETE cascade ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "analytics"."daily_activity" ADD CONSTRAINT "daily_activity_user_id_users_id_fk" FOREIGN KEY ("user_id") REFERENCES "identity"."users"("id") ON DELETE cascade ON UPDATE no action;