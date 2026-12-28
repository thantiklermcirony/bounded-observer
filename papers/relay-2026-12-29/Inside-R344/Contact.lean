import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
R344. Calibration at one site whose occupation is preserved. The moment
expressions are the hypothesis from repeated fresh conditional trials.
-/

namespace Contact344
variable {p a b : ℝ}

noncomputable def mix (p a b : ℝ) : ℝ := p*a+(1-p)*b

theorem variance (p a b : ℝ) :
    mix p (a^2) (b^2) - (mix p a b)^2 = p*(1-p)*(a-b)^2 := by
  unfold mix
  ring

theorem contrast (hp : 0 < p) (hq : p < 1) :
    0 < mix p (a^2) (b^2) - (mix p a b)^2 ↔ a ≠ b := by
  rw [variance]
  have h : 0 < p*(1-p) := mul_pos hp (sub_pos.mpr hq)
  constructor
  · intro ht he
    simp [he] at ht
  · intro he
    exact mul_pos h (sq_pos_of_ne_zero (sub_ne_zero.mpr he))

theorem recover_sum (hp : 0 < p) (hq : p < 1) (diff : a ≠ b) :
    (mix p (a^3) (b^3) - mix p a b * mix p (a^2) (b^2)) /
    (mix p (a^2) (b^2) - (mix p a b)^2) = a+b := by
  apply (div_eq_iff ((contrast hp hq).mpr diff).ne').mpr
  unfold mix
  ring

theorem recover_product (p a b : ℝ) :
    (a+b)*mix p a b - mix p (a^2) (b^2) = a*b := by
  unfold mix
  ring

theorem root (a b t : ℝ) :
    t^2 - (a+b)*t + a*b = 0 ↔ t = a ∨ t = b := by
  rw [show t^2-(a+b)*t+a*b = (t-a)*(t-b) by ring, mul_eq_zero, sub_eq_zero, sub_eq_zero]

theorem probability (p : ℝ) (diff : a ≠ b) :
    (b-mix p a b)/(b-a) = p := by
  apply (div_eq_iff (sub_ne_zero.mpr diff.symm)).mpr
  unfold mix
  ring

theorem left (hp : 0 < p) (diff : a ≠ b) (x y : ℝ) :
    (b*mix p x y-mix p (a*x) (b*y))/((b-a)*p) = x := by
  apply (div_eq_iff (mul_ne_zero (sub_ne_zero.mpr diff.symm) hp.ne')).mpr
  unfold mix
  ring

theorem right (hq : p < 1) (diff : a ≠ b) (x y : ℝ) :
    (mix p (a*x) (b*y)-a*mix p x y)/((b-a)*(1-p)) = y := by
  apply (div_eq_iff (mul_ne_zero (sub_ne_zero.mpr diff.symm) (sub_pos.mpr hq).ne')).mpr
  unfold mix
  ring

#print axioms variance
#print axioms contrast
#print axioms recover_sum
#print axioms recover_product
#print axioms root
#print axioms probability
#print axioms left
#print axioms right
end Contact344
