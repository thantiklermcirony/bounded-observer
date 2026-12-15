import Mathlib

/-!
# A closing tactic for algebraic identities

`alg` closes an equation between rational expressions. It tries `ring1`, then clears denominators
with `field_simp` (using the `_ ≠ 0` facts in the context) and tries `ring1` again.
-/

namespace BoundedObserver

/-- Close an algebraic identity, clearing denominators when needed. -/
macro "alg" : tactic =>
  `(tactic| first | ring1 | (field_simp; ring1) | field_simp | (simp; ring1) | simp)

end BoundedObserver
