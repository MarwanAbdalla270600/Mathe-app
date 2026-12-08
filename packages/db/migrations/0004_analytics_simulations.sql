CREATE TABLE "analytics"."simulation_results" (
	"simulation_id" uuid PRIMARY KEY NOT NULL,
	"user_id" uuid NOT NULL,
	"share" real NOT NULL,
	"grade" integer NOT NULL,
	"graded_at" timestamp with time zone NOT NULL
);
--> statement-breakpoint
ALTER TABLE "analytics"."simulation_results" ADD CONSTRAINT "simulation_results_user_id_users_id_fk" FOREIGN KEY ("user_id") REFERENCES "identity"."users"("id") ON DELETE cascade ON UPDATE no action;