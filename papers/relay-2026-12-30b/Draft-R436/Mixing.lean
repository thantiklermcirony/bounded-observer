import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Mixing436

open scoped RealInnerProductSpace

-- The rate is a convex combination of two separate bounds.
theorem pairBound (A B C D l q : ℝ) (hl : l ∈ Set.Icc (0 : ℝ) 1)
    (ha : A^2 ≤ q) (hb : B^2 ≤ q)
    (hx : A^2 + C^2 ≤ 1) (hy : B^2 + D^2 ≤ 1) :
    A*B + l*C*D ≤ l + (1-l)*q := by
  have h₁ : A*B ≤ q := by linarith only [ha, hb, sq_nonneg (A-B)]
  have h₂ : A*B + C*D ≤ 1 := by
    linarith only [hx, hy, sq_nonneg (A-B), sq_nonneg (C-D)]
  linarith only [mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr hl.2),
    mul_le_mul_of_nonneg_left h₂ hl.1]

theorem rootBound (A B C D l q : ℝ) (hl : l ∈ Set.Icc (0 : ℝ) 1)
    (hq : 0 ≤ q) (ha : |A| ≤ Real.sqrt q) (hb : |B| ≤ Real.sqrt q)
    (hx : A^2 + C^2 ≤ 1) (hy : B^2 + D^2 ≤ 1) :
    |A| * |B| + l*C*D ≤ l + (1-l)*q := by
  apply pairBound _ _ _ _ _ _ hl
  · exact le_trans (pow_le_pow_left₀ (abs_nonneg _) ha 2) (Real.sq_sqrt hq).le
  · exact le_trans (pow_le_pow_left₀ (abs_nonneg _) hb 2) (Real.sq_sqrt hq).le
  · rwa [sq_abs]
  · rwa [sq_abs]

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]

noncomputable def centered (e x : E) : E := x - ⟪e,x⟫ • e

theorem orthogonal (e x : E) (he : ‖e‖ = 1) : ⟪e,centered e x⟫ = 0 := by
  rw [centered, inner_sub_right, real_inner_smul_right, real_inner_self_eq_norm_sq, he]
  ring

theorem budget (e x : E) (he : ‖e‖ = 1) :
    ⟪e,x⟫^2 + ‖centered e x‖^2 = ‖x‖^2 := by
  rw [centered, norm_sub_sq_real, real_inner_smul_right, real_inner_comm e x,
      norm_smul, he, mul_one, Real.norm_eq_abs, sq_abs]
  ring

-- T fixes the distinguished direction on both sides. It can be non-self-adjoint.
theorem splitEntry (e x y : E) (T : E →ₗ[ℝ] E)
    (he : ‖e‖ = 1) (fix : T e = e) (preserve : ∀ z, ⟪e,T z⟫ = ⟪e,z⟫) :
    ⟪x,T y⟫ = ⟪e,x⟫ * ⟪e,y⟫ + ⟪centered e x,T (centered e y)⟫ := by
  rw [centered, centered, map_sub, map_smul, fix, inner_sub_left,
    inner_sub_right, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_smul_right, real_inner_smul_left, preserve, real_inner_self_eq_norm_sq,
    real_inner_comm e x, he]
  ring

theorem mixedEntry (e x y : E) (T : E →ₗ[ℝ] E) (l q : ℝ)
    (hl : l ∈ Set.Icc (0 : ℝ) 1) (hq : 0 ≤ q)
    (he : ‖e‖ = 1) (fix : T e = e) (preserve : ∀ z, ⟪e,T z⟫ = ⟪e,z⟫)
    (mix : ∀ z, ⟪e,z⟫ = 0 → ‖T z‖ ≤ l * ‖z‖)
    (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1)
    (ha : |⟪e,x⟫| ≤ Real.sqrt q) (hb : |⟪e,y⟫| ≤ Real.sqrt q) :
    |⟪x,T y⟫| ≤ l+(1-l)*q := by
  have hxc : ⟪e,x⟫^2 + ‖centered e x‖^2 ≤ 1 := by
    rw [budget e x he]
    simpa using pow_le_pow_left₀ (norm_nonneg _) hx 2
  have hyd : ⟪e,y⟫^2 + ‖centered e y‖^2 ≤ 1 := by
    rw [budget e y he]
    simpa using pow_le_pow_left₀ (norm_nonneg _) hy 2
  rw [splitEntry e x y T he fix preserve]
  refine le_trans (abs_add_le _ _) ?_
  rw [abs_mul]
  refine le_trans (add_le_add (le_refl _) ?_) (rootBound _ _ _ _ _ _ hl hq ha hb hxc hyd)
  refine le_trans (abs_real_inner_le_norm _ _) ?_
  calc
    _ ≤ ‖centered e x‖ * (l * ‖centered e y‖) :=
      mul_le_mul_of_nonneg_left (mix _ (orthogonal e y he)) (norm_nonneg _)
    _ = _ := by ring

theorem normFromEntries (S : F →ₗ[ℝ] F) (k : ℝ)
    (test : ∀ u v, ‖u‖ = 1 → ‖v‖ = 1 → |⟪u,S v⟫| ≤ k) (z : F) :
    ‖S z‖ ≤ k * ‖z‖ := by
  by_cases hz : z = 0
  · simp [hz]
  have unit (u : F) (h : u ≠ 0) : ‖‖u‖⁻¹ • u‖ = 1 := by
    rw [norm_smul, Real.norm_of_nonneg (inv_nonneg.mpr (norm_nonneg _)),
      inv_mul_cancel₀ (norm_ne_zero_iff.mpr h)]
  by_cases hs : S z = 0
  · have h := le_trans (abs_nonneg _) (test _ _ (unit z hz) (unit z hz))
    rw [hs, norm_zero]
    exact mul_nonneg h (norm_nonneg _)
  have h := le_trans (le_abs_self _) (test _ _ (unit _ hs) (unit _ hz))
  rw [map_smul, real_inner_smul_left, real_inner_smul_right,
    real_inner_self_eq_norm_sq] at h
  have hs' := norm_pos_iff.mpr hs
  have hz' := norm_pos_iff.mpr hz
  field_simp at h
  linarith only [h]

theorem compressedStep (e : E) (J : F →ₗ[ℝ] E) (T : E →ₗ[ℝ] E)
    (S : F →ₗ[ℝ] F) (l q : ℝ) (hl : l ∈ Set.Icc (0 : ℝ) 1) (hq : 0 ≤ q)
    (he : ‖e‖ = 1) (fix : T e = e) (preserve : ∀ z, ⟪e,T z⟫ = ⟪e,z⟫)
    (mix : ∀ z, ⟪e,z⟫ = 0 → ‖T z‖ ≤ l * ‖z‖)
    (image : ∀ u, ‖u‖ = 1 → ‖J u‖ ≤ 1 ∧ |⟪e,J u⟫| ≤ Real.sqrt q)
    (form : ∀ u v, ⟪u,S v⟫ = ⟪J u,T (J v)⟫) (z : F) :
    ‖S z‖ ≤ (l+(1-l)*q) * ‖z‖ := by
  apply normFromEntries
  intro u v hu hv
  rw [form]
  exact mixedEntry e (J u) (J v) T l q hl hq he fix preserve mix
    (image u hu).1 (image v hv).1 (image u hu).2 (image v hv).2

omit [InnerProductSpace ℝ F] in
theorem chainNorm (k : ℝ) (hk : 0 ≤ k) (z : ℕ → F) (n : ℕ)
    (step : ∀ i < n, ‖z (i+1)‖ ≤ k * ‖z i‖) :
    ‖z n‖ ≤ k^n * ‖z 0‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    refine le_trans (step n (Nat.lt_succ_self _)) ?_
    refine le_trans (mul_le_mul_of_nonneg_left h hk) ?_
    rw [pow_succ]
    exact le_of_eq (by ring)

-- For N visits the list of between-visit transitions has length N-1.
theorem survival (l q : ℝ) (hl : l ∈ Set.Icc (0 : ℝ) 1) (hq : 0 ≤ q)
    (u : F) (z : ℕ → F) (N : ℕ)
    (hu : ‖u‖ ≤ Real.sqrt q) (hz : ‖z 0‖ ≤ Real.sqrt q)
    (step : ∀ i < N-1, ‖z (i+1)‖ ≤ (l+(1-l)*q) * ‖z i‖) :
    |⟪u,z (N-1)⟫| ≤ q * (l+(1-l)*q)^(N-1) := by
  have hk : 0 ≤ l+(1-l)*q := add_nonneg hl.1 (mul_nonneg (sub_nonneg.mpr hl.2) hq)
  have h := le_trans (chainNorm _ hk z _ step)
    (mul_le_mul_of_nonneg_left hz (pow_nonneg hk _))
  refine le_trans (abs_real_inner_le_norm _ _) ?_
  refine le_trans (mul_le_mul hu h (norm_nonneg _) (Real.sqrt_nonneg _)) ?_
  calc
    _ = (Real.sqrt q)^2 * (l+(1-l)*q)^(N-1) := by ring
    _ ≤ _ := by rw [Real.sq_sqrt hq]

theorem compressedSurvival (e : E) (J : F →ₗ[ℝ] E) (T : ℕ → E →ₗ[ℝ] E)
    (S : ℕ → F →ₗ[ℝ] F) (l q : ℝ) (hl : l ∈ Set.Icc (0 : ℝ) 1) (hq : 0 ≤ q)
    (he : ‖e‖ = 1) (N : ℕ)
    (fix : ∀ i < N-1, T i e = e)
    (preserve : ∀ i < N-1, ∀ y, ⟪e,T i y⟫ = ⟪e,y⟫)
    (mix : ∀ i < N-1, ∀ y, ⟪e,y⟫ = 0 → ‖T i y‖ ≤ l * ‖y‖)
    (image : ∀ v, ‖v‖ = 1 → ‖J v‖ ≤ 1 ∧ |⟪e,J v⟫| ≤ Real.sqrt q)
    (form : ∀ i < N-1, ∀ u v, ⟪u,S i v⟫ = ⟪J u,T i (J v)⟫)
    (u : F) (z : ℕ → F) (hu : ‖u‖ ≤ Real.sqrt q) (hz : ‖z 0‖ ≤ Real.sqrt q)
    (evolve : ∀ i < N-1, z (i+1) = S i (z i)) :
    |⟪u,z (N-1)⟫| ≤ q * (l+(1-l)*q)^(N-1) := by
  apply survival l q hl hq u z N hu hz
  intro i hi
  rw [evolve i hi]
  exact compressedStep e J (T i) (S i) l q hl hq he (fix i hi)
    (preserve i hi) (mix i hi) image (form i hi) (z i)

end Mixing436

#print axioms Mixing436.pairBound
#print axioms Mixing436.rootBound
#print axioms Mixing436.orthogonal
#print axioms Mixing436.budget
#print axioms Mixing436.splitEntry
#print axioms Mixing436.mixedEntry
#print axioms Mixing436.normFromEntries
#print axioms Mixing436.compressedStep
#print axioms Mixing436.chainNorm
#print axioms Mixing436.survival
#print axioms Mixing436.compressedSurvival
