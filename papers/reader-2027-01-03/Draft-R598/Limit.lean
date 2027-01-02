import Mathlib
open Finset
namespace SpatialLimits

theorem minWeight (a b t f : ℝ) (ha : 0 < a)
    (h : a*t^2 ≤ b) (hf : 0 ≤ f) (hu : f ≤ 1) (ht : t^2 ≤ 1) :
    (1-b/a)*f ≤ 1-t^2 := by
  have h₁ : t^2 ≤ b/a := (le_div_iff₀ ha).mpr (by linarith)
  have h₂ := mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hu)
  nlinarith [mul_le_mul_of_nonneg_right h₁ hf]

theorem separated {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ]
    (p w m : ι → ℝ) (X : κ → ℝ) (K : ι → κ → κ → ℝ) (d : ℝ)
    (h : ∀ j, m j ≤ w j) (hp : ∀ j, 0 ≤ p j)
    (expansion : ∀ j, m j * p j = ∑ a, ∑ b, K j a b * (X a * X b))
    (kernel : ∀ a b, (∑ j, K j a b) = if a=b then d else 0) :
    d * (∑ a, (X a)^2) ≤ ∑ j, w j * p j := by
  have L : ∑ j, m j * p j = d * (∑ a, (X a)^2) := by
    simp_rw [expansion]
    rw [sum_comm]
    have flip : ∀ a, ∑ j, ∑ b, K j a b * (X a * X b) =
        ∑ b, (∑ j, K j a b) * (X a * X b) := by
      intro a
      rw [sum_comm]
      simp_rw [sum_mul]
    simp_rw [flip, kernel, ite_mul, zero_mul]
    simp [mul_sum, pow_two]
  rw [← L]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (h i) (hp i)

theorem receiver {ι : Type*} [Fintype ι] (a b : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (H : ∑ i, a i = 1) (J : ∑ i, b i = 1) :
    ∑ i, Real.sqrt (a i * b i) ≤ 1 := by
  have S : ∑ i, Real.sqrt (a i * b i) ≤ ∑ i, (a i / 2 + b i / 2) := by
    refine sum_le_sum (fun i _ => ?_)
    rw [Real.sqrt_le_iff]
    exact ⟨by linarith [ha i,hb i], by nlinarith [sq_nonneg (a i-b i)]⟩
  rw [sum_add_distrib, ← sum_div, ← sum_div, H, J] at S
  linarith

theorem aliasFloor (N a M : ℝ) (hn : 0 < N) (ha : 0 ≤ a) (hm : a ≤ M) :
    a/(N+M) ≤ 1-Real.exp (-(a/N)) := by
  have q := div_nonneg ha hn.le
  rw [Real.exp_neg]
  have lb : (1:ℝ)+a/N ≤ Real.exp (a/N) := by linarith [Real.add_one_le_exp (a/N)]
  have le : (Real.exp (a/N))⁻¹ ≤ (1+a/N)⁻¹ := by
    simpa using one_div_le_one_div_of_le (by linarith : 0 < 1+a/N) lb
  have id : 1-(1+a/N)⁻¹ = a/(N+a) := by field_simp; ring
  have u := div_le_div_of_nonneg_left ha (show 0 < N+a by linarith)
      (show N+a ≤ N+M by linarith)
  linarith

end SpatialLimits
#print axioms SpatialLimits.minWeight
#print axioms SpatialLimits.separated
#print axioms SpatialLimits.receiver
#print axioms SpatialLimits.aliasFloor
