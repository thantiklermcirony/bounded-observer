import Mathlib

/-!
Algebraic and norm steps for the finite quantum reader.
No Schrödinger evolution or measurement postulate is inferred by these lemmas.
-/
namespace ExpandingReader
noncomputable section

theorem root_gap {a b s t m : ℝ} (sum : 0 < a+b)
    (ha : a^2=s) (hb : b^2=t) (ht : s-t=m) :
    a-b=m/(a+b) := by
  apply (eq_div_iff sum.ne').mpr
  nlinarith

theorem bound_lower {z : ℝ} (h : z^2 ≤ (0.04:ℝ)^2 + 2*0.0026*z + 0.000020) :
    z<0.044 := by
  by_contra! hu
  nlinarith

theorem norm_transfer {E : Type*} [NormedAddCommGroup E]
    {U : E → E} (hU : ∀ a b, ‖U a - U b‖ = ‖a - b‖)
    {a b c : E} {x y : ℝ}
    (ha : ‖a-b‖ ≤ x) (hb : ‖U b - c‖ ≤ y) :
    ‖U a - c‖ ≤ x+y := by
  calc
    _ ≤ ‖U a - U b‖ + ‖U b - c‖ := by simpa only [dist_eq_norm] using (dist_triangle (U a) (U b) c)
    _ ≤ _ := add_le_add (by rw [hU]; exact ha) hb

theorem outside {E : Type*} [NormedAddCommGroup E]
    {P : E → E} (hP : ∀ a b, ‖P a - P b‖ ≤ ‖a - b‖)
    {v w : E} (hidden : P w = 0) :
    ‖P v‖ ≤ ‖v-w‖ := by
  simpa [hidden] using hP v w

theorem pulse_cancel (c s t : ℝ) (angles : 1+2*t=0) :
    c^3-c*s^2*(1+2*t)=c^3 := by rw [angles]; ring

theorem early_copy_bound (a : ℝ) (ha : 0 ≤ a) (he : a ≤ 0.00002494) :
    Real.sqrt (2*a) ≤ 0.007063 := by
  have := Real.sq_sqrt (show 0 ≤ 2*a by positivity)
  nlinarith

theorem late_copy_bound (b : ℝ) (hb : 0 ≤ b) (hl : b ≤ 0.000007994) :
    Real.sqrt (2*b) ≤ 0.004 := by
  have := Real.sq_sqrt (show 0 ≤ 2*b by positivity)
  nlinarith

theorem two_codes (a b err : ℝ) (ha : 0 ≤ a) (he : a ≤ 0.00002494)
    (hb : 0 ≤ b) (hl : b ≤ 0.000007994) (herr : 0 ≤ err)
    (hd : err ≤ 2*(0.000030+0.000023)+Real.sqrt (2*a)+Real.sqrt (2*b)) :
    0.999875 < 1-err^2 := by
  have e : err ≤ 0.01118 := by
    linarith [early_copy_bound a ha he, late_copy_bound b hb hl]
  nlinarith

#print axioms root_gap
#print axioms bound_lower
#print axioms norm_transfer
#print axioms outside
#print axioms pulse_cancel
#print axioms early_copy_bound
#print axioms late_copy_bound
#print axioms two_codes
end
end ExpandingReader
