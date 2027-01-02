import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! The unnormalized partial-transpose cubic equals the ordered, alternating
six-link contraction. f is a matrix entry, g its formal conjugate.
No unitarity, metric, division or choice of conjugation is needed. -/
namespace ThreeCopies
open Finset
variable {D Q K : Type*} [Fintype D] [Fintype Q] [CommSemiring K]

abbrev Cell (Q : Type*) := (Q × Q) × (Q × Q) × (Q × Q)

def t (f g : D → Q → Q → K) (x y : Q × Q) :=
  ∑ i, f i x.1 y.2 * g i y.1 x.2

def six (f g : D → Q → Q → K) (i j k : D) (x y z : Q × Q) :=
  f i x.1 y.2 * g j z.1 y.2 * f k z.1 x.2 *
  g i y.1 x.2 * f j y.1 z.2 * g k x.1 z.2

omit [Fintype Q] in
theorem expand (f g : D → Q → Q → K) (x y z : Q × Q) :
    t f g x y * t f g y z * t f g z x =
    ∑ i, ∑ j, ∑ k, six f g i j k x y z := by
  unfold t
  rw [mul_assoc]
  -- First expand the outer product, then split the remaining two sums.
  simp only [sum_mul]
  simp only [mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  apply sum_congr rfl
  intro k _
  unfold six
  ring

def cubic (f g : D → Q → Q → K) :=
  ∑ r : Cell Q, t f g r.1 r.2.1 * t f g r.2.1 r.2.2 * t f g r.2.2 r.1

def ringTrace (f g : D → Q → Q → K) (i j k : D) :=
  ∑ r : Cell Q, six f g i j k r.1 r.2.1 r.2.2

theorem identity (f g : D → Q → Q → K) :
    cubic f g = ∑ i, ∑ j, ∑ k, ringTrace f g i j k := by
  unfold cubic ringTrace
  simp_rw [expand f g]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  rw [sum_comm]

end ThreeCopies
#print axioms ThreeCopies.expand
#print axioms ThreeCopies.identity
