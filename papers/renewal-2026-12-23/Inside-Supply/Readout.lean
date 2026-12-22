import Capacity
noncomputable section
open Finset Capacity
namespace Readout

variable {X Y : Type} [Fintype X] [Fintype Y]

/-- The answer event is a test on the source, after summing over the apparatus. -/
def test (a : Y → ℝ) (K : X × Y → X × Y → ℝ) (B : Finset (X × Y)) (x : X) : ℝ :=
  ∑ y, a y * ∑ z ∈ B, K (x,y) z

theorem bounded (a : Y → ℝ) (K : X × Y → X × Y → ℝ) (B : Finset (X × Y))
    (ha : ∀ y, 0 ≤ a y) (mass : ∑ y, a y = 1)
    (pos : ∀ w z, 0 ≤ K w z) (rows : ∀ w, ∑ z, K w z = 1)
    (x : X) : test a K B x ∈ Set.Icc (0:ℝ) 1 := by
  refine ⟨sum_nonneg (fun y _ => mul_nonneg (ha y) (sum_nonneg (fun z _ => pos _ _))),?_⟩
  unfold test
  rw [← mass]
  apply sum_le_sum
  intro i _
  refine mul_le_of_le_one_right (ha i) ?_
  rw [← rows (x,i)]
  exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun z _ _ => pos _ _)

/-- Equality of probabilities on each allowed transition implies stationarity. -/
theorem reference (g : X → ℝ) (a : Y → ℝ) (K : X × Y → X × Y → ℝ)
    (B : Finset (X × Y)) (cols : ∀ z, ∑ w, K w z = 1)
    (rule : ∀ w z, K w z ≠ 0 → g w.1 * a w.2 = g z.1 * a z.2) :
    power g (test a K B) = ∑ z ∈ B, g z.1 * a z.2 := by
  unfold power test
  simp only [Finset.mul_sum, ← mul_assoc]
  rw [← Fintype.sum_prod_type' (fun x y => ∑ z ∈ B, g x * a y * K (x,y) z)]
  rw [Finset.sum_comm]
  apply sum_congr rfl
  intro z _
  calc
    _ = ∑ w, (g z.1 * a z.2) * K w z := by
      apply sum_congr rfl
      intro w _
      by_cases h : K w z = 0
      · simp [h]
      · rw [rule w z h]
    _ = _ := by rw [← Finset.mul_sum,cols,mul_one]

/-- Upper bound for the full word, including an arbitrarily complicated apparatus. -/
theorem one (p g : X → ℝ) (a : Y → ℝ) (K : X × Y → X × Y → ℝ)
    (B : Finset (X × Y)) (m : ℕ) (A : Finset X) (t : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hg : ∀ x, 0 ≤ g x) (ht : 0 ≤ t)
    (ha : ∀ y, 0 ≤ a y) (mass : ∑ y, a y = 1)
    (pos : ∀ w z, 0 ≤ K w z) (rows : ∀ w, ∑ z, K w z = 1)
    (cols : ∀ z, ∑ w, K w z = 1)
    (rule : ∀ w z, K w z ≠ 0 → g w.1 * a w.2 = g z.1 * a z.2)
    (bits : ∑ z ∈ B, g z.1 * a z.2 = 1 / 2^m)
    (outside : ∀ x, x ∉ A → p x ≤ t * g x) :
    power p (test a K B) ≤ weight p A + t * (1 / 2^m) :=
  ceiling p g _ A t _ hp hg (bounded a K B ha mass pos rows) ht
    ((reference g a K B cols rule).trans bits).le outside

end Readout

#print axioms Readout.bounded
#print axioms Readout.reference
#print axioms Readout.one
