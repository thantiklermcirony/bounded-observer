import Mathlib.Algebra.Order.Star.Real
import Mathlib.Analysis.Real.Sqrt
import Mathlib.LinearAlgebra.Matrix.DotProduct
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R337. Changing the zero-frequency scale while preserving a finite sample.

The side-three calculation is for a real incidence matrix D and its
Gram matrix. Identifying the eigenvalues on the sample and interpreting
the limiting slope on a periodic extension are separate arguments.
-/

namespace Shadow337
noncomputable section
open Matrix

def h (x : ℝ) : ℝ := (6-x) * (3-x) * ((3-x)^2-3)
def g (x : ℝ) : ℝ := 1 + h x / 216

theorem at_zero : g 0 = 3/2 := by norm_num [g, h]
theorem at_two : g 2 = 26/27 := by norm_num [g, h]

def sampled (x : ℝ) : Prop :=
  x = 6 ∨ x = 3 ∨ x = 3 + Real.sqrt 3 ∨ x = 3 - Real.sqrt 3

theorem roots {x : ℝ} (hx : sampled x) : h x = 0 := by
  have hs : (Real.sqrt 3)^2 = 3 := Real.sq_sqrt (by norm_num)
  rcases hx with rfl | rfl | rfl | rfl
  · norm_num [h]
  · norm_num [h]
  · simp [h, hs]
  · simp [h, hs]

theorem at_sample {x : ℝ} (hx : sampled x) : g x = 1 := by
  rw [g, roots hx, zero_div, add_zero]

theorem range {x : ℝ} (hx : 0 ≤ x) (hy : x ≤ 6) :
    1/2 ≤ g x ∧ g x ≤ 3/2 := by
  have h₁ : |6-x| ≤ 6 := abs_le.mpr ⟨by linarith, by linarith⟩
  have h₂ : |3-x| ≤ 3 := abs_le.mpr ⟨by linarith, by linarith⟩
  have h₃ : |(3-x)^2-3| ≤ 6 := by
    rw [abs_le]
    exact ⟨by nlinarith [sq_nonneg (3-x)], by nlinarith [mul_nonneg hx (sub_nonneg.mpr hy)]⟩
  have hb : |h x| ≤ 108 := by
    rw [h, abs_mul, abs_mul]
    calc
      _ ≤ 6*3*6 := mul_le_mul (mul_le_mul h₁ h₂ (abs_nonneg _) (by norm_num))
          h₃ (abs_nonneg _) (by norm_num)
      _ = _ := by norm_num
  obtain ⟨hlo, hhi⟩ := abs_le.mp hb
  unfold g
  constructor <;> linarith

section MatrixAction

variable {F E : Type*} [Fintype F] [DecidableEq F]

def shift (L : Matrix F F ℝ) (a : ℝ) := a • (1 : Matrix F F ℝ) - L

def filterMatrix (L : Matrix F F ℝ) : Matrix F F ℝ :=
  1 + (1/216 : ℝ) • (shift L 6 * shift L 3 * ((shift L 3)^2 - (3 : ℝ) • (1 : Matrix F F ℝ)))

theorem shift_action {L : Matrix F F ℝ} {v : F → ℝ} {x : ℝ}
    (he : L *ᵥ v = x • v) (a : ℝ) :
    shift L a *ᵥ v = (a-x) • v := by
  rw [shift, sub_mulVec, smul_mulVec, one_mulVec, he, sub_smul]

theorem filter_action {L : Matrix F F ℝ} {v : F → ℝ} {x : ℝ}
    (he : L *ᵥ v = x • v) :
    filterMatrix L *ᵥ v = g x • v := by
  have hs : ((shift L 3)^2 - (3 : ℝ) • (1 : Matrix F F ℝ)) *ᵥ v =
      ((3-x)^2-3) • v := by
    rw [sub_mulVec, sq, ← mulVec_mulVec, shift_action he, mulVec_smul,
        shift_action he, smul_mulVec, one_mulVec, smul_smul, ← sub_smul, sq]
  rw [filterMatrix, add_mulVec, one_mulVec, smul_mulVec, ← mulVec_mulVec,
      hs, mulVec_smul, ← mulVec_mulVec, shift_action he,
      mulVec_smul, shift_action he, smul_smul, smul_smul, smul_smul]
  rw [g, h, add_smul, one_smul]
  congr 2
  ring

variable [Fintype E]

/-- Even the changed zero-frequency multiplier gives identical edge
outputs because the zero eigenspace of DᵀD is killed by D. -/
theorem identical (D : Matrix E F ℝ) {v : F → ℝ} {x : ℝ}
    (he : (Dᵀ * D) *ᵥ v = x • v) (hx : x = 0 ∨ sampled x) :
    (D * filterMatrix (Dᵀ * D)) *ᵥ v = D *ᵥ v := by
  rw [← mulVec_mulVec, filter_action he, mulVec_smul]
  rcases hx with rfl | hs
  · rw [zero_smul] at he
    have hz : D *ᵥ v = 0 := by
      apply (Matrix.conjTranspose_mul_self_mulVec_eq_zero D v).mp
      simpa only [Matrix.conjTranspose_eq_transpose_of_trivial] using he
    rw [hz, smul_zero]
  · rw [at_sample hs, one_smul]

end MatrixAction

section ArbitrarySample

def p (S : Finset ℝ) (x : ℝ) : ℝ := ∏ l ∈ S, (1 - x/l)^2
def gR (S : Finset ℝ) (r x : ℝ) : ℝ := (1 - p S x)^2 + r * p S x

theorem positive (S : Finset ℝ) {r : ℝ} (hr : 0 < r) (x : ℝ) : 0 < gR S r x := by
  have hp : 0 ≤ p S x := Finset.prod_nonneg fun _ _ => sq_nonneg _
  unfold gR
  rcases hp.eq_or_lt with hz | hpos
  · rw [← hz]
    norm_num
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hr hpos)

theorem prescribed (S : Finset ℝ) (r : ℝ) : gR S r 0 = r := by
  simp [gR, p]

theorem agrees {S : Finset ℝ} (hS : ∀ l ∈ S, 0 < l) (r : ℝ) {x : ℝ} (hx : x ∈ S) :
    gR S r x = 1 := by
  have hz : p S x = 0 := by
    apply Finset.prod_eq_zero hx
    simp [div_self (hS x hx).ne']
  simp [gR, hz]

end ArbitrarySample
end

#print axioms at_zero
#print axioms at_two
#print axioms roots
#print axioms at_sample
#print axioms range
#print axioms shift_action
#print axioms filter_action
#print axioms identical
#print axioms positive
#print axioms prescribed
#print axioms agrees

end Shadow337
