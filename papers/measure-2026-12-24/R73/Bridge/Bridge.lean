import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace SmoothDiamond
-- Residual for projection in a space form, including the flat affine limit.
theorem normDefect (m D x r a : ℝ) (m2 : m=1-a)
    (md : 2*x=D-a) :
    m + 2*r*x + r^2*D - 1 = (1+r)*(r*D-a) := by
  linear_combination m2 + r*md

theorem smallRoot (E A B d : ℝ) (r : d^2=B^2-A*E)
    (nz : B+d ≠ 0) :
    E+2*B*(-E/(B+d))+A*(-E/(B+d))^2=0 := by
  field_simp
  linear_combination E*r

theorem edgeUpdate (l r s k : ℝ) :
    (1+k)*(l+r)/2-k*s-l = (1+k)/2*(r-s)-(1-k)/2*(l-s) := by ring

theorem edgeStable (p q t B : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1)
    (hp : |p| ≤ B) (hq : |q| ≤ B) :
    |(1+t)/2*p - (1-t)/2*q| ≤ B := by
  obtain ⟨p1,p2⟩ := abs_le.mp hp
  obtain ⟨q1,q2⟩ := abs_le.mp hq
  apply abs_le.mpr
  constructor
  · nlinarith [mul_nonneg (show 0 ≤ 1+t by linarith) (sub_nonneg.mpr p1),
      mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr q2)]
  · nlinarith [mul_nonneg (show 0 ≤ 1+t by linarith) (sub_nonneg.mpr p2),
      mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr q1)]

theorem combineBounds (v u h C k w z : ℝ) (hh : 0 ≤ h) (h1 : h ≤ 1)
    (hc : 0 ≤ C) (hk : 0 ≤ k)
    (hv : 0 ≤ v) (hu : 0 ≤ u)
    (a : w ≤ v+C*h*(u+v)+k*h^3) (b : z ≤ u+h*w) :
    z+w ≤ (1+(1+2*C)*h)*(u+v)+2*k*h^3 := by
  have c := mul_nonneg (sub_nonneg.mpr h1) (show 0 ≤ C*h*(u+v)+k*h^3 from
    add_nonneg (mul_nonneg (mul_nonneg hc hh) (add_nonneg hu hv))
      (mul_nonneg hk (pow_nonneg hh _)))
  linarith [mul_le_mul_of_nonneg_left a hh, mul_nonneg hh hu]

theorem accumulated (D : ℕ → ℝ) (a b : ℝ) (ha : 1 ≤ a) (hb : 0 ≤ b)
    (step : ∀ n, D (n+1) ≤ a * D n + b) (n : ℕ) :
    D n ≤ a^n * (D 0 + n*b) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have m := mul_le_mul_of_nonneg_left ih (show 0 ≤ a by linarith)
    have t := mul_le_mul_of_nonneg_right (one_le_pow₀ ha (n:=n+1)) hb
    rw [pow_succ'] at t ⊢
    push_cast
    linarith [step n]

theorem scaleMargin (e a k : ℝ) (ea : e ≤ 0.0000023)
    (ha : 0.045*a ≤ e) (hk : k ≤ 0.00000003 + 0.004*a) :
    k < 0.000000235 := by linarith

theorem ratioCorrection (r t : ℝ) :
    (t+r/2)^2 - t*(t+r) = r^2/4 := by ring

end SmoothDiamond

#print axioms SmoothDiamond.normDefect
#print axioms SmoothDiamond.smallRoot
#print axioms SmoothDiamond.edgeUpdate
#print axioms SmoothDiamond.edgeStable
#print axioms SmoothDiamond.combineBounds
#print axioms SmoothDiamond.accumulated
#print axioms SmoothDiamond.scaleMargin
#print axioms SmoothDiamond.ratioCorrection
