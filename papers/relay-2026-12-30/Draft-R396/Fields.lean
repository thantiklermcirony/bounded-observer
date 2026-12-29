import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R396. The gap from two unit axes and the stability estimate after absorption.
The inner product argument works over both the real and the complex numbers. -/

open scoped InnerProductSpace ComplexConjugate

namespace Fields396

variable {𝕜 E : Type*} [RCLike 𝕜] [NormedAddCommGroup E] [InnerProductSpace 𝕜 E]
variable {a b : E} {c : ℝ}

theorem twoColumns (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (hc : ‖⟪a, b⟫_𝕜‖ ≤ c) (u v : 𝕜) :
    ‖u • a + v • b‖ ^ 2 ≤ (1+c) * (‖u‖ ^ 2 + ‖v‖ ^ 2) := by
  have hn := (norm_nonneg _).trans hc
  have bound : RCLike.re ⟪u • a, v • b⟫_𝕜 ≤ ‖u‖ * ‖v‖ * c := by
    apply (RCLike.re_le_norm _).trans
    rw [inner_smul_left, inner_smul_right, norm_mul, norm_mul, RCLike.norm_conj,
      ← mul_assoc]
    exact mul_le_mul_of_nonneg_left hc (mul_nonneg (norm_nonneg _) (norm_nonneg _))
  rw [norm_add_sq (𝕜 := 𝕜), norm_smul, norm_smul, ha, hb, mul_one, mul_one]
  linarith [mul_nonneg hn (sq_nonneg (‖u‖ - ‖v‖))]

theorem projectionInner (a x : E) :
    RCLike.re ⟪x, ⟪a, x⟫_𝕜 • a⟫_𝕜 = ‖⟪a, x⟫_𝕜‖ ^ 2 := by
  rw [inner_smul_right, ← inner_conj_symm x a, RCLike.re_eq_norm_of_mul_conj,
    norm_mul, RCLike.norm_conj, sq]

theorem projectionResidual (ha : ‖a‖ = 1) (x : E) :
    ‖x - ⟪a,x⟫_𝕜 • a‖ ^ 2 = ‖x‖ ^ 2 - ‖⟪a,x⟫_𝕜‖ ^ 2 := by
  rw [norm_sub_sq (𝕜 := 𝕜), projectionInner, norm_smul, ha, mul_one]
  ring

theorem twoComponents (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (hc : ‖⟪a, b⟫_𝕜‖ ≤ c) (x : E) :
    ‖⟪a,x⟫_𝕜‖ ^ 2 + ‖⟪b,x⟫_𝕜‖ ^ 2 ≤ (1+c)*‖x‖ ^ 2 := by
  let y := ⟪a,x⟫_𝕜 • a + ⟪b,x⟫_𝕜 • b
  let q := ‖⟪a,x⟫_𝕜‖ ^ 2 + ‖⟪b,x⟫_𝕜‖ ^ 2
  have hq : RCLike.re ⟪x, y⟫_𝕜 = q := by
    dsimp [y, q]
    rw [inner_add_right, map_add, projectionInner, projectionInner]
  have hp : q ≤ ‖x‖ * ‖y‖ := by
    rw [← hq]
    exact (RCLike.re_le_norm _).trans (norm_inner_le_norm _ _)
  have hnn : 0 ≤ q := add_nonneg (sq_nonneg _) (sq_nonneg _)
  have hh : q ^ 2 ≤ ‖x‖ ^ 2 * ((1+c)*q) := by
    have hs := (sq_le_sq₀ hnn (hnn.trans hp)).mpr hp
    rw [mul_pow] at hs
    exact hs.trans (mul_le_mul_of_nonneg_left (twoColumns ha hb hc _ _) (sq_nonneg _))
  rcases hnn.eq_or_lt with he | he
  · change q ≤ _
    rw [← he]
    exact mul_nonneg (add_nonneg zero_le_one ((norm_nonneg _).trans hc)) (sq_nonneg _)
  · apply le_of_mul_le_mul_right _ he
    change q * q ≤ _
    linarith

theorem twoAxisGap (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (hc : ‖⟪a, b⟫_𝕜‖ ≤ c) (x : E) :
    (1-c)*‖x‖ ^ 2 ≤ ‖x - ⟪a,x⟫_𝕜 • a‖ ^ 2 + ‖x - ⟪b,x⟫_𝕜 • b‖ ^ 2 := by
  rw [projectionResidual ha, projectionResidual hb]
  linarith [twoComponents ha hb hc x]

theorem absorb {γ B R δ err : ℝ} (small : 2 * R * δ < γ)
    (bound : γ * err ≤ B + 2 * R * δ * err) :
    err ≤ B / (γ - 2 * R * δ) := by
  rw [le_div_iff₀ (sub_pos.mpr small)]
  linarith

theorem summedGap {ι : Type*} (s : Finset ι) (x : ι → E)
    (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (hc : ‖⟪a, b⟫_𝕜‖ ≤ c) :
    (1-c) * (∑ i ∈ s, ‖x i‖ ^ 2) ≤
      (∑ i ∈ s, ‖x i - ⟪a,x i⟫_𝕜 • a‖ ^ 2) +
      (∑ i ∈ s, ‖x i - ⟪b,x i⟫_𝕜 • b‖ ^ 2) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun i _ => twoAxisGap ha hb hc (x i)

theorem residualCertificate (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (hc : ‖⟪a, b⟫_𝕜‖ ≤ c) (x : E) {B R δ : ℝ}
    (small : 2 * R * δ < 1-c)
    (measured : ‖x - ⟪a,x⟫_𝕜 • a‖ ^ 2 + ‖x - ⟪b,x⟫_𝕜 • b‖ ^ 2 ≤
      B + 2 * R * δ * ‖x‖ ^ 2) :
    ‖x‖ ^ 2 ≤ B / (1-c-2 * R * δ) :=
  absorb small ((twoAxisGap ha hb hc x).trans measured)

end Fields396
#print axioms Fields396.twoColumns
#print axioms Fields396.projectionInner
#print axioms Fields396.projectionResidual
#print axioms Fields396.twoComponents
#print axioms Fields396.twoAxisGap
#print axioms Fields396.absorb
#print axioms Fields396.summedGap
#print axioms Fields396.residualCertificate
