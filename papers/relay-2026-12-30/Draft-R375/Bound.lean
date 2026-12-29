import Mathlib

/-!
R375. From two small vector second differences to quantitative bounds
on the displacement of the intercept and slope under a real isometry.
-/
namespace Bound375
open scoped RealInnerProductSpace
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def D (T : E →ₗᵢ[ℝ] E) (x : E) := T x - x

def sample (T : E →ₗᵢ[ℝ] E) (u v : E) (k : ℕ) := (T^k) (u + (k:ℝ) • v)

def residual (T : E →ₗᵢ[ℝ] E) (u v : E) (k : ℕ) :=
  sample T u v (k+2) + sample T u v k - (2:ℝ) • sample T u v (k+1)

theorem inner_second (T : E →ₗᵢ[ℝ] E) (x : E) :
    ⟪T x,D T (D T x)⟫ = -‖D T x‖^2 := by
  rw [D,inner_sub_right,T.inner_map_map,← real_inner_self_eq_norm_sq]
  conv_rhs => rw [D,inner_sub_left]
  rw [D]
  ring

theorem square (T : E →ₗᵢ[ℝ] E) (x : E) :
    ‖D T x‖^2 ≤ ‖x‖ * ‖D T (D T x)‖ := by
  have h := abs_real_inner_le_norm (T x) (D T (D T x))
  rwa [inner_second,abs_neg,abs_of_nonneg (sq_nonneg _),T.norm_map] at h

theorem cube (T : E →ₗᵢ[ℝ] E) (x : E) :
    ‖D T x‖^3 ≤ ‖x‖^2 * ‖D T (D T (D T x))‖ := by
  by_cases hz : ‖D T x‖ = 0
  · rw [hz,zero_pow (by decide : 3 ≠ 0)]
    exact mul_nonneg (sq_nonneg _) (norm_nonneg _)
  have hp := lt_of_le_of_ne (norm_nonneg _) (Ne.symm hz)
  apply le_of_mul_le_mul_left _ hp
  calc
    _ = (‖D T x‖^2)^2 := by ring
    _ ≤ (‖x‖ * ‖D T (D T x)‖)^2 :=
      pow_le_pow_left₀ (sq_nonneg _) (square T x) 2
    _ = ‖x‖^2 * ‖D T (D T x)‖^2 := mul_pow _ _ _
    _ ≤ ‖x‖^2 * (‖D T x‖ * ‖D T (D T (D T x))‖) :=
      mul_le_mul_of_nonneg_left (square T (D T x)) (sq_nonneg _)
    _ = _ := by ring

theorem first_residual (T : E →ₗᵢ[ℝ] E) (u v : E) :
    residual T u v 0 = D T (D T u) + (2:ℝ) • T (D T v) := by
  norm_num [residual,sample,pow_succ,LinearIsometry.coe_mul,D,map_add,map_sub,map_smul]
  module

/-- This form needs no inverse for T. -/
theorem slope_identity (T : E →ₗᵢ[ℝ] E) (u v : E) :
    T (D T (D T v)) = residual T u v 1 - T (residual T u v 0) := by
  norm_num [residual,sample,pow_succ,LinearIsometry.coe_mul,D,map_add,map_sub,map_smul]
  module

theorem intercept_identity (T : E →ₗᵢ[ℝ] E) (u v : E) :
    D T (D T (D T u)) =
    (3:ℝ) • T (residual T u v 0) - residual T u v 0 - (2:ℝ) • residual T u v 1 := by
  norm_num [residual,sample,pow_succ,LinearIsometry.coe_mul,D,map_add,map_sub,map_smul]
  module

theorem slope_bound (T : E →ₗᵢ[ℝ] E) (u v : E) :
    ‖D T (D T v)‖ ≤ ‖residual T u v 0‖ + ‖residual T u v 1‖ := by
  rw [← T.norm_map (D T (D T v)),slope_identity]
  exact (norm_sub_le _ _).trans (by rw [T.norm_map,add_comm])

theorem intercept_bound (T : E →ₗᵢ[ℝ] E) (u v : E) :
    ‖D T (D T (D T u))‖ ≤ 4 * ‖residual T u v 0‖ + 2 * ‖residual T u v 1‖ := by
  rw [intercept_identity]
  apply (norm_sub_le _ _).trans
  apply (add_le_add_left (norm_sub_le _ _) _).trans
  rw [norm_smul,norm_smul,T.norm_map,Real.norm_eq_abs,Real.norm_eq_abs]
  norm_num
  linarith

theorem stability {T : E →ₗᵢ[ℝ] E} {u v : E} {ε : ℝ}
    (h0 : ‖residual T u v 0‖ ≤ ε) (h1 : ‖residual T u v 1‖ ≤ ε) :
    ‖D T u‖^3 ≤ ‖u‖^2 * (6*ε) ∧ ‖D T v‖^2 ≤ ‖v‖ * (2*ε) := by
  constructor
  · apply (cube T u).trans
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
    linarith only [intercept_bound T u v,h0,h1]
  · apply (square T v).trans
    apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
    linarith only [slope_bound T u v,h0,h1]

theorem residual_of_fit {T : E →ₗᵢ[ℝ] E} {u v a b : E} {δ : ℝ}
    (h : ∀ j : ℕ, j < 4 → ‖sample T u v j - (a + (j:ℝ) • b)‖ ≤ δ)
    (k : ℕ) (hk : k < 2) : ‖residual T u v k‖ ≤ 4*δ := by
  let e : ℕ → E := fun j => sample T u v j - (a + (j:ℝ) • b)
  have he : ∀ j : ℕ, j < 4 → ‖e j‖ ≤ δ := h
  have hr : residual T u v k = e (k+2) + e k - (2:ℝ) • e (k+1) := by
    unfold residual e
    simp only [Nat.cast_add,Nat.cast_one,Nat.cast_ofNat]
    module
  rw [hr]
  apply (norm_sub_le _ _).trans
  apply (add_le_add_left (norm_add_le _ _) _).trans
  rw [norm_smul,Real.norm_eq_abs,abs_of_pos (by norm_num : (0:ℝ) < 2)]
  linarith only [he (k+2) (by omega),he k (by omega),he (k+1) (by omega)]

theorem stability_of_fit {T : E →ₗᵢ[ℝ] E} {u v a b : E} {δ : ℝ}
    (h : ∀ j : ℕ, j < 4 → ‖sample T u v j - (a + (j:ℝ) • b)‖ ≤ δ) :
    ‖D T u‖^3 ≤ ‖u‖^2 * (24*δ) ∧ ‖D T v‖^2 ≤ ‖v‖ * (8*δ) := by
  have hs := stability (residual_of_fit h 0 (by decide)) (residual_of_fit h 1 (by decide))
  rwa [← mul_assoc (6:ℝ),← mul_assoc (2:ℝ),
    show (6:ℝ)*4 = 24 by norm_num,show (2:ℝ)*4 = 8 by norm_num] at hs

/-- Equality in both constants at once for a real reflection. -/
theorem sharp :
    ∃ (T : ℝ →ₗᵢ[ℝ] ℝ) (u v : ℝ), u ≠ 0 ∧ v ≠ 0 ∧
      ‖residual T u v 0‖ = 1 ∧ ‖residual T u v 1‖ = 1 ∧
      ‖D T u‖^3 = ‖u‖^2 * 6 ∧ ‖D T v‖^2 = ‖v‖ * 2 := by
  let T : ℝ →ₗᵢ[ℝ] ℝ := (LinearIsometryEquiv.neg ℝ).toLinearIsometry
  have ht : ∀ x : ℝ, T x = -x := fun _ => rfl
  refine ⟨T,3/4,-1/2,?_⟩
  norm_num [residual,sample,pow_succ,LinearIsometry.coe_mul,D,ht,Real.norm_eq_abs]

#print axioms inner_second
#print axioms square
#print axioms cube
#print axioms first_residual
#print axioms slope_identity
#print axioms intercept_identity
#print axioms slope_bound
#print axioms intercept_bound
#print axioms stability
#print axioms residual_of_fit
#print axioms stability_of_fit
#print axioms sharp

end
end Bound375
