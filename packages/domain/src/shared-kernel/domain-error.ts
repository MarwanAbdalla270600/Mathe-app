/** Fachlicher Fehler mit stabilem, maschinenlesbarem Code (wird u. a. auf RFC-9457-Problem-Types abgebildet). */
export interface DomainError<TCode extends string = string> {
  readonly code: TCode;
  readonly message: string;
}

export const domainError = <TCode extends string>(
  code: TCode,
  message: string,
): DomainError<TCode> => ({
  code,
  message,
});
