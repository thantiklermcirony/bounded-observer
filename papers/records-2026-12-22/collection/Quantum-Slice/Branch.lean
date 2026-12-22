import Mathlib
namespace Branch

theorem solution (v u d l s : ℝ) (hv : v > 0) (hl : l > 0)
    (root : s^2 = d^2-2*v*l*u) :
    let H := (d-s)/l
    u-d*H/v+l*H^2/(2*v)=0 ∧ (d-l*H)/v=s/v := by
  dsimp
  constructor
  · field_simp
    nlinarith
  · field_simp
    ring

theorem future (v u d l H : ℝ) (hl : l > 0)
    (eq : l*H^2 - 2*d*H+2*v*u=0) (rate : d-l*H > 0) :
    H = (d-Real.sqrt (d^2-2*v*l*u))/l := by
  have h : d^2-2*v*l*u=(d-l*H)^2 := by
    linear_combination -l*eq
  rw [h,Real.sqrt_sq rate.le]
  field_simp
  ring

theorem scale (r a t : ℝ) (hr : 0 < r) (ha : 0 < a) :
    t^2 / (2*a^6) + 3*r^2/(2*a^2) =
      (t^2*(1/a)^6+3*r^2*(1/a)^2)/2 ∧
    (a/r)^3 * (t/a^3) = t/r^3 := by
  constructor <;> field_simp

theorem allowance (v t b g H : ℝ) (expansion : 6*g*H^2=(t^2+3*b^2)/2)
    (ratio : 0 < v) (time : 0 < t) :
    (-6*g*H^2+3*b^2/2)*v < 0 := by
  exact mul_neg_of_neg_of_pos (by nlinarith) ratio

#print axioms solution
#print axioms future
#print axioms scale
#print axioms allowance
end Branch
