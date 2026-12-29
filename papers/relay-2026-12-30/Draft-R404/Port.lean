import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Scalar steps for the three-input test. One coordinate at a time
for the two identities, then induction for the fixed horizon. -/

namespace Port404

theorem three (f c d s : ℝ) (hs : s^2=3) :
    ((f+d)^2 + (f-d/2+s*c/2)^2 + (f-d/2-s*c/2)^2)/3 =
    f^2+(c^2+d^2)/2 := by
  have a := congrArg (fun z : ℝ => z*c^2) hs
  linarith

theorem circle (f c d x y : ℝ) (h : x^2+y^2=1) :
    (f+x*d-y*c)^2 ≤ 3*(f^2+(c^2+d^2)/2) := by
  have a := congrArg (fun z : ℝ => z*(c^2+d^2)) h
  linarith [sq_nonneg (2*f-(x*d-y*c)), sq_nonneg (y*d+x*c)]

theorem horizon (d b p : ℕ → ℝ) (h0 : d 0=0)
    (hd : ∀ t, 0 ≤ d t) (hb : ∀ t, b t ^ 2 ≤ 3*p t)
    (step : ∀ t, d (t+1) ≤ d t + b t) (n : ℕ) :
    d n ^ 2 ≤ 3*(n:ℝ)*(∑ t ∈ Finset.range n, p t) := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    have a := step n
    have m : d (n+1)^2 ≤ (d n + b n)^2 := by
      nlinarith [hd (n+1)]
    rw [Finset.sum_range_succ, Nat.cast_succ]
    by_cases hn : n=0
    · subst n
      rw [h0] at m
      simpa using (show d 1 ^ 2 ≤ 3*p 0 by linarith [hb 0])
    have hnp : 0 < (n:ℝ) := by positivity
    have hcross : 2*d n*b n ≤ 3*(∑ t ∈ Finset.range n, p t)+3*(n:ℝ)*p n := by
      apply le_of_mul_le_mul_left _ hnp
      linarith [sq_nonneg (d n-(n:ℝ)*b n),
        mul_le_mul_of_nonneg_left (hb n) (sq_nonneg (n:ℝ))]
    linarith [hb n]

theorem geometric (d b s : ℝ) (hd : 0 ≤ d)
    (lt : s<1) (step : d ≤ s*(d+b)) :
    d^2*(1-s)^2 ≤ s^2*b^2 := by
  have h : d*(1-s) ≤ s*b := by linarith
  have q : 0 ≤ d*(1-s) := mul_nonneg hd (by linarith)
  rw [← mul_pow, ← mul_pow]
  nlinarith

end Port404

#print axioms Port404.three
#print axioms Port404.circle
#print axioms Port404.horizon
#print axioms Port404.geometric
