import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

open scoped RealInnerProductSpace
namespace Scatter

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- S, T, D are the constant, half-linear and quadratic terms in the centered square. -/
noncomputable def read (S T D : E) (r : ℝ) : ℝ :=
  ⟪S + (2*r) • T + (r^2) • D, T + r • D⟫

theorem odd (S T D : E) (r : ℝ) :
    read S T D r - read S T D (-r) =
      2*r*(2*‖T‖^2+⟪S,D⟫ + r^2*‖D‖^2) := by
  simp only [read, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_self_eq_norm_sq]
  ring

variable {ι : Type*} [Fintype ι]

noncomputable def signal (S : E) (T D : ι → E) (r : ℝ) : ℝ :=
  ∑ i, (read S (T i) (D i) r - read S (T i) (D i) (-r))

theorem split (S : E) (T D : ι → E) :
    signal S T D 2 - 2 * signal S T D 1 = 12 * ∑ i, ‖D i‖^2 := by
  unfold signal
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [odd,odd]
  ring

theorem zero_of_squares {F : Type*} [NormedAddCommGroup F] (f : ι → F) (h : ∑ i, ‖f i‖^2 = 0) : ∀ i, f i = 0 := by
  intro i
  have a : ‖f i‖^2 ≤ ∑ j, ‖f j‖^2 :=
    Finset.single_le_sum (f:=fun j => ‖f j‖^2) (fun j _ => sq_nonneg _) (Finset.mem_univ i)
  rw [h] at a
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm a (sq_nonneg _)))

theorem certify (S : E) (T D : ι → E) :
    signal S T D 1 = 0 ∧ signal S T D 2 = 0 ↔
      (∀ i, T i = 0) ∧ (∀ i, D i = 0) := by
  constructor
  · rintro ⟨h₁,h₂⟩
    have hd := zero_of_squares D (by linarith [split S T D])
    refine ⟨zero_of_squares T ?_, hd⟩
    have g : signal S T D 1 = 4 * ∑ i, ‖T i‖^2 := by
      unfold signal
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      rw [odd, hd i]
      simp
      ring
    linarith
  · rintro ⟨ht,hd⟩
    simp [signal,read,ht,hd]

theorem persistent (X Y : E) (U : E →ₗ[ℝ] E)
    (isom : ∀ a b, ⟪U a,U b⟫ = ⟪a,b⟫) (fixed : U X = X) :
    ⟪X,U Y⟫ = ⟪X,Y⟫ := by
  have h := isom X Y
  rwa [fixed] at h

theorem error (S : E) (T D : ι → E) (ε : ℝ)
    (h₁ : |signal S T D 1| ≤ ε) (h₂ : |signal S T D 2| ≤ ε) :
    ∑ i, ‖D i‖^2 ≤ ε/4 := by
  linarith [(abs_le.mp h₁).1, (abs_le.mp h₂).2, split S T D]

end Scatter
#print axioms Scatter.odd
#print axioms Scatter.split
#print axioms Scatter.zero_of_squares
#print axioms Scatter.certify
#print axioms Scatter.persistent
#print axioms Scatter.error
