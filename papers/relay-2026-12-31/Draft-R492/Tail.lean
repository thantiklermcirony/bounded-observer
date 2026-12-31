import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Tail492

theorem tail (T p b d z : ℝ) (hT : T ≤ 1) (hd : 0 ≤ d)
    (lower : (1-d-b)*T+b*p ≤ T+d+2*z) :
    b*(T+p) ≤ 2*b*T+2*(d+z) := by
  nlinarith [mul_nonneg hd (sub_nonneg.mpr hT)]

theorem advance (b d T R u v z C : ℝ)
    (hb : 0 < b) (hd : 0 ≤ d) (hv : 0 ≤ v) (large : 1 ≤ C)
    (grow : u ≤ v) (base : d ≤ b*v) (step : (b*v)^2 = d*u)
    (root : z^2 = d*T) (old : T ≤ C*u)
    (h : b*R ≤ 2*b*T + 2*(d+z)) : R ≤ 6*C*v := by
  have hc : 0 ≤ C := by linarith
  have h0 : 0 ≤ b*v := mul_nonneg hb.le hv
  have h1 : z^2 ≤ C*(b*v)^2 := by
    rw [step]
    nlinarith [mul_le_mul_of_nonneg_left old hd]
  have h2 : z^2 ≤ (C*(b*v))^2 := by
    nlinarith [mul_le_mul_of_nonneg_right (show C ≤ C^2 by nlinarith) (sq_nonneg (b*v))]
  have h3 : z ≤ C*(b*v) := by
    by_contra! hz
    nlinarith [mul_nonneg hc h0]
  have h4 : T ≤ C*v := old.trans (mul_le_mul_of_nonneg_left grow hc)
  have h5 : d ≤ C*(b*v) := base.trans (by nlinarith)
  apply le_of_mul_le_mul_left _ hb
  nlinarith [mul_le_mul_of_nonneg_left h4 hb.le]

theorem cumulative (b d : ℝ) (t s z : ℕ → ℝ)
    (hb : 0 < b) (hd : 0 ≤ d) (hs : ∀ k, 0 ≤ s k)
    (first : t 0 ≤ s 0)
    (grow : ∀ k, s k ≤ s (k+1)) (base : ∀ k, d ≤ b*s (k+1))
    (step : ∀ k, (b*s (k+1))^2 = d*s k)
    (root : ∀ k, (z k)^2 = d*t k)
    (law : ∀ k, b*t (k+1) ≤ 2*b*t k + 2*(d+z k)) (k : ℕ) :
    t k ≤ 6^k*s k := by
  induction k with
  | zero => simpa using first
  | succ k ih =>
    rw [pow_succ, mul_comm ((6 : ℝ)^k) 6]
    exact advance b d (t k) _ _ _ (z k) _ hb hd (hs _) (one_le_pow₀ (by norm_num))
      (grow k) (base k) (step k) (root k) ih (law k)

theorem rate (h a r : ℝ) (recurrence : r = 1+h/2)
    (shape : h = 2-a) : r = 2-a/2 := by
  linarith

end Tail492

#print axioms Tail492.tail
#print axioms Tail492.advance
#print axioms Tail492.cumulative
#print axioms Tail492.rate
