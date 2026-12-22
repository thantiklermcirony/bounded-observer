import Mathlib
noncomputable section
open Finset
open scoped RealInnerProductSpace
namespace Repeat

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def damage (v y : E) : ℝ := ‖v‖^2 - ‖y‖^2 + 2*‖v-y‖^2

theorem step (v y q r : E) (py : ⟪y,q⟫ = ‖q‖^2) (pr : ⟪v,q⟫ = ⟪r,q⟫) :
    damage v (y-q) + ‖(2:ℝ) • r-q‖^2 = damage v y + 4*‖r‖^2 := by
  unfold damage
  rw [show v-(y-q) = v-y+q by abel,norm_add_sq_real,
    norm_sub_sq_real y q,norm_sub_sq_real ((2:ℝ) • r) q,
    inner_sub_left,real_inner_smul_left,py,pr,norm_smul,Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
  ring

/-- y is the unnormalised surviving vector. r is the vector rejected
from the initial state, q the one rejected from the surviving state. -/
theorem many (v : E) (y q r : ℕ → E) (init : y 0 = v)
    (updates : ∀ j, y (j+1) = y j - q j)
    (py : ∀ j, ⟪y j,q j⟫ = ‖q j‖^2)
    (pr : ∀ j, ⟪v,q j⟫ = ⟪r j,q j⟫) (m : ℕ) :
    damage v (y m) + (∑ j ∈ range m, ‖(2:ℝ) • r j - q j‖^2) =
      4 * ∑ j ∈ range m, ‖r j‖^2 := by
  induction m with
  | zero => simp [init,damage]
  | succ n ih =>
    rw [updates,sum_range_succ,sum_range_succ]
    linarith [step v (y n) (q n) (r n) (py n) (pr n)]

theorem one (v : E) (y q r : ℕ → E) (init : y 0 = v) (unit : ‖v‖ = 1)
    (updates : ∀ j, y (j+1) = y j - q j)
    (py : ∀ j, ⟪y j,q j⟫ = ‖q j‖^2)
    (pr : ∀ j, ⟪v,q j⟫ = ⟪r j,q j⟫) (m : ℕ) (b : ℝ)
    (loss : ∀ j ∈ range m, ‖r j‖^2 ≤ b) :
    1 - 4*m*b ≤ ‖y m‖^2 := by
  have me := many v y q r init updates py pr m
  have lo : 0 ≤ ∑ j ∈ range m, ‖(2:ℝ) • r j - q j‖^2 :=
    sum_nonneg fun j _ => sq_nonneg _
  have hi : (∑ j ∈ range m, ‖r j‖^2) ≤ m*b := by
    simpa using Finset.sum_le_sum loss
  unfold damage at me
  rw [unit] at me
  linarith [sq_nonneg ‖v - y m‖]

end Repeat

#print axioms Repeat.step
#print axioms Repeat.many
#print axioms Repeat.one
