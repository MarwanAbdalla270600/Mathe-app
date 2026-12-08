import type { EquivalenceChecker } from '@mmp/domain';
import { checkEquivalence } from '@mmp/math';

/** Adapter: Port `EquivalenceChecker` → Cortex Compute Engine (ADR-0009). */
export const mathEquivalenceChecker: EquivalenceChecker = {
  check: (expected, actual, options) => checkEquivalence(expected, actual, options).status,
};
