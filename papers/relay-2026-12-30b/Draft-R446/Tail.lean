import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace Tail446

-- Probability of reaching the (k+1)st event before the horizon.
-- A warning counts as an event and prevents any subsequent events.
def stopped (r p q : ℝ) : ℕ → ℕ → ℝ
  | 0, _ => 0
  | n+1, 0 => p+q + r * stopped r p q n 0
  | n+1, k+1 => p * stopped r p q n k + r * stopped r p q n (k+1)

-- Ordinary Bernoulli tail with event weight h and stay weight r.
def attempts (r h : ℝ) : ℕ → ℕ → ℝ
  | 0, _ => 0
  | n+1, 0 => h + r * attempts r h n 0
  | n+1, k+1 => h * attempts r h n k + r * attempts r h n (k+1)

theorem factor (r p q z : ℝ) (hs : p = z*(p+q)) (n k : ℕ) :
    stopped r p q n k = z^k * attempts r (p+q) n k := by
  induction n generalizing k with
  | zero => simp [stopped, attempts]
  | succ n ih =>
    cases k with
    | zero => simp only [stopped,attempts,ih,pow_zero,one_mul]
    | succ j =>
      rw [stopped,attempts,ih,ih,pow_succ]
      have hx := congrArg (fun a : ℝ => a * z^j * attempts r (p+q) n j) hs
      linear_combination hx

theorem first (r p q : ℝ) (hs : r+p+q = 1) (n : ℕ) :
    stopped r p q n 0 = 1-r^n := by
  induction n with
  | zero => simp [stopped]
  | succ n ih =>
    rw [stopped,ih,pow_succ]
    linarith

theorem noTime (r p q : ℝ) (n k : ℕ) (h : n ≤ k) :
    stopped r p q n k = 0 := by
  induction n generalizing k with
  | zero => simp [stopped]
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k =>
      rw [stopped,ih k (by omega),ih (k+1) (by omega)]
      ring

theorem nonneg (r p q : ℝ) (hr : 0 ≤ r) (hp : 0 ≤ p) (hq : 0 ≤ q) (n k : ℕ) :
    0 ≤ stopped r p q n k := by
  induction n generalizing k with
  | zero => simp [stopped]
  | succ n ih =>
    cases k with
    | zero =>
      rw [stopped]
      exact add_nonneg (add_nonneg hp hq) (mul_nonneg hr (ih 0))
    | succ j =>
      rw [stopped]
      exact add_nonneg (mul_nonneg hp (ih j)) (mul_nonneg hr (ih (j+1)))

theorem bounded (r p q : ℝ) (hr : 0 ≤ r) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hs : r+p+q = 1) (n k : ℕ) : stopped r p q n k ≤ 1 := by
  induction n generalizing k with
  | zero => simp [stopped]
  | succ n ih =>
    cases k with
    | zero =>
      rw [stopped]
      linarith [mul_le_mul_of_nonneg_left (ih 0) hr]
    | succ j =>
      rw [stopped]
      linarith [mul_le_mul_of_nonneg_left (ih j) hp,
        mul_le_mul_of_nonneg_left (ih (j+1)) hr]

theorem decreasing (r p q : ℝ) (hr : 0 ≤ r) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hs : r+p+q = 1) (n k : ℕ) :
    stopped r p q n (k+1) ≤ stopped r p q n k := by
  induction n generalizing k with
  | zero => simp [stopped]
  | succ n ih =>
    cases k with
    | zero =>
      simp only [stopped]
      have a := mul_le_mul_of_nonneg_left (bounded r p q hr hp hq hs n 0) hp
      have b := mul_le_mul_of_nonneg_left (ih 0) hr
      linarith
    | succ j =>
      simp only [stopped]
      exact add_le_add (mul_le_mul_of_nonneg_left (ih j) hp)
        (mul_le_mul_of_nonneg_left (ih (j+1)) hr)

end Tail446

#print axioms Tail446.factor
#print axioms Tail446.first
#print axioms Tail446.noTime
#print axioms Tail446.nonneg
#print axioms Tail446.bounded
#print axioms Tail446.decreasing
