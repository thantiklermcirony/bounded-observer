import Mathlib

namespace Inside91.Frame
open scoped RealInnerProductSpace

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

def loss (x : V) := ‖x‖^2

theorem difference (c x : V) :
    (loss (c+x)-loss (c-x))/4 = ⟪c,x⟫ := by
  rw [loss, loss, norm_add_sq_real, norm_sub_sq_real]
  ring

theorem blindBlocks (c x : V) (h : ⟪c,x⟫ = 0) : loss (c+x) = loss (c-x) := by
  linarith [difference c x]

theorem crossPhase (p t : ℝ) :
    p*t - p*(p*t) = (p-p^2)*t := by ring

theorem probeCone (t : ℝ) (x : V) (e : V) (he : ‖e‖ = 1) :
    (∀ v : V, ‖v‖ = 1 → 0 ≤ t + ⟪x,v⟫) ↔ ‖x‖ ≤ t := by
  constructor
  · intro h
    by_cases hx : x = 0
    · simpa [hx] using h e he
    have hp := norm_pos_iff.mpr hx
    have hu : ‖-(‖x‖⁻¹ • x)‖ = 1 := by
      rw [norm_neg, norm_smul, Real.norm_eq_abs, abs_of_pos (by positivity), inv_mul_cancel₀ hp.ne']
    have q := h _ hu
    rw [inner_neg_right, inner_smul_right, real_inner_self_eq_norm_sq, sq,
      ← mul_assoc, inv_mul_cancel₀ hp.ne', one_mul] at q
    linarith
  · intro h v hv
    have hu := abs_real_inner_le_norm x v
    rw [hv, mul_one] at hu
    linarith [(abs_le.mp hu).1]

theorem comparedCost (t r : ℝ) :
    2*(t/3)^2 + (-2*t/3)^2 + 2*r^2 =
        3*(2*t^2/9 + 2*r^2/3) := by ring

theorem staticBalance (a b k u : ℝ) (h : 0 < a+b)
    (ht : 0 = -u+k*a) (hs : 2 = u+k*b) :
    k = 2/(a+b) ∧ u = 2*a/(a+b) := by
  constructor
  · apply (eq_div_iff h.ne').mpr
    linarith
  · apply (eq_div_iff h.ne').mpr
    linear_combination (a+b)*ht - a*ht - a*hs

end Inside91.Frame
open Inside91.Frame
#print axioms difference
#print axioms blindBlocks
#print axioms crossPhase
#print axioms probeCone
#print axioms comparedCost
#print axioms staticBalance
