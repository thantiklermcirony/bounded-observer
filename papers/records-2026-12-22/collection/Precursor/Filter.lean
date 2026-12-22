import Mathlib.Probability.Distributions.Gaussian.Multivariate
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open MeasureTheory ProbabilityTheory Finset
open scoped RealInnerProductSpace

/-!
A filter has one coefficient at each site for each of finitely many sources.
Sites have no assumed coordinate system. The covariance calculation only
uses the identity covariance of inputs. Gaussianity enters the law comparison.
-/

namespace LocalFilter

variable {X I J : Type*} [Fintype I] (K : X → I → ℝ)

noncomputable def gram (x y : X) : ℝ := ∑ i, K x i * K y i

theorem symmetric (x y : X) : gram K x y = gram K y x :=
  sum_congr rfl fun _ _ => mul_comm _ _

theorem covariance_of_white {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] [DecidableEq I] (ξ : I → Ω → ℝ)
    (hl : ∀ i, MemLp (ξ i) 2 μ)
    (hw : ∀ i j, cov[ξ i, ξ j; μ] = if i = j then 1 else 0) (x y : X) :
    cov[fun ω => ∑ i, K x i * ξ i ω, fun ω => ∑ i, K y i * ξ i ω; μ] = gram K x y := by
  rw [covariance_fun_sum_fun_sum (fun i => (hl i).const_mul (K x i))
    (fun i => (hl i).const_mul (K y i))]
  simp [covariance_const_mul_left, covariance_const_mul_right, hw, gram]
  exact sum_congr rfl fun _ _ => mul_comm _ _

/-- Pairwise independent square-integrable sources of unit variance give
the required covariance. Subtracting means is built into covariance. -/
theorem covariance_of_independent {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] (ξ : I → Ω → ℝ) (hl : ∀ i, MemLp (ξ i) 2 μ)
    (hv : ∀ i, Var[ξ i; μ] = 1) (hi : ∀ i j, i ≠ j → IndepFun (ξ i) (ξ j) μ)
    (x y : X) :
    cov[fun ω => ∑ i, K x i * ξ i ω, fun ω => ∑ i, K y i * ξ i ω; μ] = gram K x y := by
  classical
  refine covariance_of_white K ξ hl (fun i j => ?_) x y
  by_cases h : i = j
  · subst j
    rw [ite_eq_left rfl, covariance_self (hl i).aestronglyMeasurable.aemeasurable, hv]
  · rw [ite_eq_right h, (hi i j h).covariance_eq_zero (hl i) (hl j)]

theorem variance (x : X) : gram K x x = ∑ i, (K x i)^2 := by
  simp only [gram, sq]

theorem trace (s : Finset X) : ∑ x ∈ s, gram K x x = ∑ i, ∑ x ∈ s, (K x i)^2 := by
  simp_rw [variance]
  rw [sum_comm]

noncomputable def energy (s : Finset X) (a : X → ℝ) : ℝ :=
  ∑ x ∈ s, ∑ y ∈ s, a x * a y * gram K x y

theorem as_squares (s : Finset X) (a : X → ℝ) :
    energy K s a = ∑ i, (∑ x ∈ s, a x * K x i)^2 := by
  unfold energy gram
  simp_rw [mul_sum, sq, sum_mul_sum]
  rw [sum_comm (s := univ)]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun y _ => sum_congr rfl fun i _ => by ring

theorem nonnegative (s : Finset X) (a : X → ℝ) : 0 ≤ energy K s a := by
  rw [as_squares]
  exact sum_nonneg fun _ _ => sq_nonneg _

/-- A missing mode annihilates every column, including the constant mode
when a is identically one. -/
theorem missing_mode (s : Finset X) (a : X → ℝ) :
    energy K s a = 0 ↔ ∀ i, ∑ x ∈ s, a x * K x i = 0 := by
  rw [as_squares, sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)]
  simp

theorem missing_constant (s : Finset X) :
    energy K s (fun _ => 1) = 0 ↔ ∀ i, ∑ x ∈ s, K x i = 0 := by
  simp only [missing_mode, one_mul]

theorem annihilates (s : Finset X) (a : X → ℝ) (hz : energy K s a = 0) (x : X) :
    ∑ y ∈ s, a y * gram K x y = 0 := by
  simp only [gram, mul_sum]
  rw [sum_comm]
  refine sum_eq_zero fun i _ => ?_
  simp_rw [mul_left_comm (a _) (K x i)]
  rw [← mul_sum, (missing_mode K s a).mp hz i, mul_zero]

theorem compensation (s : Finset X) (hz : energy K s (fun _ => 1) = 0)
    (x : X) (hp : ∃ y ∈ s, 0 < gram K x y) :
    ∃ z ∈ s, gram K x z < 0 := by
  have h := annihilates K s _ hz x
  simp only [one_mul] at h
  by_contra! hn
  exact (sum_pos' hn hp).ne' h

section Locality

variable [PseudoMetricSpace X] (p : I → X) (r : ℝ)

def Local : Prop := ∀ x i, r < dist x (p i) → K x i = 0

theorem range_bound (hl : Local K p r) {x y : X} (hd : 2*r < dist x y) :
    gram K x y = 0 := by
  refine sum_eq_zero fun i _ => ?_
  by_cases h : r < dist x (p i)
  · rw [hl x i h, zero_mul]
  · have e : r < dist y (p i) := by
      have tr := dist_triangle x (p i) y
      rw [dist_comm (p i) y] at tr
      linarith
    rw [hl y i e, mul_zero]

theorem negative_shell (s : Finset X) (hl : Local K p r)
    (hz : energy K s (fun _ => 1) = 0)
    (x : X) (hp : ∃ y ∈ s, 0 < gram K x y) (d : ℝ)
    (core : ∀ y ∈ s, dist x y ≤ d → 0 ≤ gram K x y) :
    ∃ z ∈ s, d < dist x z ∧ dist x z ≤ 2*r ∧ gram K x z < 0 := by
  obtain ⟨z, hz', hn⟩ := compensation K s hz x hp
  exact ⟨z, hz', lt_of_not_ge (fun h => hn.not_ge (core z hz' h)),
    le_of_not_gt (fun h => hn.ne (range_bound K p r hl h)), hn⟩

/-- If a second missing mode is strictly decreasing with separation
on the sampled radii, a positive core forces both an outer negative and
a still farther positive entry, all within the range of the filter. -/
theorem two_changes (s : Finset X) (hl : Local K p r) (x : X)
    (hz : energy K s (fun _ => 1) = 0) (φ : ℝ → ℝ)
    (hf : energy K s (fun y => φ (dist x y)) = 0)
    (decr : ∀ y ∈ s, ∀ z ∈ s, dist x y < dist x z → φ (dist x z) < φ (dist x y))
    (hx : x ∈ s) (hv : 0 < gram K x x) (d : ℝ) (hd : 0 ≤ d)
    (core : ∀ y ∈ s, dist x y ≤ d → 0 ≤ gram K x y) :
    ∃ z ∈ s, ∃ u ∈ s, d < dist x z ∧ dist x z < dist x u ∧ dist x u ≤ 2*r ∧
      gram K x z < 0 ∧ 0 < gram K x u := by
  classical
  obtain ⟨y, hy, hneg⟩ := compensation K s hz x ⟨x, hx, hv⟩
  let n := s.filter (fun z => gram K x z < 0)
  obtain ⟨z, hzn, hmin⟩ := n.exists_min_image (dist x) ⟨y, mem_filter.mpr ⟨hy, hneg⟩⟩
  obtain ⟨hzz, hzn'⟩ := mem_filter.mp hzn
  have dz : d < dist x z := lt_of_not_ge fun h => hzn'.not_ge (core z hzz h)
  have dx : dist x x < dist x z := by
    rw [dist_self]
    exact hd.trans_lt dz
  have h0 := annihilates K s _ hz x
  simp only [one_mul] at h0
  have hsum : ∑ u ∈ s, (φ (dist x u) - φ (dist x z)) * gram K x u = 0 := by
    simp_rw [sub_mul]
    rw [sum_sub_distrib, ← mul_sum, h0, mul_zero, sub_zero]
    exact annihilates K s _ hf x
  by_contra! h
  refine (sum_pos' (fun u hu => ?_) ⟨x, hx, mul_pos (sub_pos.mpr
    (decr x hx z hzz dx)) hv⟩).ne' hsum
  rcases lt_trichotomy (dist x u) (dist x z) with hlt | heq | hgt
  · have hu' : 0 ≤ gram K x u :=
      le_of_not_gt fun h' => hlt.not_ge (hmin u (mem_filter.mpr ⟨hu, h'⟩))
    exact mul_nonneg (sub_nonneg.mpr (decr u hu z hzz hlt).le) hu'
  · rw [heq, sub_self, zero_mul]
  · apply mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr (decr z hzz u hu hgt).le)
    by_cases hr : dist x u ≤ 2*r
    · exact h z hzz u hu dz hgt hr hzn'
    · exact (range_bound K p r hl (lt_of_not_ge hr)).le

end Locality

section Gaussian

variable {D : Type*} [Fintype D] {μ ν : Measure (EuclideanSpace ℝ D)}
    [IsGaussian μ] [IsGaussian ν]

/-- Agreement of every coordinate covariance fixes a Gaussian law
once the means are fixed. -/
theorem gaussian_ext
    (hm : (∫ x, id x ∂μ) = ∫ x, id x ∂ν)
    (hc : ∀ i j, cov[fun x => x i, fun x => x j; μ] =
      cov[fun x => x i, fun x => x j; ν]) : μ = ν := by
  let b := EuclideanSpace.basisFun D ℝ
  have he (i j : D) : covarianceBilin μ (b i) (b j) = covarianceBilin ν (b i) (b j) := by
    rw [covarianceBilin_apply_eq_cov IsGaussian.memLp_two_id,
      covarianceBilin_apply_eq_cov IsGaussian.memLp_two_id]
    have h (k : D) : (fun x => ⟪b k, x⟫) = (fun x : EuclideanSpace ℝ D => x k) := by
      classical
      ext x
      simp [b, PiLp.inner_apply]
    rw [h, h, hc]
  have he' (i : D) : covarianceBilin μ (b i) = covarianceBilin ν (b i) := by
    refine ContinuousLinearMap.ext fun y => ?_
    rw [← b.sum_repr y]
    simp only [map_sum, map_smul, he]
  refine IsGaussian.ext hm (ContinuousLinearMap.ext fun x => ?_)
  rw [← b.sum_repr x]
  simp only [map_sum, map_smul, he']

variable [DecidableEq I] (F : D → I → ℝ)

noncomputable def filterMap : EuclideanSpace ℝ I →L[ℝ] EuclideanSpace ℝ D :=
  (Matrix.toEuclideanLin (Matrix.of F)).toContinuousLinearMap

theorem filter_eval (x : EuclideanSpace ℝ I) (d : D) :
    filterMap F x d = ∑ i, F d i * x i := by
  rfl

noncomputable def record : Measure (EuclideanSpace ℝ D) :=
  (stdGaussian (EuclideanSpace ℝ I)).map (filterMap F)

theorem record_mean : (∫ x, id x ∂(record F)) = 0 := by
  rw [record, integral_map (filterMap F).continuous.aemeasurable (by fun_prop)]
  simp only [id_eq]
  rw [(filterMap F).integral_comp_id_comm IsGaussian.integrable_id]
  simp

theorem record_cov (d e : D) :
    cov[fun x => x d, fun x => x e; record F] = gram F d e := by
  rw [record, covariance_map (by fun_prop) (by fun_prop) (filterMap F).continuous.aemeasurable]
  simp only [Function.comp_def, filter_eval]
  apply covariance_of_white F (fun i (x : EuclideanSpace ℝ I) => x i)
  · intro i
    exact (IsGaussian.memLp_two_id (μ := stdGaussian (EuclideanSpace ℝ I))).continuousLinearMap_comp
      (𝕜 := ℝ) (EuclideanSpace.proj (𝕜 := ℝ) i)
  · intro i j
    rw [← multivariateGaussian_zero_one, covariance_eval_multivariateGaussian]
    · exact Matrix.one_apply
    · exact Matrix.PosSemidef.one

theorem same_law [Fintype J] [DecidableEq J] (G : D → J → ℝ)
    (h : ∀ x y, gram F x y = gram G x y) : record F = record G := by
  have : IsGaussian (record F) := by unfold record; infer_instance
  have : IsGaussian (record G) := by unfold record; infer_instance
  refine gaussian_ext ((record_mean F).trans (record_mean G).symm) (fun i j => ?_)
  rw [record_cov, record_cov, h]

/-- Complete finite observation laws distinguish exactly the accessible
Gram matrices within this class of Gaussian linear filters. -/
theorem same_law_iff [Fintype J] [DecidableEq J] (G : D → J → ℝ) :
    record F = record G ↔ ∀ x y, gram F x y = gram G x y := by
  refine ⟨fun h x y => ?_, same_law F G⟩
  rw [← record_cov, ← record_cov, h]

theorem invisible_to_postprocessing [Fintype J] [DecidableEq J] (G : D → J → ℝ)
    (h : ∀ x y, gram F x y = gram G x y) {S : Type*} [MeasurableSpace S]
    (observe : EuclideanSpace ℝ D → S) (hm : Measurable observe)
    (event : Set S) (he : MeasurableSet event) :
    record F (observe ⁻¹' event) = record G (observe ⁻¹' event) := by
  rw [← Measure.map_apply hm he, ← Measure.map_apply hm he, same_law F G h]

end Gaussian

end LocalFilter

#print axioms LocalFilter.symmetric
#print axioms LocalFilter.covariance_of_white
#print axioms LocalFilter.covariance_of_independent
#print axioms LocalFilter.variance
#print axioms LocalFilter.trace
#print axioms LocalFilter.as_squares
#print axioms LocalFilter.nonnegative
#print axioms LocalFilter.missing_mode
#print axioms LocalFilter.missing_constant
#print axioms LocalFilter.annihilates
#print axioms LocalFilter.compensation
#print axioms LocalFilter.range_bound
#print axioms LocalFilter.negative_shell
#print axioms LocalFilter.two_changes
#print axioms LocalFilter.gaussian_ext
#print axioms LocalFilter.filter_eval
#print axioms LocalFilter.record_mean
#print axioms LocalFilter.record_cov
#print axioms LocalFilter.same_law
#print axioms LocalFilter.same_law_iff
#print axioms LocalFilter.invisible_to_postprocessing
