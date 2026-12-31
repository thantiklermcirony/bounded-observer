import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside521.Brier

variable {Ω H A : Type*} [Fintype A]

/-- Conditional mean residuals are orthogonal to every fixed direction
within the conditioning cell. The cell can have zero mass. -/
theorem orthogonal (C : Finset Ω) (w : Ω → ℝ) (Y : Ω → A → ℝ) (p d : A → ℝ)
    (mean : ∀ a, ∑ i ∈ C, w i * Y i a = (∑ i ∈ C, w i) * p a) :
    ∑ i ∈ C, w i * ∑ a, (Y i a - p a) * d a = 0 := by
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro a _
  simp only [← mul_assoc, ← Finset.sum_mul, mul_sub, Finset.sum_sub_distrib]
  rw [mean, sub_self, zero_mul]

/-- Conditional Pythagorean identity for a finite vector-valued observation. -/
theorem conditional (C : Finset Ω) (w : Ω → ℝ) (Y : Ω → A → ℝ) (p q : A → ℝ)
    (mean : ∀ a, ∑ i ∈ C, w i * Y i a = (∑ i ∈ C, w i) * p a) :
    (∑ i ∈ C, w i * ∑ a, (Y i a - q a)^2) -
    (∑ i ∈ C, w i * ∑ a, (Y i a - p a)^2) =
    (∑ i ∈ C, w i) * ∑ a, (p a - q a)^2 := by
  have cross := orthogonal C w Y p (fun a => 2 * (p a - q a)) mean
  rw [← add_zero ((∑ i ∈ C, w i) * ∑ a, (p a - q a)^2), ← cross,
    Finset.sum_mul, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← mul_sub, ← mul_add, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  congr 1
  apply Finset.sum_congr rfl
  intro a _
  ring

section Cells

variable [Fintype Ω] [Fintype H] [DecidableEq H]

/-- Grouping fine forecasts by the observer's retained record h.
Each coarse forecast p is determined by its weighted cell sums. -/
theorem coarsening (h : Ω → H) (w : Ω → ℝ) (Y : Ω → A → ℝ) (p q : H → A → ℝ)
    (mean : ∀ j a, (∑ i with h i = j, w i * Y i a) =
      (∑ i with h i = j, w i) * p j a) :
    (∑ i, w i * ∑ a, (Y i a - q (h i) a)^2) -
    (∑ i, w i * ∑ a, (Y i a - p (h i) a)^2) =
    ∑ j, (∑ i with h i = j, w i) * ∑ a, (p j a - q j a)^2 := by
  rw [← Finset.sum_sub_distrib, ← Finset.sum_fiberwise Finset.univ h]
  apply Finset.sum_congr rfl
  intro j _
  rw [← conditional _ w Y (p j) (q j) (mean j), ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  rw [(Finset.mem_filter.mp hi).2]

end Cells

section Categorical

variable [DecidableEq A]

/-- A categorical outcome is encoded by its indicator vector. Only the
normalization of the true distribution is used for this identity. -/
theorem oneStep (p q : A → ℝ) (total : ∑ a, p a = 1) :
    (∑ i, p i * ∑ a, ((if i = a then 1 else 0) - q a)^2) -
    (∑ i, p i * ∑ a, ((if i = a then 1 else 0) - p a)^2) =
    ∑ a, (p a - q a)^2 := by
  have mean (a : A) : (∑ i, p i * (if i = a then 1 else 0)) = (∑ i, p i) * p a := by
    simp [mul_ite, total]
  have h := conditional Finset.univ p (fun i a => if i = a then 1 else 0) p q mean
  rwa [total, one_mul] at h

variable [Fintype H]

/-- One-step excess Brier loss averaged over finite histories. Nonnegative
weights need not be normalized for the decomposition to hold. -/
theorem excess (w : H → ℝ) (p q : H → A → ℝ) (total : ∀ j, ∑ a, p j a = 1) :
    (∑ j, w j * ∑ i, p j i * ∑ a, ((if i = a then 1 else 0) - q j a)^2) -
    (∑ j, w j * ∑ i, p j i * ∑ a, ((if i = a then 1 else 0) - p j a)^2) =
    ∑ j, w j * ∑ a, (p j a - q j a)^2 := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [← mul_sub, oneStep _ _ (total j)]

end Categorical

variable [Fintype H] (w : H → ℝ) (p q : H → A → ℝ)
    (nonneg : ∀ j, 0 ≤ w j)

include nonneg

/-- A single history and outcome contribute at most the full excess. -/
theorem coordinate (j : H) (a : A) :
    w j * (p j a - q j a)^2 ≤ ∑ i, w i * ∑ b, (p i b - q i b)^2 := by
  have localBound : (p j a - q j a)^2 ≤ ∑ b, (p j b - q j b)^2 :=
    Finset.single_le_sum (f := fun b => (p j b - q j b)^2)
      (fun _ _ => sq_nonneg _) (Finset.mem_univ a)
  apply (mul_le_mul_of_nonneg_left localBound (nonneg j)).trans
  exact Finset.single_le_sum (f := fun i => w i * ∑ b, (p i b - q i b)^2)
    (fun i _ => mul_nonneg (nonneg i) (Finset.sum_nonneg (fun _ _ => sq_nonneg _)))
    (Finset.mem_univ j)

/-- Rare histories have weaker pointwise control than common ones. -/
theorem close (ε : ℝ) (budget : (∑ i, w i * ∑ b, (p i b - q i b)^2) ≤ ε)
    (j : H) (positive : 0 < w j) (a : A) :
    |p j a - q j a| ≤ Real.sqrt (ε / w j) := by
  have h := (coordinate w p q nonneg j a).trans budget
  rw [mul_comm] at h
  simpa only [Real.sqrt_sq_eq_abs] using Real.sqrt_le_sqrt ((le_div_iff₀ positive).mpr h)

/-- Equality is required exactly on the histories with positive mass. -/
theorem zeroIff :
    (∑ i, w i * ∑ b, (p i b - q i b)^2) = 0 ↔
      ∀ j, 0 < w j → p j = q j := by
  constructor
  · intro hz j positive
    funext a
    have h := close w p q nonneg 0 hz.le j positive a
    rw [zero_div, Real.sqrt_zero] at h
    exact sub_eq_zero.mp (abs_nonpos_iff.mp h)
  · intro same
    apply Finset.sum_eq_zero
    intro j _
    rcases (nonneg j).eq_or_lt with z | pos
    · simp [← z]
    · simp [same j pos]

theorem equalLoss [DecidableEq A] (total : ∀ j, ∑ a, p j a = 1) :
    (∑ j, w j * ∑ i, p j i * ∑ a, ((if i = a then 1 else 0) - q j a)^2) =
    (∑ j, w j * ∑ i, p j i * ∑ a, ((if i = a then 1 else 0) - p j a)^2) ↔
      ∀ j, 0 < w j → p j = q j := by
  rw [← sub_eq_zero, excess w p q total, zeroIff w p q nonneg]

end Inside521.Brier

#print axioms Inside521.Brier.orthogonal
#print axioms Inside521.Brier.conditional
#print axioms Inside521.Brier.coarsening
#print axioms Inside521.Brier.oneStep
#print axioms Inside521.Brier.excess
#print axioms Inside521.Brier.coordinate
#print axioms Inside521.Brier.close
#print axioms Inside521.Brier.zeroIff
#print axioms Inside521.Brier.equalLoss
