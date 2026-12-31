import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside522.Reduce

variable {R S : Type*} [Ring R] [Ring S]

/-- Ordered telescoping in a possibly noncommutative ring. Only z and V
need commute. No commutation between V, U and B is used. -/
theorem telescope (z V U B : R) (n : ℕ) (comm : Commute z V) (diff : V-U = z*B) :
    z * (∑ j ∈ Finset.range n, V^j * B * U^(n-1-j)) = V^n - U^n := by
  let F := fun j : ℕ => V^j * U^(n-j)
  rw [Finset.mul_sum]
  calc
    _ = ∑ j ∈ Finset.range n, (F (j+1) - F j) := by
      apply Finset.sum_congr rfl
      intro j hj
      have lt := Finset.mem_range.mp hj
      unfold F
      rw [← mul_assoc, ← mul_assoc, (comm.pow_right j).eq, mul_assoc (V^j) z B,
        ← diff, mul_sub, sub_mul, pow_succ V,
        show n-(j+1) = n-1-j by omega, show n-j = (n-1-j)+1 by omega,
        pow_succ' U, mul_assoc (V^j) U]
    _ = V^n - U^n := by
      rw [Finset.sum_range_sub]
      simp [F]

/-- Cancel before passing to the quotient. After reduction both ends
have the same image, but the ordered insertion of B survives. -/
theorem reduce (f : R →+* S) (z V U B : R) (n : ℕ)
    (central : ∀ x : R, z*x = x*z)
    (cancel : ∀ x y : R, z*x = z*y → x = y)
    (zero : f z = 0) (diff : V-U = z*B) (power : V^n - U^n = z) :
    (∑ j ∈ Finset.range n, (f U)^j * f B * (f U)^(n-1-j)) = 1 := by
  have h := telescope z V U B n (central V) diff
  have exactSum : (∑ j ∈ Finset.range n, V^j * B * U^(n-1-j)) = 1 :=
    cancel _ _ (h.trans (power.trans (mul_one z).symm))
  have equal : f V = f U := by
    apply sub_eq_zero.mp
    rw [← map_sub, diff, map_mul, zero, zero_mul]
  simpa only [map_sum, map_mul, map_pow, map_one, equal] using congrArg f exactSum

end Inside522.Reduce

#print axioms Inside522.Reduce.telescope
#print axioms Inside522.Reduce.reduce
