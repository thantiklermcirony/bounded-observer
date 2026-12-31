import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside524.Motion

open Finset

variable {I : Type*} [Fintype I]

theorem previous (π : I → ℝ) (P g : I → I → ℝ) (rev : I ≃ I)
    (balance : ∀ i j, π i * P i j = π j * P (rev j) (rev i))
    (sign : ∀ i j, g i j = -g (rev j) (rev i)) (j : I) :
    (∑ i, π i * P i j * g i j) = -π j * (∑ k, P (rev j) k * g (rev j) k) := by
  rw [← Equiv.sum_comp rev (fun k => P (rev j) k * g (rev j) k),mul_sum]
  apply sum_congr rfl
  intro i _
  rw [balance i j,sign i j]
  ring

/-- The observed three-reading score is an odd-minus-even squared norm. -/
theorem persistence (π : I → ℝ) (P g : I → I → ℝ) (rev : I ≃ I)
    (balance : ∀ i j, π i * P i j = π j * P (rev j) (rev i))
    (sign : ∀ i j, g i j = -g (rev j) (rev i))
    (m : I → ℝ) (score : ∀ j, m j = ∑ k, P j k * g j k) :
    (∑ j, ∑ i, ∑ k, π i * P i j * P j k * g i j * g j k) =
    ∑ j, π j * (((m j - m (rev j))/2)^2 - ((m j + m (rev j))/2)^2) := by
  apply sum_congr rfl
  intro j _
  have e (i k : I) : π i * P i j * P j k * g i j * g j k =
      (π i * P i j * g i j) * (P j k * g j k) := by ring
  simp only [e,← mul_sum,← sum_mul]
  rw [previous π P g rev balance sign j,score,score]
  ring

theorem ordinary (π : I → ℝ) (P g : I → I → ℝ)
    (positive : ∀ i, 0 ≤ π i)
    (balance : ∀ i j, π i * P i j = π j * P j i)
    (sign : ∀ i j, g i j = -g j i) :
    (∑ j, ∑ i, ∑ k, π i * P i j * P j k * g i j * g j k) ≤ 0 := by
  let m := fun j => ∑ k, P j k * g j k
  rw [persistence π P g (Equiv.refl I) balance sign m (fun _ => rfl)]
  apply sum_nonpos
  intro j _
  simp only [Equiv.refl_apply,sub_self,zero_div,ne_eq,OfNat.ofNat_ne_zero,
    not_false_eq_true,zero_pow,zero_sub,mul_neg,neg_nonpos]
  exact mul_nonneg (positive j) (sq_nonneg _)

end Inside524.Motion

#print axioms Inside524.Motion.previous
#print axioms Inside524.Motion.persistence
#print axioms Inside524.Motion.ordinary
