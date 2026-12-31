import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.Ring.Equiv
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.FieldTheory.KummerExtension

namespace Inside523.Lines

open Finset

variable {H I L : Type*} [Group H] [Field L]

/-- A fixed effect on a conjugate family of dyads gives conjugate numbers. -/
theorem covariance [Fintype I] (σ : H → L ≃+* L) (E : I → I → L) (P : H → I → I → L)
    (calibrated : ∀ g i j, σ g (E i j) = E i j)
    (moves : ∀ g a i j, P (g*a) i j = σ g (P a i j)) (g a : H) :
    (∑ i, ∑ j, E i j * P (g*a) j i) = σ g (∑ i, ∑ j, E i j * P a j i) := by
  simp only [map_sum,map_mul,calibrated,moves]

/-- A sum over a full orbit is a fixed matrix entry. -/
theorem fixed [Fintype H] (σ : H → L ≃+* L) (P : H → I → I → L)
    (moves : ∀ g a i j, P (g*a) i j = σ g (P a i j)) (g : H) (i j : I) :
    σ g (∑ a, P a i j) = ∑ a, P a i j := by
  simp only [map_sum, ← moves]
  exact Equiv.sum_comp (Equiv.mulLeft g) (fun a => P a i j)

/-- Matrix entry of the change of coordinates from two physical labels
to the first physical label and one relative label. -/
theorem decode [Fintype I] [Fintype H] [DecidableEq H]
    (A B : H → I → L)
    (dual : ∀ a b, ∑ i, B a i * A b i = if a = b then 1 else 0)
    (x y r : H) (l : I) :
    (∑ i, ∑ j, (∑ a, A a l * B a i * B (a*r) j) * A x i * A y j)
    = if x⁻¹*y = r then A x l else 0 := by
  simp only [sum_mul]
  conv_lhs => arg 2; ext i; rw [sum_comm]
  rw [sum_comm]
  have regroup (a : H) (i j : I) :
      A a l * B a i * B (a*r) j * A x i * A y j =
      A a l * (B a i * A x i) * (B (a*r) j * A y j) := by ac_rfl
  simp only [regroup,← mul_sum,← sum_mul,dual]
  rw [sum_eq_single x]
  · simp only [ite_true,mul_one,inv_mul_eq_iff_eq_mul]
    by_cases h : x*r = y
    · simp [h]
    · simp [h,Ne.symm h]
  · intro a _ ne
    simp [ne]
  · simp

end Inside523.Lines

#print axioms Inside523.Lines.covariance
#print axioms Inside523.Lines.fixed
#print axioms Inside523.Lines.decode
