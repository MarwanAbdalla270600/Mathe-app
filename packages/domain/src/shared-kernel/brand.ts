declare const brand: unique symbol;

/** Nominaler Typ, damit z. B. eine `UserId` nicht versehentlich als `TaskId` übergeben wird. */
export type Brand<T, TName extends string> = T & { readonly [brand]: TName };
