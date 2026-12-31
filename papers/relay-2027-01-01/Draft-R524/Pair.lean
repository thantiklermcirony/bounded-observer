import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Inside524.Pair

open Real Finset

theorem split (p m q : ℝ) (hp : 0 ≤ p) (hq : 0 < q)
    (supported : 0 < p → 0 < m) :
    p * log (p/q) = p * log (p/m) + p * log (m/q) := by
  rcases eq_or_lt_of_le hp with h|h
  · simp [← h]
  have h1 : m ≠ 0 := ne_of_gt (supported h)
  rw [Real.log_div h.ne' hq.ne',Real.log_div h.ne' h1,Real.log_div h1 hq.ne']
  ring

variable {Ω : Type*} [Fintype Ω]

theorem projection (rev : Ω ≃ Ω) (P M Q : Ω → ℝ)
    (hp : ∀ i, 0 ≤ P i) (hq : ∀ i, 0 < Q i)
    (half : ∀ i, 2 * M i = P i + P (rev i))
    (sym : ∀ i, M (rev i) = M i) (eq : ∀ i, Q (rev i) = Q i) :
    ∑ i, P i * log (P i/Q i) =
      ∑ i, P i * log (P i/M i) + ∑ i, M i * log (M i/Q i) := by
  have replace (i : Ω) : P i * log (P i/Q i) =
      P i * log (P i/M i) + P i * log (M i/Q i) :=
    split _ _ _ (hp i) (hq i)
      (fun h => by linarith only [h,half i,hp (rev i)])
  simp only [replace,sum_add_distrib]
  congr 1
  have aux := Equiv.sum_comp rev (fun i => P i * log (M i/Q i))
  simp only [sym,eq] at aux
  have avg : (∑ i, P i * log (M i/Q i)) + (∑ i, P (rev i) * log (M i/Q i)) =
      2 * ∑ i, M i * log (M i/Q i) := by
    rw [← sum_add_distrib,mul_sum]
    apply sum_congr rfl
    intro i _
    rw [← add_mul, ← half, mul_assoc]
  linarith only [avg,aux]

end Inside524.Pair

#print axioms Inside524.Pair.split
#print axioms Inside524.Pair.projection
