import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Matrix.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace Matched
open Matrix
variable {ι : Type*} [Fintype ι] {K : Type*} [CommRing K]

-- A bipartite vector is represented by its coefficient matrix.
def second (B T : Matrix ι ι K) : Matrix ι ι K := T * B.transpose

theorem second_entries (B T : Matrix ι ι K) (i j : ι) :
    second B T i j = ∑ k, B j k * T i k := by
  simp only [second, Matrix.mul_apply, Matrix.transpose_apply]
  exact Finset.sum_congr rfl (fun k _ => mul_comm _ _)

theorem pointers (A B T : Matrix ι ι K) :
    A * second B.transpose T = second B.transpose (A * T) := by
  simp [second, Matrix.mul_assoc]

variable [DecidableEq ι]

theorem matched (B : Matrix ι ι K) :
    second B.transpose 1 = B * 1 := by simp [second]

theorem word (A B : Matrix ι ι K) :
    A * second B.transpose 1 = A * B := by simp [second]

theorem mismatch (A B : Matrix ι ι K) :
    second B.transpose (A * 1) - B * (A * 1) = A * B - B * A := by
  simp [second]

theorem commutator_survives (A B : Matrix ι ι K) (order : A * B ≠ B * A) :
    second B.transpose (A * 1) ≠ B * (A * 1) := by
  simpa [second] using order

theorem mixture_floor (l pure mixed lower : ℝ)
    (hl : 0 ≤ l) (hu : l ≤ 1) (hp : 0 ≤ pure) (hm : lower ≤ mixed) :
    l * lower ≤ (1-l) * pure + l * mixed := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) hp, mul_le_mul_of_nonneg_left hm hl]

theorem mixture_ceiling (l mixed base loss : ℝ) (hl : 0 ≤ l)
    (hm : mixed ≤ base + loss) :
    (1-l) * 0 + l * mixed ≤ l * base + l * loss := by
  rw [mul_zero, zero_add, ← mul_add]
  exact mul_le_mul_of_nonneg_left hm hl

theorem compression_cost (s t a k b : ℝ)
    (second_diff : s ≤ k*b^2) (new_cross : |t| ≤ k*b^2)
    (old_cross : |a| ≤ 3*k*b^2) :
    s - 2*(t-a) ≤ 9*k*b^2 := by
  linarith [(abs_le.mp new_cross).1, (abs_le.mp old_cross).2]

end Matched
#print axioms Matched.second_entries
#print axioms Matched.pointers
#print axioms Matched.matched
#print axioms Matched.word
#print axioms Matched.mismatch
#print axioms Matched.commutator_survives
#print axioms Matched.mixture_floor
#print axioms Matched.mixture_ceiling
#print axioms Matched.compression_cost
