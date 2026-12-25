import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace ReturnBudget
open Real

/-- Subtract a term invisible on the common idle algebra. -/
theorem cancel {R : Type*} [Ring R] (a b y d : R) :
    b*(y*d-d*y)*a - (b*y*a*d-d*(b*y*a)) =
      b*y*(d*a-a*d) + (d*b-b*d)*y*a := by
  noncomm_ring

theorem support (x : ℝ) (hx : 0 ≤ x) :
    x - 1/2 ≤ x*(log 2 + log x) := by
  rcases hx.eq_or_lt with h|h
  · rw [← h]
    norm_num
  have hi := Real.log_le_sub_one_of_pos (show 0 < (2*x)⁻¹ by positivity)
  rw [log_inv, log_mul (by norm_num) h.ne'] at hi
  have q := mul_le_mul_of_nonneg_left hi hx
  have e : x * ((2*x)⁻¹ - 1) = 1/2 - x := by
    field_simp
  rw [e] at q
  linarith

theorem entropy (p : ℝ) (h : 0 ≤ p) (u : p ≤ 1) :
    -log 2 ≤ p*log p + (1-p)*log (1-p) := by
  linarith [support p h, support (1-p) (sub_nonneg.mpr u)]

theorem binary (p q : ℝ) (h : 0 ≤ p) (u : p ≤ 1) (hq : 0 < q) (uq : q < 1) :
    p*(-log q) - log 2 ≤
      p*log (p/q) + (1-p)*log ((1-p)/(1-q)) := by
  have expand : ∀ x y : ℝ, 0 ≤ x → 0 < y →
      x*log (x/y) = x*log x - x*log y := by
    intro x y hx hy
    rcases hx.eq_or_lt with he|he
    · simp [← he]
    rw [log_div he.ne' hy.ne', mul_sub]
  rw [expand p q h hq, expand _ _ (sub_nonneg.mpr u) (sub_pos.mpr uq)]
  have v := mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr u)
    (Real.log_nonpos (sub_nonneg.mpr uq.le) (sub_le_self (1:ℝ) hq.le))
  linarith [entropy p h u]

/-- Resource inequality after data processing and the two propagation estimates. -/
theorem price (c p q r cost : ℝ) (h : 0 ≤ p) (u : p ≤ 1)
    (hq : 0 < q) (uq : q < 1) (hc : c ≤ p) (hr : 0 ≤ r)
    (tail : q ≤ exp (-r))
    (dp : p*log (p/q) + (1-p)*log ((1-p)/(1-q)) ≤ cost) :
    c*r ≤ cost + log 2 := by
  have b := Real.log_le_log hq tail
  rw [Real.log_exp] at b
  linarith [binary p q h u hq uq, mul_le_mul_of_nonneg_right hc hr,
    mul_le_mul_of_nonneg_left b h]

theorem deficit (r cost c : ℝ) (hr : 0 < r)
    (bound : c*r ≤ cost + log 2) : c ≤ (cost + log 2)/r :=
  (le_div_iff₀ hr).mpr bound

end ReturnBudget
#print axioms ReturnBudget.cancel
#print axioms ReturnBudget.support
#print axioms ReturnBudget.entropy
#print axioms ReturnBudget.binary
#print axioms ReturnBudget.price
#print axioms ReturnBudget.deficit
