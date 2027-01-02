import Mathlib

namespace WaveBounds

theorem energy (x y : ℝ) : (x+y)^2 ≤ 2*(x^2+y^2) := by
  nlinarith [sq_nonneg (x-y)]

theorem obstruction (a b q : ℝ) (h : q ≤ a+b)
    (pos : 0 ≤ q) (low : 2*(2359/100)*(789/100000-22/1000000*(2401/100+2/1000))^2 ≤ q^2) :
    (252/10000:ℝ)^2 < (a^2+b^2)/2 := by
  linarith [energy a b, pow_le_pow_left₀ pos h 2]

theorem nonlinear (a b : ℝ) (h : 252/10000 < a) (e : a-b ≤ 42/10000) :
    441/1000000 < b^2 := by
  have s : 21/1000 < b := by linarith
  nlinarith

theorem common (x y d : ℝ) (h : d^2 ≤ x*y) (hd : 13 < d)
    (a : 0 ≤ x) (b : 0 ≤ y) : 26 < x+y := by
  by_contra! u
  have e := mul_nonneg (sub_nonneg.mpr u) (show 0 ≤ 26+(x+y) by linarith)
  nlinarith [sq_nonneg (x-y)]

theorem scale (r : ℝ) (h : r ≠ 0) :
    (2*r)/(1000000*r)=1/500000 := by field_simp; ring

theorem attenuation (z b : ℝ) (hz : |z| ≤ 83/100000) (hu : b ≤ 12) :
    b*z^2 < 83/10^7 := by
  have e := pow_le_pow_left₀ (abs_nonneg z) hz 2
  rw [sq_abs] at e
  nlinarith [mul_le_mul_of_nonneg_right hu (sq_nonneg z)]

theorem improvement (a b : ℝ) (hlo : 441/10^6 < a) (hup : b < 25/10^6) :
    17*b < a := by linarith

theorem protectedCost (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ht : a^2 ≤ 62/100000000) (h : b ≤ a+42/10000+3/10^12) :
    b^2 < 25/10^6 := by
  have u : a < 79/100000 := by nlinarith
  have w : b < 5/1000 := by linarith
  nlinarith

end WaveBounds

#print axioms WaveBounds.energy
#print axioms WaveBounds.obstruction
#print axioms WaveBounds.nonlinear
#print axioms WaveBounds.common
#print axioms WaveBounds.scale
#print axioms WaveBounds.attenuation
#print axioms WaveBounds.improvement
#print axioms WaveBounds.protectedCost
