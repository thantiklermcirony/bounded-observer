import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Algebraic steps for the coherent sign-alphabet bounds. -/
namespace ClockLetters

theorem mode_occupation (n q : ℝ) :
    4 * ((n*q)^2 + (q/2)^2) = (4*n^2+1)*q^2 := by ring

theorem harmonic_ratio (n : ℝ) (h : 2 ≤ n) :
    32*(4*n^2+1) ≤ 4*n*17*n^2 := by
  have hh : 0 ≤ (n-2)*(68*n^2+8*n+16) :=
    mul_nonneg (by linarith) (by nlinarith [sq_nonneg n])
  linarith

theorem half_support (u v : ℝ) (h : u ≤ v) :
    5/4*u+17/32*v ≤ 57/64*(u+v) := by linarith

theorem dual_pos (a b x y s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : s^2=1) :
    (a*x+s*b*y)^2 ≤ (a+b)*(a*x^2+b*y^2) := by
  have e : (a+b)*(a*x^2+b*y^2)-(a*x+s*b*y)^2 = a*b*(x-s*y)^2 := by
    linear_combination -(a*b*y^2+b^2*y^2)*hs
  linarith [mul_nonneg (mul_nonneg ha hb) (sq_nonneg (x-s*y))]

theorem dual_trace (a b : ℝ) (h : a^2+b^2=1) :
    (a+b)*(a+b)/2=(1+2*a*b)/2 := by linear_combination h/2

theorem overlap (a b : ℝ) (h : a^2+b^2=1) :
    (a^2-b^2)^2+(2*a*b)^2=1 := by linear_combination (a^2+b^2+1)*h

theorem invert_target (t z : ℝ) (ht : 1/2 ≤ t) (hz : 0 ≤ z) :
    t ≤ (1+z)/2 ↔ 1-z^2 ≤ 4*t*(1-t) := by
  constructor
  · intro h
    nlinarith [mul_nonneg (show 0 ≤ z-(2*t-1) by linarith)
      (show 0 ≤ z+(2*t-1) by linarith)]
  · intro h
    by_contra! hh
    nlinarith [mul_pos (show 0 < 2*t-1-z by linarith)
      (show 0 < 2*t-1+z by linarith)]

theorem centered_bound (m x y : ℝ) (h : x ≤ (m-1)*y) :
    m*x ≤ (m-1)*(x+y) := by linarith

theorem simplex_monotone (x y u v b : ℝ)
    (h1 : x^2+y^2=1) (h2 : u^2+v^2=1)
    (hy : y ≤ v) (hpos : 0 < x+u)
    (hangle : v+y ≤ b*(x+u)) :
    x+b*y ≤ u+b*v := by
  have h := mul_le_mul_of_nonneg_left hangle (sub_nonneg.mpr hy)
  by_contra! hbad
  have hprod := mul_pos (sub_pos.mpr hbad) hpos
  linarith

theorem gram_spectrum (m r : ℝ) :
    1+(m-1)*r+(m-1)*(1-r)=m := by ring

theorem square_root_error (l : ℝ) (h : 0 ≤ l) :
    (l-1)^2 ≤ (l^2-1)^2 := by
  have v := mul_nonneg (sq_nonneg (l-1)) (show 0 ≤ l^2+2*l by nlinarith)
  linarith

theorem distinct_average (n d : ℝ) (h : 1 ≤ d) :
    n-d ≤ n-1 := by linarith

theorem cutoff (p u v : ℝ) (h : p ≤ u+v) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hp : 0 ≤ p) : p^2 ≤ u^2+2*u*v+v^2 := by
  nlinarith [mul_nonneg (show 0 ≤ u+v-p by linarith) (show 0 ≤ u+v+p by linarith)]

end ClockLetters

#print axioms ClockLetters.mode_occupation
#print axioms ClockLetters.harmonic_ratio
#print axioms ClockLetters.half_support
#print axioms ClockLetters.dual_pos
#print axioms ClockLetters.dual_trace
#print axioms ClockLetters.overlap
#print axioms ClockLetters.invert_target
#print axioms ClockLetters.centered_bound
#print axioms ClockLetters.simplex_monotone
#print axioms ClockLetters.gram_spectrum
#print axioms ClockLetters.square_root_error
#print axioms ClockLetters.distinct_average
#print axioms ClockLetters.cutoff
