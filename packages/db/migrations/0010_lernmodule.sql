CREATE TABLE "curriculum"."theory" (
	"exam" text NOT NULL,
	"chapter" text NOT NULL,
	"title" text NOT NULL,
	"document" jsonb NOT NULL,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	"updated_at" timestamp with time zone DEFAULT now() NOT NULL,
	CONSTRAINT "theory_exam_chapter_pk" PRIMARY KEY("exam","chapter")
);
