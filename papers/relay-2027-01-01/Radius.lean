import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module

namespace Inside517.Radius

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Test the affine map on the physical unit direction of each nonzero input,
then scale the resulting inequality back to the input's length. -/
theorem radialImage (S : Set V) (L : V →ₗ[ℝ] V) (b : V)
    (ball : ∀ x ∈ S, ‖x‖ ≤ 1)
    (radial : ∀ x ∈ S, x ≠ 0 → ‖x‖⁻¹ • x ∈ S)
    (maps : ∀ x ∈ S, L x + b ∈ S)
    (w : V) (hw : w ∈ S) :
    ‖L w + ‖w‖ • b‖ ≤ ‖w‖ := by
  by_cases eq : w = 0
  · simp [eq]
  have bound := ball _ (maps _ (radial _ hw eq))
  have rewrite : ‖w‖ • (L (‖w‖⁻¹ • w) + b) = L w + ‖w‖ • b := by
    rw [smul_add, map_smul, smul_smul, mul_inv_cancel₀ (norm_ne_zero_iff.mpr eq), one_smul]
  rw [← rewrite, norm_smul, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _)]
  exact mul_le_of_le_one_right (norm_nonneg _) bound

/-- The two centered endpoints are almost half-unit inputs. -/
theorem twiceImage (z w b : V) (h : ℝ) (hb : ‖b‖ ≤ 1)
    (image : ‖z + ‖w‖ • b‖ ≤ ‖w‖) (near : |‖w‖ - 1/2| ≤ 3*h/4) :
    ‖(2 : ℝ) • z + b‖ ≤ 1 + 3*h := by
  have shift : (2 : ℝ) • z + b =
      (2 : ℝ) • (z + ‖w‖ • b) + (-2 * (‖w‖ - 1/2)) • b := by module
  rw [shift]
  refine (norm_add_le _ _).trans ?_
  rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, abs_mul, abs_neg,
    abs_of_pos (by norm_num : (0:ℝ) < 2)]
  have scale := mul_le_of_le_one_right
    (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) (abs_nonneg (‖w‖ - 1/2))) hb
  linarith only [image, near, (abs_le.mp near).2, scale]

/-- A nearly saturated diameter confines the common displacement.
The cutoff 1/16 gives 7 + 9h ≤ 121/16 and h ≤ sqrt(h)/4. -/
theorem midRadius (m d : V) (h : ℝ) (lo : 0 ≤ h) (hi : h ≤ 1/16)
    (plus : ‖m + d‖ ≤ 1 + 3*h) (minus : ‖m - d‖ ≤ 1 + 3*h)
    (length : 1 - h ≤ ‖d‖ ^ 2) :
    ‖m‖ + h ≤ 3 * Real.sqrt h := by
  have p := pow_le_pow_left₀ (norm_nonneg _) plus 2
  have q := pow_le_pow_left₀ (norm_nonneg _) minus 2
  rw [norm_add_sq_real] at p
  rw [norm_sub_sq_real] at q
  have small := mul_le_mul_of_nonneg_left hi lo
  have root := Real.sqrt_nonneg h
  have rootSq := Real.sq_sqrt lo
  have upper : ‖m‖ ≤ (11/4) * Real.sqrt h := by
    apply (sq_le_sq₀ (norm_nonneg _) (mul_nonneg (by norm_num) root)).mp
    nlinarith only [p, q, length, small, rootSq]
  have tail : h ≤ (1/4) * Real.sqrt h := by
    apply (sq_le_sq₀ lo (mul_nonneg (by norm_num) root)).mp
    nlinarith only [small, rootSq]
  linarith only [upper, tail]

/-- A radially closed subset of the ball suffices. Convexity and continuity
of the affine action are not required for the estimate. -/
theorem affineRadius (S : Set V) (L : V →ₗ[ℝ] V) (b : V)
    (zero : (0 : V) ∈ S) (ball : ∀ x ∈ S, ‖x‖ ≤ 1)
    (radial : ∀ x ∈ S, x ≠ 0 → ‖x‖⁻¹ • x ∈ S)
    (maps : ∀ x ∈ S, L x + b ∈ S)
    (c d : V) (h : ℝ) (lo : 0 ≤ h) (hi : h ≤ 1/16)
    (hc : c ∈ S) (hp : c + (1/2 : ℝ) • d ∈ S) (hm : c - (1/2 : ℝ) • d ∈ S)
    (center : ‖c‖ ≤ h/3)
    (nearP : |‖c + (1/2 : ℝ) • d‖ - 1/2| ≤ 3*h/4)
    (nearM : |‖c - (1/2 : ℝ) • d‖ - 1/2| ≤ 3*h/4)
    (length : 1 - h ≤ ‖L d‖ ^ 2) :
    ‖L c + b - c‖ ≤ 3 * Real.sqrt h := by
  have hb : ‖b‖ ≤ 1 := by simpa using ball _ (maps _ zero)
  have source := radialImage S L b ball radial maps
  have sc : ‖L c‖ ≤ 2 * ‖c‖ := by
    have aux := norm_sub_le (L c + ‖c‖ • b) (‖c‖ • b)
    rw [add_sub_cancel_right, norm_smul, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _)] at aux
    linarith only [aux, source c hc, mul_le_of_le_one_right (norm_nonneg c) hb]
  let m := b + (2 : ℝ) • L c
  have plus : ‖m + L d‖ ≤ 1 + 3 * h := by
    have test := twiceImage _ _ b h hb (source _ hp) nearP
    rw [map_add, map_smul] at test
    rw [show m + L d = (2 : ℝ) • (L c + (1/2 : ℝ) • L d) + b by unfold m; module]
    exact test
  have minus : ‖m - L d‖ ≤ 1 + 3 * h := by
    have test := twiceImage _ _ b h hb (source _ hm) nearM
    rw [map_sub, map_smul] at test
    rw [show m - L d = (2 : ℝ) • (L c - (1/2 : ℝ) • L d) + b by unfold m; module]
    exact test
  rw [show L c + b - c = m - (L c + c) by unfold m; module]
  refine (norm_sub_le _ _).trans ?_
  linarith only [midRadius m (L d) h lo hi plus minus length, norm_add_le (L c) c, sc, center]

end Inside517.Radius

#print axioms Inside517.Radius.radialImage
#print axioms Inside517.Radius.twiceImage
#print axioms Inside517.Radius.midRadius
#print axioms Inside517.Radius.affineRadius
