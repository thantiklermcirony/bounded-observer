import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Drift498

variable {E : Type*} [NormedAddCommGroup E]

theorem follow (T : E → E) (u : ℕ → E) (d : E)
    (h : ∀ v w, ‖T v - T w‖ ≤ ‖v - w‖) (hu : ∀ j, u (j+1) = T (u j))
    (n : ℕ) : ‖u n - d‖ ≤ ‖u 0 - d‖ + n * ‖T d - d‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [hu, Nat.cast_succ]
    calc
      _ ≤ ‖T (u n) - T d‖ + ‖T d - d‖ := by
        simpa only [sub_add_sub_cancel] using norm_add_le (T (u n) - T d) (T d - d)
      _ ≤ _ := by linarith [h (u n) d]

theorem telescope (u : ℕ → E) (n : ℕ) :
    (∑ j ∈ Finset.range n, (u (j+1) - u j)) = u n - u 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, sub_add_sub_cancel' ]

theorem improved (T : E → E) (u : ℕ → E) (d : E)
    (h : ∀ v w, ‖T v - T w‖ ≤ ‖v - w‖) (hu : ∀ j, u (j+1) = T (u j))
    (n : ℕ) : ‖∑ j ∈ Finset.range n, (u (j+1) - u j)‖ ≤
    2 * ‖u 0 - d‖ + n * ‖T d - d‖ := by
  rw [telescope]
  calc
    _ ≤ ‖u n - d‖ + ‖d - u 0‖ := by
      simpa only [sub_add_sub_cancel] using norm_add_le (u n - d) (d - u 0)
    _ ≤ _ := by rw [norm_sub_rev d]; linarith [follow T u d h hu n]

theorem scale (s a b err u J r : ℝ) (hs : 0 ≤ s)
    (hj : 0 < J) (hl : 1 ≤ J*r) (ha : 0 ≤ a)
    (hd : u ≤ a*s) (hb : J*err ≤ 2*u+J*(b*s*r)) :
    err ≤ (2*a+b)*s*r := by
  apply le_of_mul_le_mul_left _ hj
  nlinarith only [hd, hb, mul_le_mul_of_nonneg_right hl (mul_nonneg ha hs)]

end Drift498

#print axioms Drift498.follow
#print axioms Drift498.telescope
#print axioms Drift498.improved
#print axioms Drift498.scale
