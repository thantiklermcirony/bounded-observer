import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
R335. A disk transformation on a unit circle and a scalar logarithmic
estimate. The control p is strictly inside the disk. The two input
points may coincide.
-/

namespace Feedback335
noncomputable section
open scoped ComplexConjugate

def T (p z : ℂ) : ℂ := (z-p)/(1-conj p*z)

theorem denominator {p z : ℂ} (hp : ‖p‖ < 1) (hz : ‖z‖ = 1) :
    1-conj p*z ≠ 0 := by
  have h : ‖conj p*z‖ < 1 := by rw [norm_mul,Complex.norm_conj,hz,mul_one]; exact hp
  intro he
  rw [← sub_eq_zero.mp he,norm_one] at h
  exact (lt_irrefl _) h

theorem unitCircle {p z : ℂ} (hp : ‖p‖ < 1) (hz : ‖z‖ = 1) :
    ‖T p z‖ = 1 := by
  have h : 1-conj p*z = z*conj (z-p) := by
    rw [map_sub,mul_sub,Complex.mul_conj',hz]
    simp [mul_comm]
  have eq : ‖1-conj p*z‖ = ‖z-p‖ := by
    rw [h,norm_mul,hz,Complex.norm_conj,one_mul]
  unfold T
  rw [norm_div,← eq,div_self (norm_ne_zero_iff.mpr (denominator hp hz))]

theorem difference {p z w : ℂ} (hp : ‖p‖ < 1) (hz : ‖z‖ = 1) (hw : ‖w‖ = 1) :
    T p z - T p w =
      (z-w)*(1-p*conj p)/((1-conj p*z)*(1-conj p*w)) := by
  unfold T
  rw [div_sub_div _ _ (denominator hp hz) (denominator hp hw)]
  congr 1
  ring

theorem chord {p z w : ℂ} (hp : ‖p‖ < 1) (hz : ‖z‖ = 1) (hw : ‖w‖ = 1) :
    ‖T p z - T p w‖ =
      ‖z-w‖*(1-‖p‖^2)/(‖1-conj p*z‖*‖1-conj p*w‖) := by
  have h : 0 ≤ 1-‖p‖^2 := by nlinarith [norm_nonneg p]
  have eq : 1-p*conj p = ((1-‖p‖^2 : ℝ) : ℂ) := by
    rw [Complex.mul_conj']
    push_cast
    rfl
  rw [difference hp hz hw,norm_div,norm_mul,norm_mul,eq,Complex.norm_of_nonneg h]

theorem ratio {s : ℝ} (hl : s < 1) :
    1+s/2 ≤ (1-s/4)/(1-3*s/4) := by
  have h : 0 < 1-3*s/4 := by linarith
  apply (le_div_iff₀ h).mpr
  nlinarith [sq_nonneg s]

theorem logRatio {s : ℝ} (hl : s < 1) :
    s/2 ≤ Real.log ((1-s/4)/(1-3*s/4)) := by
  have ha : 0 < 1-s/4 := by linarith
  have hb : 0 < 1-3*s/4 := by linarith
  apply le_trans _ (Real.one_sub_inv_le_log_of_pos (div_pos ha hb))
  rw [inv_div,le_sub_comm,div_le_iff₀ ha]
  nlinarith [sq_nonneg s]

theorem feedbackLog {P : ℂ} (hp : ‖P‖ < 1) :
    ‖P‖^2/2 ≤ Real.log ((1-‖P‖^2/4)/(1-3*‖P‖^2/4)) :=
  logRatio (by nlinarith [norm_nonneg P])

end

#print axioms denominator
#print axioms unitCircle
#print axioms difference
#print axioms chord
#print axioms ratio
#print axioms logRatio
#print axioms feedbackLog

end Feedback335
