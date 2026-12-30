import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Sample443

open Finset
open scoped RealInnerProductSpace
noncomputable section

-- A script law on a finite alphabet. Tuples are sampled with replacement.
variable {I : Type*} (p : I → ℝ)

def mass {L : ℕ} (x : Fin L → I) : ℝ := ∏ j, p (x j)

theorem nonnegative (hp : ∀ i, 0 ≤ p i) {L : ℕ} (x : Fin L → I) : 0 ≤ mass p x :=
  prod_nonneg fun j _ => hp (x j)

variable [Fintype I]

-- Separate the first draw without assuming any covariance identity.
theorem split (L : ℕ) (f : (Fin (L+1) → I) → ℝ) :
    (∑ x, mass p x * f x) =
    ∑ y : Fin L → I, mass p y * ∑ i : I, p i * f (Fin.cons i y) := by
  rw [← (Fin.consEquiv (fun _ : Fin (L+1) => I)).sum_comp (fun x => mass p x * f x),
    Fintype.sum_prod_type, sum_comm]
  apply sum_congr rfl
  intro y _
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  rw [Fin.consEquiv_apply]
  unfold mass
  rw [Fin.prod_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ]
  ring

theorem normalized (total : ∑ i, p i = 1) (L : ℕ) :
    (∑ x : Fin L → I, mass p x) = 1 := by
  induction L with
  | zero => simp [mass]
  | succ L ih =>
    simpa only [mul_one, total, ih] using split p L (fun _ => 1)

-- A real inner product space suffices, including complex matrices viewed
-- as real vectors with the real part of the Hilbert-Schmidt inner product.
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (v : I → E)

def mean : E := ∑ i, p i • v i

def variance : ℝ := ∑ i, p i * ‖v i - mean p v‖^2

def empirical {L : ℕ} (x : Fin L → I) : E := (L : ℝ)⁻¹ • ∑ j, v (x j)

theorem centered (total : ∑ i, p i = 1) :
    (∑ i, p i • (v i - mean p v)) = 0 := by
  simp only [smul_sub, sum_sub_distrib, ← sum_smul, total, one_smul]
  exact sub_self _

theorem shift (total : ∑ i, p i = 1) (y : E) :
    (∑ i, p i * ‖v i - mean p v + y‖^2) = variance p v + ‖y‖^2 := by
  have zero : (∑ i, p i * ⟪v i - mean p v, y⟫) = 0 := by
    simp only [← real_inner_smul_left, ← sum_inner, centered p v total, inner_zero_left]
  have term (i : I) : p i * ‖v i - mean p v + y‖^2 =
      p i * ‖v i - mean p v‖^2 + 2 * (p i * ⟪v i - mean p v, y⟫) + p i * ‖y‖^2 := by
    rw [norm_add_sq_real]
    ring
  simp only [term, sum_add_distrib, ← mul_sum, ← sum_mul, total, zero, mul_zero,
    add_zero, one_mul, variance]

theorem secondMoment (total : ∑ i, p i = 1) :
    (∑ i, p i * ‖v i‖^2) = variance p v + ‖mean p v‖^2 := by
  simpa only [sub_add_cancel] using shift p v total (mean p v)

theorem varianceBound (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (unit : ∀ i, ‖v i‖ ≤ 1) : variance p v ≤ 1 := by
  have h : (∑ i, p i * ‖v i‖^2) ≤ ∑ i, p i := by
    apply sum_le_sum
    intro i _
    exact mul_le_of_le_one_right (hp i) (pow_le_one₀ (norm_nonneg _) (unit i))
  rw [secondMoment p v total, total] at h
  exact (le_add_of_nonneg_right (sq_nonneg _)).trans h

theorem sumError (total : ∑ i, p i = 1) (L : ℕ) :
    (∑ x : Fin L → I, mass p x * ‖∑ j, (v (x j) - mean p v)‖^2) =
      (L : ℝ) * variance p v := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [split p L (fun x => ‖∑ j, (v (x j) - mean p v)‖^2)]
    simp only [Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ, shift p v total,
      mul_add, sum_add_distrib]
    rw [← sum_mul, normalized p total, ih, Nat.cast_succ]
    ring

theorem rescale {L : ℕ} (hL : 0 < L) (x : Fin L → I) :
    empirical v x - mean p v =
      (L : ℝ)⁻¹ • ∑ j, (v (x j) - mean p v) := by
  have nz : (L : ℝ) ≠ 0 := (Nat.cast_pos.mpr hL).ne'
  rw [sum_sub_distrib, smul_sub, sum_const, card_univ, Fintype.card_fin,
    ← Nat.cast_smul_eq_nsmul ℝ, inv_smul_smul₀ nz]
  rfl

theorem exactError (total : ∑ i, p i = 1) (L : ℕ) (hL : 0 < L) :
    (∑ x : Fin L → I, mass p x * ‖empirical v x - mean p v‖^2) =
      variance p v / L := by
  have nz : (L : ℝ) ≠ 0 := (Nat.cast_pos.mpr hL).ne'
  simp only [rescale p v hL, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  simp_rw [mul_left_comm (mass p _) ((L : ℝ)⁻¹ ^ 2)]
  rw [← mul_sum, sumError p v total]
  field_simp

theorem errorBound (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (unit : ∀ i, ‖v i‖ ≤ 1) (L : ℕ) (hL : 0 < L) :
    (∑ x : Fin L → I, mass p x * ‖empirical v x - mean p v‖^2) ≤ 1 / L := by
  rw [exactError p v total L hL]
  exact div_le_div_of_nonneg_right (varianceBound p v hp total unit) (Nat.cast_nonneg _)

end
end Sample443

#print axioms Sample443.nonnegative
#print axioms Sample443.split
#print axioms Sample443.normalized
#print axioms Sample443.centered
#print axioms Sample443.shift
#print axioms Sample443.secondMoment
#print axioms Sample443.varianceBound
#print axioms Sample443.sumError
#print axioms Sample443.rescale
#print axioms Sample443.exactError
#print axioms Sample443.errorBound
