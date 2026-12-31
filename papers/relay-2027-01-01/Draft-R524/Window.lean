import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Inside524.Window

open Real Finset

/-- Every prefix step loses at least the mass of a full turn. The index k
corresponds to k+1 observed moves. -/
theorem scarcity (P : ℕ → ℝ) (s : ℕ) (g : ℝ) (first : 2 * P 0 ≤ 1)
    (step : ∀ k < s, P (k+1) + g ≤ P k) : 2 * P s + 2*s*g ≤ 1 := by
  induction s with
  | zero => simpa using first
  | succ k ih =>
    have old := ih (fun i h => step i (by omega))
    push_cast
    linarith only [old,step k (by omega)]

theorem turn (N q g : ℝ) (mass : 2*q + (N-2)*g ≤ 1) (same : g ≤ q) :
    N*g ≤ 1 := by
  linarith

/-- First of the two exposed faces of the optimal moment bound. -/
theorem linear (N q g y : ℝ) (mass : 2*q + (N-2)*g ≤ 1) (hg : 0 ≤ g)
    (lo : 1 ≤ y) (hi : y ≤ N-1) :
    1+2*q*(y-1)+g*(y-1)^2 ≤ y := by
  have a := mul_le_mul_of_nonneg_right mass (sub_nonneg.mpr lo)
  have b := mul_nonneg (mul_nonneg hg (sub_nonneg.mpr lo)) (sub_nonneg.mpr hi)
  linarith only [a,b]

theorem rare (N q g y : ℝ) (hn : 0 < N) (mass : 2*q + (N-2)*g ≤ 1)
    (same : g ≤ q) (lo : 1 ≤ y) (hi : N-1 ≤ y) :
    1+2*q*(y-1)+g*(y-1)^2 ≤ 1+(y^2-1)/N := by
  have a := mul_le_mul_of_nonneg_right mass (mul_nonneg hn.le (sub_nonneg.mpr lo))
  have b := mul_le_mul_of_nonneg_right (turn N q g mass same)
    (mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi))
  rw [← sub_le_iff_le_add',le_div_iff₀ hn]
  linarith only [a,b]

/-- From an upper bound on the moment to the straight part of
the information law, by choosing the joining point. -/
theorem middle (N p D : ℝ) (hn : 2 ≤ N)
    (dual : ∀ y : ℝ, 1 ≤ y → y ≤ N-1 → 2*p*log y - log y ≤ D) :
    (2*p-1)*log (N-1) ≤ D := by
  have h := dual (N-1) (by linarith) le_rfl
  linarith

end Inside524.Window

#print axioms Inside524.Window.scarcity
#print axioms Inside524.Window.turn
#print axioms Inside524.Window.linear
#print axioms Inside524.Window.rare
#print axioms Inside524.Window.middle
