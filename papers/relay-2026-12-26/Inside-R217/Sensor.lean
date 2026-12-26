import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Sensor217
noncomputable section

theorem first_mean {p R : ℝ} (hr : 0 < R) (s : ℝ) :
    (p/R)*(s*R) = s*p := by field_simp

theorem second_mean {p R : ℝ} (hr : 0 < R) (s : ℝ) :
    s*R - (p/R)*(s*R) = s*(R-p) := by
  rw [first_mean hr]
  ring

theorem variance_cost {p R : ℝ} (hp : 0 ≤ p) (hr : 0 < R) (hl : p ≤ R) :
    0 ≤ p*(1-p/R) := by
  exact mul_nonneg hp (sub_nonneg.mpr ((div_le_iff₀ hr).mpr (by linarith)))

theorem first_variance {p R : ℝ} (hr : 0 < R) :
    (p/R)^2*R+p*(1-p/R)=p := by
  field_simp
  ring

theorem second_variance {p R : ℝ} (hr : 0 < R) :
    (1-p/R)^2*R+p*(1-p/R)=R-p := by
  field_simp
  ring

theorem orthogonal {p R : ℝ} (hr : 0 < R) :
    (p/R)*(1-p/R)*R-p*(1-p/R)=0 := by
  field_simp
  ring

theorem termwise {x y : ℝ} :
    (x-y)^2 ≤ 2*(x^2+y^2) := by nlinarith only [sq_nonneg (x+y)]

theorem turns {h q C n T s : ℝ} (ht : 0 ≤ T) (hc : 0 ≤ C)
    (hq : 0 ≤ q) (hh : 0 < h) (dur : T*h ≤ n)
    (bound : s ≤ C*(h^2*q^2+h^3*q)) :
    T*s ≤ C*n*(h*q^2+h^2*q) := by
  have e := mul_le_mul_of_nonneg_right dur
    (mul_nonneg hc (add_nonneg (mul_nonneg hh.le (sq_nonneg q))
    (mul_nonneg (sq_nonneg h) hq)))
  linarith only [e,mul_le_mul_of_nonneg_left bound ht]

theorem aperture {t T u r : ℝ} (lo : T/4 ≤ t) (hi : t ≤ 3*T/4)
    (pos : r ≤ T/8) (lag : |u| ≤ r) :
    r ≤ t-u ∧ r ≤ T-(t-u) := by
  obtain ⟨a,b⟩ := abs_le.mp lag
  constructor <;> linarith
end
end Sensor217

#print axioms Sensor217.first_mean
#print axioms Sensor217.second_mean
#print axioms Sensor217.variance_cost
#print axioms Sensor217.first_variance
#print axioms Sensor217.second_variance
#print axioms Sensor217.orthogonal
#print axioms Sensor217.termwise
#print axioms Sensor217.turns
#print axioms Sensor217.aperture
