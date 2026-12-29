import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! R399. From a single row of normalized midpoint intensities to the
    exact label count. The overlap bound is an input here. Its operator
    proof and the connection with the Hamiltonian are in Readings.md. -/

namespace Gap399

variable {ι : Type*} [Fintype ι]

def defect (w : ι → ℝ) := ∑ y, w y * (1 - w y)

theorem matchDefect (p : ι → ℝ) (M : ℝ) (h : ∑ i, p i = 1) :
    defect (fun i => M * p i) = M - M^2 * (∑ i, p i ^ 2) := by
  unfold defect
  have e : ∀ i, M * p i * (1 - M * p i) = M * p i - M^2 * p i ^ 2 := by
    intro i
    ring
  simp_rw [e]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, h, mul_one]

theorem cutCost (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    {y z : ι} (hy : 1 ≤ 2 * w y) (hz : 2 * w z < 1) :
    1 - w y + w z ≤ 2 * defect w := by
  classical
  have ne : y ≠ z := by intro h; subst z; linarith
  have hs : ∑ i ∈ ({y, z} : Finset ι), w i * (1 - w i) ≤ defect w := by
    apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
    intro i _ _
    exact mul_nonneg (hw i).1 (sub_nonneg.mpr (hw i).2)
  rw [Finset.sum_pair ne] at hs
  nlinarith [mul_nonneg (sub_nonneg.mpr hy) (sub_nonneg.mpr (hw y).2),
    mul_nonneg (sub_nonneg.mpr hz.le) (hw z).1]

theorem preserve (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    {η ρ : ℝ} (hη : 0 ≤ η)
    (hgap : 2 * (ρ - 1) + (4 + 2 * η) * defect w < η)
    {y z : ι} (hy : 1 ≤ 2 * w y)
    (hstep : η * w y ≤ 2 * (ρ - w y + w z)) :
    1 ≤ 2 * w z := by
  by_contra! hz
  have h := cutCost w hw hy hz
  have low : 1 - 2 * defect w ≤ w y := by linarith [(hw z).1]
  linarith [mul_le_mul_of_nonneg_left low hη]

theorem rounded (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    (hi : ∀ i, 1 ≤ 2 * w i) {M : ℕ} (hs : ∑ i, w i = (M : ℝ))
    (hgap : 2 * defect w < 1) :
    Fintype.card ι = M := by
  have a : (M : ℝ) ≤ (Fintype.card ι : ℝ) := by
    have h : ∑ i, w i ≤ ∑ _i : ι, (1 : ℝ) := Finset.sum_le_sum fun i _ => (hw i).2
    simpa [hs] using h
  have b : (Fintype.card ι : ℝ) < (M : ℝ) + 1 := by
    have h : ∑ i, (1 - w i) ≤ 2 * defect w := by
      unfold defect
      rw [Finset.mul_sum]
      apply Finset.sum_le_sum
      intro i _
      nlinarith [mul_nonneg (sub_nonneg.mpr (hi i)) (sub_nonneg.mpr (hw i).2)]
    rw [Finset.sum_sub_distrib, hs] at h
    simp at h
    linarith
  have a' : M ≤ Fintype.card ι := by exact_mod_cast a
  have b' : Fintype.card ι < M + 1 := by exact_mod_cast b
  omega

theorem rigidity (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    {M : ℕ} (hs : ∑ i, w i = (M : ℝ)) {η ρ : ℝ} (hη : 0 ≤ η) (hρ : 1 ≤ ρ)
    (hgap : 2 * (ρ - 1) + (4 + 2 * η) * defect w < η)
    (R : ι → ι → Prop) (hlink : ∀ y z, R y z → η * w y ≤ 2 * (ρ - w y + w z))
    (x : ι) (hx : w x = 1) (reach : ∀ z, Relation.ReflTransGen R x z) :
    Fintype.card ι = M := by
  have hi : ∀ i, 1 ≤ 2 * w i := by
    intro i
    have h := reach i
    clear reach
    induction h with
    | refl => linarith
    | tail _ h ih => exact preserve w hw hη hgap ih (hlink _ _ h)
  apply rounded w hw hi hs
  by_contra! h
  nlinarith [mul_nonneg hη (sub_nonneg.mpr h)]

end Gap399

#print axioms Gap399.matchDefect
#print axioms Gap399.cutCost
#print axioms Gap399.preserve
#print axioms Gap399.rounded
#print axioms Gap399.rigidity
