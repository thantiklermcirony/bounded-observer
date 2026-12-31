import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside527.Record

theorem derivatives (r u z : ℝ) (square : u^2=1-r^2)
    (scale : z = 1+2*r*(1-r)) :
    (1-2*r)*u^2+r*z = 1-r+r^2 ∧
    (1-2*r)*u^2+r*(2+r-r^2) = (1+r)*(1-r+r^2) := by
  rw [square, scale]
  constructor <;> ring

theorem slope (r t x y : ℝ) (hr : 0 ≤ r)
    (lt : r < t) (pos : 0 < x) (step : x ≤ y) :
    (1+r)*x < (1+t)*y := by
  have ht' : 0 < 1+t := by linarith
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_right (by linarith : 1+r < 1+t) pos)
    (mul_le_mul_of_nonneg_left step ht'.le)

theorem parity (a b c : ℝ) (ha : a ≤ 1) (h : a+b ≤ 1+c)
    (A B : ℝ) (w : B ≤ A) (pos : 0 ≤ B) :
    a*A+b*B ≤ A+c*B := by
  have h1 := mul_le_mul_of_nonneg_right ha (sub_nonneg.mpr w)
  have h2 := mul_le_mul_of_nonneg_right h pos
  linarith

theorem segment (x y p A B : ℝ) (on : x = p*A+(1-p)*B)
    (lo : 0 ≤ p) (hi : p ≤ 1) (a : A ≤ y) (b : B ≤ y) : x ≤ y := by
  rw [on]
  linarith [mul_le_mul_of_nonneg_left a lo,
    mul_le_mul_of_nonneg_left b (sub_nonneg.mpr hi)]

theorem mixture (u v x y p m c gap : ℝ)
    (lower : v ≤ m*u+c-gap) (upper : y ≤ m*x+c)
    (lo : 0 ≤ p) (hi : p ≤ 1) :
    p*v+(1-p)*y ≤ m*(p*u+(1-p)*x)+c-p*gap := by
  linarith [mul_le_mul_of_nonneg_left lower lo,
    mul_le_mul_of_nonneg_left upper (sub_nonneg.mpr hi)]

theorem error (a d : ℝ) (matchProb : (1-a)/2 ≤ d) :
    1-2*d ≤ a := by
  linarith

theorem outside (g d h e : ℝ)
    (unit : d^2+h^2 ≤ 1) (hit : 2*g-1 ≤ d) (cap : 1-h^2 ≤ e^2)
    (pe : 0 ≤ e) : g ≤ (1+e)/2 := by
  have : d ≤ e := by nlinarith
  linarith

end Inside527.Record

#print axioms Inside527.Record.derivatives
#print axioms Inside527.Record.slope
#print axioms Inside527.Record.parity
#print axioms Inside527.Record.segment
#print axioms Inside527.Record.mixture
#print axioms Inside527.Record.error
#print axioms Inside527.Record.outside
