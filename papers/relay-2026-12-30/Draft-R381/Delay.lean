import Mathlib

/-! Exact scalar algebra for the slow and fast response models. -/
namespace Delay381
open Filter Topology

theorem pole_rate (p h s q m c : ℝ) (hp : 0 < p) (hm : 0 < m)
    (hh : m ≤ p * h) (hq : 0 ≤ q) (hr : q*h = s) (hs : s ≤ c*p) :
    q ≤ (c/m)*p^2 := by
  rw [div_mul_eq_mul_div, le_div_iff₀ hm]
  calc
    q*m ≤ q*(p*h) := mul_le_mul_of_nonneg_left hh hq
    _ = p*s := by rw [← hr]; ring
    _ ≤ p*(c*p) := mul_le_mul_of_nonneg_left hs hp.le
    _ = c*p^2 := by ring

theorem delayed (p C q : ℝ) (n : ℕ) (hq : 0 ≤ q) (hQ : q ≤ 1)
    (h : q ≤ C*p^2) : 1 - (1-q)^n ≤ (n:ℝ)*C*p^2 := by
  have hn : 1 - (1-q)^n ≤ (n:ℝ)*q := by
    induction n with
    | zero => simp
    | succ n ih =>
      have ht : (1-q)^n ≤ 1 := pow_le_one₀ (by linarith) (by linarith)
      rw [pow_succ, Nat.cast_succ]
      nlinarith [mul_le_mul_of_nonneg_left ht hq]
  exact le_trans hn (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left h (Nat.cast_nonneg n))

theorem half_time (p C q : ℝ) (n : ℕ) (hq : 0 ≤ q) (hQ : q ≤ 1)
    (h : q ≤ C*p^2) (reached : (1:ℝ)/2 ≤ 1 - (1-q)^n) :
    (1:ℝ)/2 ≤ (n:ℝ)*C*p^2 := le_trans reached (delayed p C q n hq hQ h)

theorem slow (p t f : ℝ) (n : ℕ) (x : ℕ → ℝ) (z : x 0 = 0)
    (step : ∀ i, x (i+1) = x i - t*p*(p*x i-f)) :
    f - p*x n = (1-t*p^2)^n*f := by
  induction n with
  | zero => simp [z]
  | succ n ih =>
    rw [step, pow_succ]
    linear_combination (1-t*p^2) * ih

theorem fast (p t f : ℝ) (n : ℕ) (x v : ℕ → ℝ) (z : x 0 = 0) (w : v 0 = 0)
    (sx : ∀ i, x (i+1) = x i + t*v i)
    (sv : ∀ i, v (i+1) = v i + t*p*(f-p*x i-2*v i)) :
    (f-p*x n-v n = (1-t*p)^n*f) ∧
    ((1-t*p)*(f-p*x n) = (1-t*p+(n:ℝ)*t*p)*(1-t*p)^n*f) := by
  induction n with
  | zero => simp [z,w]
  | succ n ih =>
    rw [sx,sv,Nat.cast_succ,pow_succ]
    constructor
    · linear_combination (1-t*p) * ih.1
    · linear_combination (1-t*p) * ih.2 + t*p*(1-t*p) * ih.1

end Delay381

#print axioms Delay381.pole_rate
#print axioms Delay381.delayed
#print axioms Delay381.half_time
#print axioms Delay381.slow
#print axioms Delay381.fast
