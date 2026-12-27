import type { CreateFeedback, FeedbackDto, FeedbackStatus } from '@mmp/contracts';

export interface NewFeedback extends CreateFeedback {
  readonly userId: string;
  readonly userAgent: string | null;
}

export interface FeedbackRepository {
  create(input: NewFeedback): Promise<void>;
  list(): Promise<FeedbackDto[]>;
  /** false, wenn es die Rückmeldung nicht gibt */
  setStatus(id: string, status: FeedbackStatus): Promise<boolean>;
  delete(id: string): Promise<boolean>;
}

/** Rückmeldungen aus der App sammeln und in der Administration bearbeiten. */
export class FeedbackService {
  constructor(private readonly repo: FeedbackRepository) {}

  async submit(userId: string, input: CreateFeedback, userAgent: string | null): Promise<void> {
    await this.repo.create({
      ...input,
      // Immer ein Pfad innerhalb der App (kein „//andere-seite“), damit der Link in der
      // Administration nicht nach außen führt
      path: `/${input.path.replace(/^[/\\]+/, '')}`,
      userId,
      userAgent: userAgent ? userAgent.slice(0, 300) : null,
    });
  }

  list(): Promise<FeedbackDto[]> {
    return this.repo.list();
  }

  setStatus(id: string, status: FeedbackStatus): Promise<boolean> {
    return this.repo.setStatus(id, status);
  }

  delete(id: string): Promise<boolean> {
    return this.repo.delete(id);
  }
}
