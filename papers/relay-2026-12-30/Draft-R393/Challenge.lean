import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Finite exponential weight bound behind Challenge (1).
Each ha/hb is a normalized Boltzmann weight on the source.
Columns contain conditional probabilities for output labels. -/
namespace Challenge393

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

theorem thermal (a : ι → ℝ) (b : κ → ℝ) (V X : ι → κ → ℝ) (D : ℝ)
    (hb : ∀ j, 0 ≤ b j)
    (row : ∀ j, ∑ i, V i j ≤ 1)
    (balance : ∀ i j, a i * X i j = b j)
    (total : ∑ j, b j = D) :
    (∑ i, ∑ j, a i * V i j * X i j) ≤ D := by
  rw [Finset.sum_comm, ← total]
  apply Finset.sum_le_sum
  intro j _
  calc
    _ = ∑ i, b j * V i j := by
      apply Finset.sum_congr rfl
      intro i _
      rw [mul_right_comm, balance]
    _ ≤ b j := by
      rw [← Finset.mul_sum]
      simpa using mul_le_mul_of_nonneg_left (row j) (hb j)

theorem accept (p score X : ι → ℝ) (threshold leak D : ℝ)
    (pos : 0 < threshold) (low : 0 ≤ leak)
    (px : ∀ i, 0 ≤ X i) (pp : ∀ i, 0 ≤ p i)
    (one : ∀ i, score i ≤ 1)
    (outside : ∀ i, X i < threshold → score i ≤ leak)
    (mass : ∑ i, p i = 1) (bound : (∑ i, p i * X i) ≤ D) :
    (∑ i, p i * score i) ≤ D / threshold + leak := by
  have h : ∀ i, score i ≤ X i / threshold + leak := by
    intro i
    by_cases e : X i < threshold
    · exact (outside i e).trans (le_add_of_nonneg_left (div_nonneg (px i) pos.le))
    · exact (one i).trans (le_add_of_le_of_nonneg ((one_le_div pos).mpr (le_of_not_gt e)) low)
  calc
    _ ≤ ∑ i, (p i * X i / threshold + p i * leak) := by
      apply Finset.sum_le_sum
      intro i _
      rw [mul_div_assoc, ← mul_add]
      exact mul_le_mul_of_nonneg_left (h i) (pp i)
    _ ≤ _ := by
      simp only [div_eq_mul_inv, Finset.sum_add_distrib, ← Finset.sum_mul, mass, one_mul]
      exact add_le_add (mul_le_mul_of_nonneg_right bound (inv_nonneg.mpr pos.le)) (le_refl _)

theorem visibleLoss : (18:ℚ) * (6*(5/8192))^2 < 242/1000000 := by norm_num

theorem leak : ((3:ℚ)/5 + 2/100 + 6*(5/8192))^18 < 1/4096 := by norm_num

theorem calls64 : 10260 * 4 * 449447027155058 < (2:ℕ)^64 ∧
    (2:ℕ)^64 ≤ 10261 * 4 * 449447027155058 ∧
    2^15 * 449447027155058 < (2:ℕ)^64 ∧
    (2:ℕ)^64 ≤ 2^16 * 449447027155058 := by norm_num

end Challenge393
#print axioms Challenge393.thermal
#print axioms Challenge393.accept
#print axioms Challenge393.visibleLoss
#print axioms Challenge393.leak
#print axioms Challenge393.calls64
