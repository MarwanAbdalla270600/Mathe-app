/**
 * Basis aller Domain Events. Bounded Contexts kommunizieren über Events
 * statt über gegenseitige Tabellenzugriffe (siehe docs/architecture/context-map.md).
 */
export interface DomainEvent<TType extends string = string, TPayload = unknown> {
  readonly type: TType;
  readonly occurredAt: Date;
  readonly payload: TPayload;
}
