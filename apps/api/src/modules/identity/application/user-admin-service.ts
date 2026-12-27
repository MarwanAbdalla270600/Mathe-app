import type { AdminUserDto, UpdateAdminUser } from '@mmp/contracts';
import { domainError, err, ok, type DomainError, type Result } from '@mmp/domain';

/** Port: Konten lesen und ändern (Kontoverwaltung der Administration). */
export interface UserAdminRepository {
  list(): Promise<AdminUserDto[]>;
  find(id: string): Promise<AdminUserDto | null>;
  update(id: string, input: UpdateAdminUser): Promise<void>;
  /** Konto samt allen Lerndaten endgültig löschen (wie Art. 17 DSGVO) */
  delete(id: string): Promise<void>;
  countAdmins(): Promise<number>;
}

type AdminError = DomainError<'NOT_FOUND' | 'SELF' | 'LAST_ADMIN'>;

/**
 * Kontoverwaltung: Rollen vergeben, E-Mail-Adressen bestätigen, Konten löschen.
 * Schutzregeln: Das eigene Konto lässt sich hier weder herabstufen noch löschen,
 * und es bleibt immer mindestens ein Admin-Konto übrig.
 */
export class UserAdminService {
  constructor(private readonly repo: UserAdminRepository) {}

  list(): Promise<AdminUserDto[]> {
    return this.repo.list();
  }

  async update(
    actorId: string,
    id: string,
    input: UpdateAdminUser,
  ): Promise<Result<AdminUserDto, AdminError>> {
    const target = await this.repo.find(id);
    if (!target) return err(domainError('NOT_FOUND', 'Konto nicht gefunden.'));
    const demotes = target.role === 'admin' && input.role !== undefined && input.role !== 'admin';
    if (demotes && id === actorId)
      return err(domainError('SELF', 'Die eigene Admin-Rolle kann man nicht selbst entziehen.'));
    if (demotes && (await this.repo.countAdmins()) <= 1)
      return err(domainError('LAST_ADMIN', 'Es muss mindestens ein Admin-Konto bleiben.'));
    await this.repo.update(id, input);
    return ok((await this.repo.find(id))!);
  }

  async delete(actorId: string, id: string): Promise<Result<null, AdminError>> {
    if (id === actorId)
      return err(domainError('SELF', 'Das eigene Konto bitte über das Profil löschen.'));
    const target = await this.repo.find(id);
    if (!target) return err(domainError('NOT_FOUND', 'Konto nicht gefunden.'));
    if (target.role === 'admin' && (await this.repo.countAdmins()) <= 1)
      return err(domainError('LAST_ADMIN', 'Es muss mindestens ein Admin-Konto bleiben.'));
    await this.repo.delete(id);
    return ok(null);
  }
}
