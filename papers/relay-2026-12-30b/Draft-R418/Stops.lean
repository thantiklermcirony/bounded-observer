import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Stops418

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

theorem certificate (w : ι → ℝ) (R : κ → ι → ℝ) (a : κ → ℝ)
    (p : ι → ℝ) (h : ∀ i, ∑ j, a j * R j i = p i) :
    ∑ j, a j * (∑ i, w i * R j i) = ∑ i, w i * p i := by
  simp_rw [← h, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem zeroTest (w d q D : ι → ℝ) (hw : ∀ i, 0 < w i) (hd : ∀ i, 0 < d i)
    (hp : ∀ i, 0 < D i) (hz : ∑ i, w i * (d i * (q i)^2 / D i) = 0) :
    ∀ i, q i = 0 := by
  intro i
  by_contra h
  have ht : 0 < w i * (d i * (q i)^2 / D i) :=
    mul_pos (hw i) (div_pos (mul_pos (hd i) (sq_pos_of_ne_zero h)) (hp i))
  have hsum := Finset.single_le_sum
    (f := fun j => w j * (d j * (q j)^2 / D j))
    (fun j _ => mul_nonneg (hw j).le (div_nonneg
      (mul_nonneg (hd j).le (sq_nonneg _)) (hp j).le)) (Finset.mem_univ i)
  exact (not_lt.mpr (hz.le)) (ht.trans_le hsum)

theorem missedMass (w p : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hp : ∀ i, 0 ≤ p i)
    (B : Finset ι) (c : ℝ) (h : ∀ i ∈ B, c ≤ p i) :
    c * (∑ i ∈ B, w i) ≤ ∑ i, w i * p i := by
  rw [Finset.mul_sum]
  have h₁ : ∑ i ∈ B, c * w i ≤ ∑ i ∈ B, w i * p i := by
    apply Finset.sum_le_sum
    intro i hi
    rw [mul_comm c]
    exact mul_le_mul_of_nonneg_left (h i hi) (hw i)
  exact h₁.trans (Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ B)
    (fun i _ _ => mul_nonneg (hw i) (hp i)))

end Stops418

#print axioms Stops418.certificate
#print axioms Stops418.zeroTest
#print axioms Stops418.missedMass
