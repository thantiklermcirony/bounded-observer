import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Circulation
open Finset

/-- Energy-packet accounting with an arbitrary interval length n. -/
theorem arrivals (n : ℕ) (d energy : ℕ → ℝ)
    (take : ∀ j, energy (j+1) + (d j)^2 ≤ energy j) :
    energy n + ∑ j ∈ range n, (d j)^2 ≤ energy 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    linarith [take n]

theorem cauchy (n : ℕ) (d : ℕ → ℝ) :
    (∑ j ∈ range n, d j)^2 ≤ (n:ℝ)* ∑ j ∈ range n, (d j)^2 := by
  let t := ∑ j ∈ range n, d j
  have h : 0 ≤ ∑ j ∈ range n,
      ((n:ℝ)^2 * (d j)^2 - (2*(n:ℝ)*t)*d j + t^2) := by
    apply sum_nonneg
    intro j _
    nlinarith [sq_nonneg ((n:ℝ)*d j-t)]
  rw [sum_add_distrib,sum_sub_distrib, ← mul_sum, ← mul_sum] at h
  simp only [sum_const, card_range, nsmul_eq_mul] at h
  change 0 ≤ (n:ℝ)^2*_ - _*t + _ at h
  change t^2 ≤ _
  by_cases z : n = 0
  · subst n; simp [t]
  have pn : (0:ℝ)<(n:ℝ) := by exact_mod_cast Nat.pos_of_ne_zero z
  apply le_of_mul_le_mul_left _ pn
  linarith

theorem incoming {n : ℕ} {d : ℕ → ℝ} {s l : ℝ} (sl : 0 ≤ s) (ll : 0 ≤ l)
    (size : (n:ℝ) ≤ s^2) (energy : ∑ j ∈ range n, (d j)^2 ≤ l^2) :
    ∑ j ∈ range n, d j ≤ s*l := by
  have pn : (0:ℝ) ≤ n := by exact_mod_cast Nat.zero_le n
  have low := (cauchy n d).trans (mul_le_mul_of_nonneg_left energy pn)
  have hi := low.trans (mul_le_mul_of_nonneg_right size (sq_nonneg l))
  rw [← mul_pow] at hi
  nlinarith [mul_nonneg sl ll]

theorem interval {l y s h r : ℝ}
    (l0 : 0 ≤ l) (s0 : 0 ≤ s) (h0 : 0 ≤ h) (budget : r ≤ s*l)
    (flow : y^2 ≤ l^2+2*h*r+s^2*h^2) :
    y ≤ l+s*h := by
  have k : y^2 ≤ (l+s*h)^2 := by
    nlinarith [mul_le_mul_of_nonneg_left budget h0]
  nlinarith [mul_nonneg s0 h0]

theorem growth {l : ℕ → ℝ} {a : ℝ} (start : l 0 = 0)
    (step : ∀ j, l (j+1) ≤ l j+a) (n : ℕ) :
    l n ≤ (n:ℝ)*a := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [Nat.cast_succ]
    linarith [step n]

/-- Total distortion after n intervals, including partial final intervals. -/
theorem accumulate {d l count : ℕ → ℝ} {z a : ℝ}
    (initial : d 0 = 0) (empty : count 0 = 0)
    (a0 : 0 ≤ a) (limit : ∀ j, l j ≤ (j:ℝ)*a)
    (next : ∀ j, d (j+1) ≤ d j + (count (j+1)-count j)*z + a*l j)
    (n : ℕ) :
    d n ≤ count n*z + (n:ℝ)*((n:ℝ)-1)*a^2/2 := by
  induction n with
  | zero => simp [initial,empty]
  | succ n ih =>
    rw [Nat.cast_succ]
    linarith [next n,mul_le_mul_of_nonneg_left (limit n) a0]

end Circulation
#print axioms Circulation.arrivals
#print axioms Circulation.cauchy
#print axioms Circulation.incoming
#print axioms Circulation.interval
#print axioms Circulation.growth
#print axioms Circulation.accumulate

