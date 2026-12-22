import Mathlib

namespace FiveReturns
noncomputable section
open Real

theorem first {u : ℝ} (h : 0 < u) :
    1+3*u < (1+2*u)*(1+u) := by nlinarith

theorem second {u : ℝ} (h : 0 < u) :
    (1+2*u)^3 < (1+3*u)*(1+u)^3 := by
  nlinarith [show 0 < u^3*(2+3*u) by positivity]

theorem flat {x y z : ℝ} (hz : 0 < z) (hx : z < x) (hy : 3*z < 2*y) :
    z^2 < x^2/4+y^2/3 := by
  nlinarith [mul_pos (sub_pos.mpr hx) (by linarith : 0 < x+z),
    mul_pos (sub_pos.mpr hy) (by linarith : 0 < 2*y+3*z)]

theorem expansion (c : ℝ) :
    (1+(2*c^2-1))*(1+2*(4*c^3-3*c))-6*(2*c^2-1)^2 =
    (c-1)^2*(6+52*(c-1)+56*(c-1)^2+16*(c-1)^3) := by ring

theorem curved {c X Y Z : ℝ} (hc : 1 < c) (hz : Z=2*c^2-1)
    (hx : Z < X) (hy : 4*c^3-3*c < Y) :
    6*Z^2 < (1+X)*(1+2*Y) := by
  have h : 0 < c-1 := by linarith
  have h₁ : 0 < (c-1)^2*(6+52*(c-1)+56*(c-1)^2+16*(c-1)^3) := by positivity
  rw [← expansion c,← hz] at h₁
  have h₂ : 0 < 1+Z := by rw [hz]; nlinarith
  have h₃ : 0 < 1+2*Y := by
    have k : 1 < c^2 := by nlinarith
    nlinarith [mul_lt_mul_of_pos_right k (by linarith : 0 < c)]
  apply lt_trans (sub_pos.mp h₁)
  calc
    _ < (1+Z)*(1+2*Y) := mul_lt_mul_of_pos_left (by linarith) h₂
    _ < _ := mul_lt_mul_of_pos_right (by linarith) h₃

theorem signature {p q r : ℝ} (hp : 0 < p) (h : r^2 < p*q)
    (x y : ℝ) (ne : x ≠ 0 ∨ y ≠ 0) :
    0 < p*x^2+2*r*x*y+q*y^2 := by
  by_cases hy : y=0
  · have hx := ne.resolve_right (not_not.mpr hy)
    rw [hy]
    simpa using (show 0 < p*x^2 by positivity)
  · have g : 0 < (p*q-r^2)*y^2 := mul_pos (sub_pos.mpr h) (sq_pos_of_ne_zero hy)
    have a : 0 < p*(p*x^2+2*r*x*y+q*y^2) := by nlinarith [sq_nonneg (p*x+r*y)]
    exact pos_of_mul_pos_right a hp.le

def test (u : ℝ) := (1+2*u)^3*(1+3*u)^2-(1+u)^6
theorem expandTest (u : ℝ) :
    test u = u*(6+42*u+114*u^2+141*u^3+66*u^4-u^5) := by
  unfold test
  ring

theorem bracket :
    test ((1+5*(5596853/100000000))/(6*(5596853/100000000)^2)) < 0 ∧
    0 < test ((1+5*(5596855/100000000))/(6*(5596855/100000000)^2)) := by
  unfold test
  norm_num

#print axioms first
#print axioms second
#print axioms flat
#print axioms expansion
#print axioms curved
#print axioms signature
#print axioms expandTest
#print axioms bracket
end
end FiveReturns
