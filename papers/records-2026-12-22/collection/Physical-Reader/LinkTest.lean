import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring

namespace LinkTest

-- a,b are the probabilities of choosing a preparation protecting each sign.
-- No allowed preparation protects both, so a+b is at most one.
theorem best_sign (p a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a+b ≤ 1) :
    p*a + (1-p)*b ≤ max p (1-p) := by
  have l := mul_le_mul_of_nonneg_right (le_max_left p (1-p)) ha
  have r := mul_le_mul_of_nonneg_right (le_max_right p (1-p)) hb
  have hm : 0 ≤ max p (1-p) := by
    linarith [le_max_left p (1-p),le_max_right p (1-p)]
  nlinarith [mul_le_mul_of_nonneg_left h hm]

-- Finite binary decision tree. The value can include a terminal survival test.
def tree (k : List Bool → ℝ) (leaf : List Bool → ℝ) : ℕ → List Bool → ℝ
  | 0, h => leaf h
  | n+1, h => k h * tree k leaf n (true::h) + (1-k h)*tree k leaf n (false::h)

theorem common_history (k l : List Bool → ℝ) (leaf : List Bool → ℝ)
    (same : ∀ h, k h = l h) (n : ℕ) (h : List Bool) :
    tree k leaf n h = tree l leaf n h := by
  induction n generalizing h with
  | zero => rfl
  | succ n ih => simp only [tree, same h, ih]

theorem survive (p : ℝ) (n : ℕ) (s : ℕ → ℝ) (base : s 0 = 1)
    (step : ∀ k, s (k+1) = s k * (1-p)) : s n = (1-p)^n := by
  induction n with
  | zero => simpa using base
  | succ n ih => rw [step, ih, pow_succ]

theorem total_limit (n : ℕ) (cap : (n:ℝ)*122308 ≤ 417225) : n ≤ 3 := by
  by_contra! h
  have bound : (4:ℝ) ≤ (n:ℝ) := by
    have k : 4 ≤ n := by omega
    exact_mod_cast k
  linarith

#print axioms best_sign
#print axioms common_history
#print axioms survive
#print axioms total_limit

end LinkTest
