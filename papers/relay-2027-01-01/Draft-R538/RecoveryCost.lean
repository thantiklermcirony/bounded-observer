import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Inside538.RecoveryCost

theorem reliability (C L δ : ℝ) (hL : 0 < L) (hδ : 0 < δ) (small : δ ≤ 1/4)
    (separation : 1 - 2*δ ≤ Real.sqrt (1 - Real.exp (-4*C/L^2))) :
    L^2/4 * Real.log (1/(4*δ*(1-δ))) ≤ C := by
  have h1 : 0 < 1-δ := by linarith
  have hs := (Real.le_sqrt' (show 0 < 1 - 2*δ by linarith)).mp separation
  have he : Real.exp (-4*C/L^2) ≤ 4*δ*(1-δ) := by linarith only [hs]
  have hl := Real.log_le_log (Real.exp_pos _) he
  rw [Real.log_exp, div_le_iff₀ (pow_pos hL 2)] at hl
  have hp : 0 < 4*δ*(1-δ) := by positivity
  rw [Real.log_div one_ne_zero hp.ne', Real.log_one]
  linarith only [hl]

theorem listCost (C D δ N I : ℝ) (hD : 0 < D)
    (fano : Real.log N - I ≤ Real.log 2 + δ * Real.log N)
    (accessible : I ≤ 4 * Real.pi^2 * C / (3 * Real.exp 1 * D^2)) :
    3 * Real.exp 1 * D^2 / (4 * Real.pi^2) * ((1-δ)*Real.log N - Real.log 2) ≤ C := by
  have h0 : 0 < 3 * Real.exp 1 * D^2 := by positivity
  have h1 : 0 < 4 * Real.pi^2 := by positivity
  have h2 : (1-δ)*Real.log N - Real.log 2 ≤ I := by linarith only [fano]
  have h3 := (le_div_iff₀ h0).mp (h2.trans accessible)
  rw [div_mul_eq_mul_div, div_le_iff₀ h1]
  linarith only [h3]

end Inside538.RecoveryCost

#print axioms Inside538.RecoveryCost.reliability
#print axioms Inside538.RecoveryCost.listCost
