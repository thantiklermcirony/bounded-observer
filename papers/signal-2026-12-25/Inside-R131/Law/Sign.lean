import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Sign
open Finset
noncomputable section

def gap (d v : ℝ) := 1/d - 1/(d+v)
def score (a b c : ℝ) := 2*a*c - b*(a+c)

theorem localIdentity (d v : ℝ) (hd : 1 ≤ d) (hv : 0 ≤ v) :
    2*d^2*gap d (2*v) - gap 1 v - (2*d-1)^2*gap (2*d-1) (3*v) =
    2*(d-2)^2*v^2 / ((1+v)*(d+2*v)*(2*d-1+3*v)) := by
  have hp : 0 < d := by linarith
  have he : 0 < 2*d-1 := by linarith
  unfold gap
  field_simp
  ring

theorem localBound (d v : ℝ) (hd : 1 ≤ d) (hv : 0 ≤ v) :
    0 ≤ 2*d^2*gap d (2*v) - gap 1 v - (2*d-1)^2*gap (2*d-1) (3*v) := by
  rw [localIdentity d v hd hv]
  have hp : 0 < d := by linarith
  have he : 0 < 2*d-1 := by linarith
  positivity

theorem weighted (S : Finset ℕ) (d : ℝ) (v w : ℕ → ℝ)
    (hd : 1 ≤ d) (hv : ∀ i ∈ S, 0 ≤ v i) (hw : ∀ i ∈ S, 0 ≤ w i) :
    0 ≤ 2*d^2*(∑ i ∈ S, w i*gap d (2*v i)) - (∑ i ∈ S, w i*gap 1 (v i)) -
      (2*d-1)^2*(∑ i ∈ S, w i*gap (2*d-1) (3*v i)) := by
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_nonneg
  intro i hi
  convert mul_nonneg (hw i hi) (localBound d (v i) hd (hv i hi)) using 1
  ring

theorem decomposition (a b c d : ℝ) :
    (2*d-1)^2 * score a b c +
      (2*a-b)*(2*d^2*b-a-(2*d-1)^2*c) + 2*(a-d*b)^2 = 0 := by
  unfold score
  ring

theorem logBound (a b c d : ℝ) (hd : 1 ≤ d) (ha : 0 < a) (hc : 0 < c)
    (h : 0 ≤ 2*d^2*b-a-(2*d-1)^2*c) : score a b c ≤ 0 := by
  by_cases hab : b ≤ 2*a
  · have h1 := mul_nonneg (sub_nonneg.mpr hab) h
    have h2 : 0 < (2*d-1)^2 := pow_pos (by linarith) _
    exact nonpos_of_mul_nonpos_right (by linarith [decomposition a b c d, sq_nonneg (a-d*b)]) h2
  · unfold score
    nlinarith [mul_nonneg (sub_nonneg.mpr (not_le.mp hab).le) (add_pos ha hc).le]

theorem matched (a x y : ℝ) (ha : 0 < a) (hy : 0 < y)
    (hx : x^2 = 2) (h3 : y^2 = 3) (h : 0 < x) :
    0 < score a (a/x) (a/y) := by
  have h4 : 2*x > 1+y := by
    have yo : y < 2 := by nlinarith
    nlinarith [sq_nonneg (1+y-2*x)]
  unfold score
  field_simp
  nlinarith [mul_pos ha (sub_pos.mpr h4), mul_pos (sq_pos_of_pos ha) (sub_pos.mpr h4)]

theorem ratioTest (a b c : ℝ) (ha : 0 < a) (hc : 0 < c) :
    0 < score a b c ↔ b/a+b/c < 2 := by
  unfold score
  field_simp
  constructor <;> intro h <;> linarith

end
end Sign

#print axioms Sign.localIdentity
#print axioms Sign.localBound
#print axioms Sign.weighted
#print axioms Sign.decomposition
#print axioms Sign.logBound
#print axioms Sign.matched
#print axioms Sign.ratioTest
