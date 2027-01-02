import Mathlib
namespace Spectral
open Finset

/- A positive separating cosine combination rules out every finite spectrum,
   even with arbitrary multiplicities and arbitrary probabilities. -/
theorem separates {ι κ : Type*} [Fintype ι] [Fintype κ]
    (d c : ι → ℝ) (r p : κ → ℝ)
    (R : ℝ) (band : ∀ j, |r j| ≤ R)
    (nonneg : ∀ j, 0 ≤ p j) (norm : ∑ j, p j=1)
    (dual : ∀ x : ℝ, |x| ≤ R → 0 < ∑ i, c i * Real.cos (d i*x))
    (zeros : ∀ i, ∑ j, p j * Real.cos (d i*r j)=0) : False := by
  have existsPos : ∃ j, 0 < p j := by
    by_contra! h
    have hw : ∑ j, p j ≤ 0 := Finset.sum_nonpos fun j _ => h j
    linarith
  obtain ⟨j,hj⟩ := existsPos
  have lt : 0 < ∑ k, p k * (∑ i, c i * Real.cos (d i * r k)) := by
    apply Finset.sum_pos'
    · intro k _
      exact mul_nonneg (nonneg k) (dual _ (band k)).le
    · exact ⟨j, Finset.mem_univ j,mul_pos hj (dual _ (band j))⟩
  simp_rw [Finset.mul_sum] at lt
  rw [Finset.sum_comm] at lt
  have rearr (i : ι) : ∑ j, p j * (c i * Real.cos (d i * r j))=0 := by
    simp_rw [mul_left_comm (p _) (c i)]
    rw [← Finset.mul_sum,zeros,mul_zero]
  simp [rearr] at lt

theorem stable (m t x e r : ℝ) (small : r<1) (good : e < (1-r)*m)
    (wt : m ≤ t) (move : |x-t| ≤ e+r*|x-t|) : 0 < x := by
  have h : (1-r)*|x-t| < (1-r)*m := by linarith
  have := lt_of_mul_lt_mul_left h (by linarith : 0 ≤ 1-r)
  linarith [neg_le_abs (x-t)]

theorem midpoint (x d : ℝ) :
    Real.cos (d*x) + Real.cos (d*(-x)) = 2*Real.cos (d*x) ∧
    Real.sin (d*x)+Real.sin (d*(-x))=0 := by
  rw [mul_neg,Real.cos_neg,Real.sin_neg]
  constructor <;> ring

theorem width :
    (1756406/100000:ℝ)/(1756404/100000)-1 < 12/10000000 := by norm_num

theorem decode (p c r : ℝ) (err : |c| ≤ 4/10^13)
    (shift : |r| ≤ 1756406/100000000) (h : 1-p ≤ (5*|c|+|r|)^2) :
    99969/100000 < p := by
  have a : (5*|c|+|r|)^2 ≤ (5*(4/10^13)+1756406/100000000:ℝ)^2 := by gcongr
  linarith

theorem susceptibility (D c a v : ℝ) :
    (D-c)^2*(a-v)=((D-c)*(2*D^2*(D-c)*(a-v)))/(2*D^2) ∨ D=0 := by
  by_cases h : D=0
  · exact Or.inr h
  · left
    field_simp

end Spectral
#print axioms Spectral.separates
#print axioms Spectral.stable
#print axioms Spectral.midpoint
#print axioms Spectral.width
#print axioms Spectral.decode
#print axioms Spectral.susceptibility
