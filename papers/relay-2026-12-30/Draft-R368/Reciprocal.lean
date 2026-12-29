import Mathlib

/-!
R368. A finite real autocorrelation record transports an exact inverse
polynomial and controls the error when the record is perturbed.
The competing spaces can have unrelated dimensions.
-/

namespace Reciprocal368
open Finset
open scoped RealInnerProductSpace

noncomputable section

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]

def orbit (U : E ≃ₗᵢ[ℝ] E) (x : E) : ℕ → E
  | 0 => x
  | n+1 => U (orbit U x n)

def auto (U : E ≃ₗᵢ[ℝ] E) (x : E) (n : ℕ) := ⟪x, orbit U x n⟫

def lag (i j : ℕ) := (i-j) + (j-i)

def weight (c : ℕ → ℝ) : ℕ → ℝ
  | 0 => -1
  | n+1 => c n

def predict (U : E ≃ₗᵢ[ℝ] E) (x : E) (N : ℕ) (c : ℕ → ℝ) :=
  ∑ k ∈ range (N+1), c k • orbit U x k

/-- A scalar expression using c₀ through c_N and autocorrelations through N+1. -/
def score (a : ℕ → ℝ) (N : ℕ) (c : ℕ → ℝ) :=
  ∑ i ∈ range (N+2), ∑ j ∈ range (N+2),
    weight c i * (weight c j * a (lag i j))

theorem orbit_gram (U : E ≃ₗᵢ[ℝ] E) (x : E) (i j : ℕ) :
    ⟪orbit U x i, orbit U x j⟫ = auto U x (lag i j) := by
  induction i generalizing j with
  | zero => simp [lag,auto,orbit]
  | succ i ih =>
    cases j with
    | zero =>
      rw [real_inner_comm]
      simp [lag,auto,orbit]
    | succ j =>
      rw [orbit,orbit,U.inner_map_map,ih]
      congr 1
      unfold lag
      omega

theorem score_residual (U : E ≃ₗᵢ[ℝ] E) (x : E) (N : ℕ) (c : ℕ → ℝ) :
    score (auto U x) N c = ‖U (predict U x N c) - x‖ ^ 2 := by
  have he : U (predict U x N c) - x =
      ∑ k ∈ range (N+2), weight c k • orbit U x k := by
    unfold predict
    rw [sum_range_succ' _ (N+1), map_sum]
    simp only [weight,orbit,map_smul,neg_smul,one_smul,sub_eq_add_neg]
  rw [he,← real_inner_self_eq_norm_sq,sum_inner]
  unfold score
  apply sum_congr rfl
  intro i _
  rw [inner_sum]
  apply sum_congr rfl
  intro j _
  rw [real_inner_smul_left,real_inner_smul_right,orbit_gram]

theorem score_inverse (U : E ≃ₗᵢ[ℝ] E) (x : E) (N : ℕ) (c : ℕ → ℝ) :
    score (auto U x) N c = ‖predict U x N c - U.symm x‖ ^ 2 := by
  rw [score_residual, ← U.norm_map (predict U x N c - U.symm x), map_sub,
    U.apply_symm_apply]

theorem zero_iff_inverse (U : E ≃ₗᵢ[ℝ] E) (x : E) (N : ℕ) (c : ℕ → ℝ) :
    score (auto U x) N c = 0 ↔ U.symm x = predict U x N c := by
  rw [score_inverse,sq_eq_zero_iff,norm_eq_zero,sub_eq_zero,eq_comm]

theorem score_same {a b : ℕ → ℝ} {N : ℕ} (c : ℕ → ℝ)
    (same : ∀ n ≤ N+1, a n = b n) : score a N c = score b N c := by
  apply sum_congr rfl
  intro i hi
  apply sum_congr rfl
  intro j hj
  rw [mem_range] at hi hj
  rw [same (lag i j) (by unfold lag; omega)]

/-- No finite dimension, shared Hilbert space, or fixed basis is required. -/
theorem transport {U : E ≃ₗᵢ[ℝ] E} {V : F ≃ₗᵢ[ℝ] F} {x : E} {y : F} {N : ℕ}
    {c : ℕ → ℝ} (same : ∀ n ≤ N+1, auto U x n = auto V y n)
    (fit : U (predict U x N c) = x) :
    V.symm y = predict V y N c := by
  rw [← zero_iff_inverse, ← score_same c same,score_residual,fit]
  simp

/-- Pairing the recovered inverse with any other axis gives the reversed
response using only forward cross readings in the competing space. -/
theorem paired_response {U : E ≃ₗᵢ[ℝ] E} {V : F ≃ₗᵢ[ℝ] F} {x : E} {y : F} {N : ℕ}
    {c : ℕ → ℝ} (same : ∀ n ≤ N+1, auto U x n = auto V y n)
    (fit : U (predict U x N c) = x) (z : F) :
    ⟪y,V z⟫ = ∑ k ∈ range (N+1), c k * ⟪z,orbit V y k⟫ := by
  have h := V.inner_map_map (V.symm y) z
  rw [V.apply_symm_apply,transport same fit] at h
  rw [h]
  unfold predict
  rw [sum_inner]
  apply sum_congr rfl
  intro i _
  rw [real_inner_smul_left,real_inner_comm]

theorem score_error {a b : ℕ → ℝ} {N : ℕ} {ε : ℝ} (c : ℕ → ℝ)
    (err : ∀ n ≤ N+1, |a n - b n| ≤ ε) :
    |score a N c - score b N c| ≤ ε * (∑ i ∈ range (N+2), |weight c i|)^2 := by
  unfold score
  rw [← sum_sub_distrib, pow_two, ← mul_assoc, mul_sum]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro i hi
  rw [← sum_sub_distrib, mul_sum, sum_mul]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro j hj
  rw [mem_range] at hi hj
  rw [← mul_sub, ← mul_sub, abs_mul,abs_mul]
  calc
    _ ≤ |weight c i| * (|weight c j| * ε) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
        (err (lag i j) (by unfold lag; omega)) (abs_nonneg _)) (abs_nonneg _)
    _ = _ := by ring

theorem transport_error {U : E ≃ₗᵢ[ℝ] E} {V : F ≃ₗᵢ[ℝ] F} {x : E} {y : F} {N : ℕ}
    {c : ℕ → ℝ} {ε : ℝ} (err : ∀ n ≤ N+1, |auto V y n - auto U x n| ≤ ε)
    (fit : U (predict U x N c) = x) :
    ‖predict V y N c - V.symm y‖ ^ 2 ≤ ε * (∑ i ∈ range (N+2), |weight c i|)^2 := by
  have h := score_error c err
  rw [score_inverse V,score_residual U,fit,sub_self,norm_zero,zero_pow (by decide : 2 ≠ 0),
    sub_zero,abs_of_nonneg (sq_nonneg _)] at h
  exact h

/-- With an approximate scalar score and a uniform error bound on the
autocorrelations, a unit probe inherits a quantitative error bound.
The forward cross readings themselves are taken exactly here. -/
theorem paired_error {U : E ≃ₗᵢ[ℝ] E} {x z : E} {N : ℕ} {a c : ℕ → ℝ} {ε δ : ℝ}
    (hz : ‖z‖ = 1) (err : ∀ n ≤ N+1, |auto U x n - a n| ≤ ε)
    (small : score a N c ≤ δ) :
    ((∑ k ∈ range (N+1), c k * ⟪z,orbit U x k⟫) - ⟪x,U z⟫)^2 ≤
      δ + ε * (∑ i ∈ range (N+2), |weight c i|)^2 := by
  have he : (∑ k ∈ range (N+1), c k * ⟪z,orbit U x k⟫) =
      ⟪predict U x N c,z⟫ := by
    unfold predict
    rw [sum_inner]
    apply sum_congr rfl
    intro i _
    rw [real_inner_smul_left,real_inner_comm]
  have hu := U.inner_map_map (U.symm x) z
  rw [U.apply_symm_apply] at hu
  rw [he, hu, ← inner_sub_left]
  have hb := abs_real_inner_le_norm (predict U x N c - U.symm x) z
  rw [hz, mul_one] at hb
  have hs := (le_abs_self _).trans (score_error c err)
  rw [score_inverse] at hs
  have hsq := pow_le_pow_left₀ (abs_nonneg _) hb 2
  rw [sq_abs] at hsq
  linarith only [hsq,hs,small]

/-- The two observed responses share a scalar t. Their product gain
d and nonzero responses identify the squared gains. -/
theorem calibration {B C b c t d : ℝ} (hB : B = b*t) (hC : C = c*t)
    (hd : d = b*c) (hnB : B ≠ 0) (hnC : C ≠ 0) :
    b^2 = d*B/C ∧ c^2 = d*C/B := by
  rw [eq_div_iff hnC,eq_div_iff hnB,hB,hC,hd]
  constructor <;> ring

#print axioms orbit_gram
#print axioms score_residual
#print axioms score_inverse
#print axioms zero_iff_inverse
#print axioms score_same
#print axioms transport
#print axioms paired_response
#print axioms score_error
#print axioms transport_error
#print axioms paired_error
#print axioms calibration

end
end Reciprocal368
