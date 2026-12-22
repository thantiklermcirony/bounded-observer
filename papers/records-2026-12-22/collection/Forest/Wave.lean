import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite sums with slowly varying response weights. The signed perturbations
can include the quadrature weights. None of these estimates assumes a law
for how a spectrum is produced.
-/

namespace Wave

open Finset

variable {ι κ : Type*}

/-- An arbitrary linear reading of a signal bounded pointwise by e. -/
theorem linear_bound (s : Finset ι) (a g : ι → ℝ) (e : ℝ)
    (h : ∀ i ∈ s, |a i| ≤ e) :
    |∑ i ∈ s, a i * g i| ≤ e * ∑ i ∈ s, |g i| := by
  rw [mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right (h i hi) (abs_nonneg _)

/-- Subtracting a common response leaves the signal unchanged. -/
theorem centre (s : Finset ι) (a g : ι → ℝ) (m : ℝ) (hz : ∑ i ∈ s, g i = 0) :
    (∑ i ∈ s, a i * g i) = ∑ i ∈ s, (a i - m) * g i := by
  simp_rw [sub_mul]
  rw [sum_sub_distrib, ← mul_sum, hz, mul_zero, sub_zero]

theorem one_block (s : Finset ι) (a g : ι → ℝ) (m e : ℝ)
    (hz : ∑ i ∈ s, g i = 0) (h : ∀ i ∈ s, |a i - m| ≤ e) :
    |∑ i ∈ s, a i * g i| ≤ e * ∑ i ∈ s, |g i| := by
  rw [centre s a g m hz]
  exact linear_bound s (fun i => a i - m) g e h

/-- Blocks can have different sizes, reference values and variations. -/
theorem blocks (t : Finset κ) (s : κ → Finset ι) (a g : κ → ι → ℝ) (m e : κ → ℝ)
    (hz : ∀ j ∈ t, ∑ i ∈ s j, g j i = 0)
    (h : ∀ j ∈ t, ∀ i ∈ s j, |a j i - m j| ≤ e j) :
    |∑ j ∈ t, ∑ i ∈ s j, a j i * g j i| ≤
      ∑ j ∈ t, e j * ∑ i ∈ s j, |g j i| :=
  (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j hj =>
    one_block (s j) (a j) (g j) (m j) (e j) (hz j hj) (h j hj))

theorem uniform_blocks (t : Finset κ) (s : κ → Finset ι) (a g : κ → ι → ℝ)
    (m : κ → ℝ) (e : ℝ) (hz : ∀ j ∈ t, ∑ i ∈ s j, g j i = 0)
    (h : ∀ j ∈ t, ∀ i ∈ s j, |a j i - m j| ≤ e) :
    |∑ j ∈ t, ∑ i ∈ s j, a j i * g j i| ≤
      e * ∑ j ∈ t, ∑ i ∈ s j, |g j i| := by
  rw [mul_sum]
  exact blocks t s a g m (fun _ => e) hz h

/-- Log power at three equally log-spaced frequencies. -/
noncomputable def shape (l m r : ℝ) : ℝ := m - (l + r) / 2

theorem shape_variation (l m r l' m' r' B : ℝ)
    (hl : |l' - l| ≤ B) (hm : |m' - m| ≤ B) (hr : |r' - r| ≤ B) :
    |shape l' m' r' - shape l m r| ≤ 2 * B := by
  rw [abs_le] at hl hm hr ⊢
  unfold shape
  constructor <;> linarith

/-- For a weighted average of shifted log triplets, a smoothness bound on
each input controls how far the average can move from the central triplet. -/
theorem shape_average (s : Finset ι) (w L M R : ι → ℝ) (l m r B : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hw1 : ∑ i ∈ s, w i = 1)
    (hl : ∀ i ∈ s, |L i - l| ≤ B) (hm : ∀ i ∈ s, |M i - m| ≤ B)
    (hr : ∀ i ∈ s, |R i - r| ≤ B) :
    |(∑ i ∈ s, shape (L i) (M i) (R i) * w i) - shape l m r| ≤ 2 * B := by
  have h := linear_bound s (fun i => shape (L i) (M i) (R i) - shape l m r)
    w (2 * B) (fun i hi => shape_variation _ _ _ _ _ _ _ (hl i hi) (hm i hi) (hr i hi))
  have hs : (∑ i ∈ s, |w i|) = 1 :=
    (sum_congr rfl fun i hi => abs_of_nonneg (hw i hi)).trans hw1
  simp_rw [sub_mul] at h
  rwa [sum_sub_distrib, ← mul_sum, hw1, hs, mul_one, mul_one] at h

/-- Equal and opposite relative changes at the middle frequency. -/
theorem pair_response (a b P u : ℝ) :
    (a * (P * (1 + u)) + b * (P * (1 - u))) / 2 - (a * P + b * P) / 2 =
      (a - b) * P * u / 2 := by ring

/-- With the same outer log powers the geometric average shifts even
when the two linear response weights agree. -/
theorem pair_shape (l P r u : ℝ) (hp : 0 < P) (hu : 0 < u) (hv : u < 1) :
    (shape l (Real.log (P * (1 + u))) r + shape l (Real.log (P * (1 - u))) r) / 2 =
      shape l (Real.log P) r + Real.log (1 - u^2) / 2 := by
  have ha : 1 + u ≠ 0 := by linarith
  have hb : 1 - u ≠ 0 := by linarith
  unfold shape
  rw [Real.log_mul hp.ne' ha, Real.log_mul hp.ne' hb,
      show 1 - u^2 = (1 + u) * (1 - u) by ring, Real.log_mul ha hb]
  ring

theorem pair_loss (u : ℝ) (hu : 0 < u) (hv : u < 1) :
    Real.log (1 - u^2) / 2 < 0 := by
  have ha : 0 < 1 - u^2 := by nlinarith
  have hb : 1 - u^2 < 1 := by nlinarith
  linarith [Real.log_neg ha hb]

/-- Every strictly negative prescribed log shift can be achieved with
strictly positive paired powers while preserving the arithmetic mean. -/
theorem prescribed_loss (l P r d : ℝ) (hp : 0 < P) (hd : d < 0) :
    ∃ x y : ℝ, 0 < x ∧ 0 < y ∧ (x + y) / 2 = P ∧
      (shape l (Real.log x) r + shape l (Real.log y) r) / 2 =
        shape l (Real.log P) r + d := by
  have h : Real.exp (2 * d) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  let u := Real.sqrt (1 - Real.exp (2 * d))
  have hu : 0 < u := Real.sqrt_pos_of_pos (by linarith)
  have hs : u^2 = 1 - Real.exp (2 * d) := Real.sq_sqrt (by linarith)
  have hv : u < 1 := by nlinarith [Real.exp_pos (2 * d)]
  refine ⟨P * (1 + u), P * (1 - u), mul_pos hp (by linarith),
    mul_pos hp (by linarith), by ring, ?_⟩
  rw [pair_shape l P r u hp hu hv, hs, sub_sub_cancel, Real.log_exp]
  ring

/-- A bound on unresolved relative variation puts a floor on this loss. -/
theorem variation_floor (u B : ℝ) (hu : |u| ≤ B) (hb : B < 1) :
    Real.log (1 - B^2) / 2 ≤ Real.log (1 - u^2) / 2 := by
  have hn : 0 ≤ B := (abs_nonneg u).trans hu
  have hp : 0 < 1 - B^2 := by nlinarith
  have hsq : u^2 ≤ B^2 := by
    rw [← sq_abs u]
    exact pow_le_pow_left₀ (abs_nonneg u) hu 2
  exact div_le_div_of_nonneg_right
    (Real.log_le_log hp (sub_le_sub_left hsq 1)) (by norm_num)

end Wave

#print axioms Wave.linear_bound
#print axioms Wave.centre
#print axioms Wave.one_block
#print axioms Wave.blocks
#print axioms Wave.uniform_blocks
#print axioms Wave.shape_variation
#print axioms Wave.shape_average
#print axioms Wave.pair_response
#print axioms Wave.pair_shape
#print axioms Wave.pair_loss
#print axioms Wave.prescribed_loss
#print axioms Wave.variation_floor
