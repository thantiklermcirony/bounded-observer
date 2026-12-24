import Mathlib

namespace Inside92.Readout

theorem bothSpeeds (s : ℝ) :
    (s-1/2)*(s-8/9)-s/18 = (s-1)*(s-4/9) := by ring

theorem poles (s : ℝ) :
    s-8/9 = (s-4/9)/5 + 4*(s-1)/5 := by ring

theorem slowProbe (J X Y : ℝ)
    (e : (4/9-1/2)*X - (2/3)/6 * Y = 0)
    (j : J = X + Y/(3*(2/3))) : J = 3*X/4 := by
  linarith

theorem transport (B A : ℝ → ℝ) (s b a : ℝ)
    (hb : HasDerivAt B b s) (ha : HasDerivAt A a s)
    (eq : 2*B s*a+b*A s = 0) :
    HasDerivAt (fun t => B t * (A t)^2) 0 s := by
  have h := hb.mul (ha.pow 2)
  convert h using 1
  simp
  linear_combination -A s * eq

theorem redshift (D a b e r : ℝ) (hd : D ≠ 0) (ha : a ≠ 0) (hr : r ≠ 0)
    (flux : D*a*e^2 = D*b*r^2) : b/a = (e/r)^2 := by
  have h : a*e^2 = b*r^2 := by
    apply mul_left_cancel₀ hd
    linear_combination flux
  field_simp
  linarith

theorem twoTests (C I J A B R : ℝ) (c : C ≠ 0)
    (ha : I*A = C) (hb : J*B = C)
    (flux : A*R = B) : I = R*J := by
  have hn : A ≠ 0 := by
    intro h
    rw [h, mul_zero] at ha
    exact c ha.symm
  apply mul_right_cancel₀ hn
  linear_combination ha - hb - J*flux

end Inside92.Readout
open Inside92.Readout
#print axioms bothSpeeds
#print axioms poles
#print axioms slowProbe
#print axioms transport
#print axioms redshift
#print axioms twoTests
