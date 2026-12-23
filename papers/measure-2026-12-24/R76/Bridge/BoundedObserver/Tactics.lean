import Mathlib

/-!
# One algebra tactic

`alg` is for goals that are identities of real algebra. It tries, in order: `ring1`; clearing
denominators and then `ring1`; clearing denominators alone; and `simp` with and without `ring1`.

A denominator is cleared only if a hypothesis says it is nonzero, written with its variables in
the order in which they first appear in the goal. Where that is not the case the proofs in this
library clear the denominator by hand with `eq_div_iff` and `div_mul_cancel₀`.
-/

namespace BoundedObserver

/-- Try to close an identity of real algebra. -/
macro "alg" : tactic =>
  `(tactic| first | ring1 | (field_simp; ring1) | field_simp | (simp; ring1) | simp)

end BoundedObserver
