import Mathlib.Analysis.Matrix.Order
import Mathlib.Tactic.Linarith

/-!
R343. A finite coherence bound for a product of disjoint spin blocks.
The identification of the highest Fourier coefficient with an effect
entry times a product of opposite-string entries is a separate input.
-/

namespace Depth343

open Matrix
open scoped MatrixOrder ComplexOrder ComplexConjugate

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {A : Matrix ι ι ℂ}
variable {x y : ι}

/-- Pair inequality for any complex positive semidefinite matrix. -/
theorem pair (h : A.PosSemidef) (i j : ι) :
    2 * ‖A i j‖ ≤ (A i i).re + (A j j).re := by
  obtain ⟨B,rfl⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp h.nonneg
  simp only [star_eq_conjTranspose, Matrix.mul_apply, conjTranspose_apply, Complex.star_def,
    Complex.re_sum]
  apply le_trans (mul_le_mul_of_nonneg_left (norm_sum_le _ _) (by norm_num : (0:ℝ) ≤ 2))
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro k _
  rw [norm_mul, Complex.norm_conj, Complex.conj_mul', Complex.conj_mul']
  simp only [← Complex.ofReal_pow, Complex.ofReal_re]
  nlinarith [sq_nonneg (‖B k i‖ - ‖B k j‖)]

/-- A density matrix has at most one half of coherence between distinct strings. -/
theorem density (h : A.PosSemidef) (unit : trace A = 1) (hne : x ≠ y) :
    ‖A x y‖ ≤ 1 / 2 := by
  have pos (i : ι) : 0 ≤ (A i i).re := by
    linarith only [pair h i i, norm_nonneg (A i i)]
  have mass : ∑ i, (A i i).re = 1 := by
    rw [← Complex.re_sum]
    change (trace A).re = 1
    rw [unit, Complex.one_re]
  have sub : ∑ i ∈ ({x,y} : Finset ι), (A i i).re ≤ ∑ i, (A i i).re :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _ => pos i)
  rw [mass, Finset.sum_pair hne] at sub
  linarith only [pair h x y, sub]

/-- Two positive outcomes summing to identity give the same bound. -/
theorem effect (yes : A.PosSemidef) (no : (1-A).PosSemidef) (hne : x ≠ y) :
    ‖A x y‖ ≤ 1 / 2 := by
  have h := pair no x y
  simp [hne] at h
  linarith only [pair yes x y, h]

variable {J : Type*} [Fintype J]

/-- At most 59 spins per block, with 120 spins in total. -/
theorem at_least_three (size : J → ℕ) (each : ∀ j, size j ≤ 59)
    (total : ∑ j, size j = 120) : 3 ≤ Fintype.card J := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => each j)
  simp [total] at h
  omega

/-- Every extra block costs a factor of two, as does the binary effect. -/
theorem product (a : ℂ) (z : J → ℂ) (ha : ‖a‖ ≤ 1 / 2)
    (hz : ∀ j, ‖z j‖ ≤ 1 / 2) (many : 3 ≤ Fintype.card J) :
    ‖a * ∏ j, z j‖ ≤ 1 / 16 := by
  have p : ∏ j, ‖z j‖ ≤ ∏ _j : J, (1 / 2 : ℝ) :=
    Finset.prod_le_prod₀ (fun j _ => norm_nonneg (z j)) (fun j _ => hz j)
  rw [Finset.prod_const, Finset.card_univ] at p
  have q := pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num) many
  rw [norm_mul, norm_prod]
  exact (mul_le_mul ha (p.trans q) (Finset.prod_nonneg (fun _ _ => norm_nonneg _))
    (by norm_num)).trans (by norm_num)

/-- Combine the effect and the block bounds for a single product component.
The two basis labels must differ in each block. -/
theorem extreme (size : J → ℕ) (each : ∀ j, size j ≤ 59)
    (total : ∑ j, size j = 120)
    (yes : A.PosSemidef) (no : (1-A).PosSemidef) (hne : x ≠ y)
    {K : J → Type*} [∀ j, Fintype (K j)] [∀ j, DecidableEq (K j)]
    (rho : ∀ j, Matrix (K j) (K j) ℂ)
    (pos : ∀ j, (rho j).PosSemidef) (unit : ∀ j, trace (rho j) = 1)
    (u v : ∀ j, K j) (diff : ∀ j, u j ≠ v j) :
    ‖A x y * ∏ j, rho j (u j) (v j)‖ ≤ 1 / 16 := by
  exact product _ _ (effect yes no hne)
    (fun j => density (pos j) (unit j) (diff j)) (at_least_three size each total)

/-- Different members of the mixture may use different partitions. -/
theorem mixture (p : J → ℝ) (z : J → ℂ) (pos : ∀ j, 0 ≤ p j)
    (total : ∑ j, p j = 1) (small : ∀ j, ‖z j‖ ≤ 1 / 16) :
    ‖∑ j, p j • z j‖ ≤ 1 / 16 := by
  apply le_trans (norm_sum_le _ _)
  calc
    _ ≤ ∑ j, p j * (1/16 : ℝ) := by
      refine Finset.sum_le_sum ?_
      intro j _
      rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (pos j)]
      exact mul_le_mul_of_nonneg_left (small j) (pos j)
    _ = 1 / 16 := by rw [← Finset.sum_mul, total, one_mul]

#print axioms pair
#print axioms density
#print axioms effect
#print axioms at_least_three
#print axioms product
#print axioms extreme
#print axioms mixture

end Depth343
