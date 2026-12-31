import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside526.Support

open Finset
variable {I : Type} [Fintype I]

noncomputable def budget (p v : I → ℝ) : ℝ := 1 + ∑ i, |v i| / p i

theorem available (p v : I → ℝ) (pos : ∀ i, 0 ≤ p i) :
    0 < budget p v := by
  unfold budget
  exact add_pos_of_pos_of_nonneg one_pos
    (sum_nonneg fun i _ => div_nonneg (abs_nonneg _) (pos i))

theorem preserve (p v : I → ℝ) (pos : ∀ i, 0 ≤ p i)
    (zero : ∀ i, p i = 0 → v i = 0)
    (t : ℝ) (small : |t| ≤ 1 / budget p v) (i : I) :
    (p i = 0 ∧ p i + t*v i = 0) ∨ (0 < p i ∧ 0 < p i + t*v i) := by
  rcases (pos i).eq_or_lt with h | h
  · left
    exact ⟨h.symm, by rw [zero i h.symm, ← h]; ring⟩
  · right
    have hp := available p v pos
    have hi : |v i| / p i ≤ ∑ j, |v j| / p j :=
      single_le_sum (f := fun j => |v j| / p j)
        (fun j _ => div_nonneg (abs_nonneg _) (pos j)) (mem_univ i)
    have hd : |v i| / p i < budget p v := by unfold budget; linarith
    have hd' := (div_lt_iff₀ h).mp hd
    have hh : |t*v i| < p i := by
      rw [abs_mul]
      apply lt_of_le_of_lt (mul_le_mul_of_nonneg_right small (abs_nonneg _))
      rw [one_div, inv_mul_lt_iff₀ hp]
      exact hd'
    have := (abs_lt.mp hh).1
    exact ⟨h, by linarith⟩

theorem linear (p v w : I → ℝ) (b t : ℝ)
    (base : ∑ i, w i * p i = b) (dir : ∑ i, w i * v i = 0) :
    ∑ i, w i * (p i + t*v i) = b := by
  simp_rw [mul_add, mul_left_comm (w _) t]
  rw [sum_add_distrib, ← mul_sum, dir, mul_zero, add_zero, base]

theorem moves (p t : ℝ) (a : 0 < p) (b : p < 1) (c : 0 < t) :
    p - t*(p*(1-p)) < p ∧ p < p + t*(p*(1-p)) := by
  have h := mul_pos c (mul_pos a (sub_pos.mpr b))
  exact ⟨sub_lt_self _ h, lt_add_of_pos_right _ h⟩

end Inside526.Support

#print axioms Inside526.Support.available
#print axioms Inside526.Support.preserve
#print axioms Inside526.Support.linear
#print axioms Inside526.Support.moves
