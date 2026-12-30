import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

namespace Entropy439

open Finset Real

-- Natural logarithms throughout. Zero probability contributes zero.
theorem scalar (x a : ℝ) (hx : 0 ≤ x) (cap : x ≤ exp (-a)) :
    a * x ≤ -(x * log x) := by
  rcases hx.eq_or_lt with hz | hp
  · simp [← hz]
  · rw [mul_comm, ← mul_neg]
    apply mul_le_mul_of_nonneg_left _ hx
    simpa only [neg_neg] using neg_le_neg ((log_le_iff_le_exp hp).mpr cap)

variable {ι : Type*} (p : ι → ℝ)

theorem cappedSum (s : Finset ι) (a : ℝ) (hp : ∀ i, 0 ≤ p i)
    (cap : ∀ i ∈ s, p i ≤ exp (-a)) :
    a * (∑ i ∈ s, p i) ≤ -(∑ i ∈ s, p i * log (p i)) := by
  rw [mul_sum, ← sum_neg_distrib]
  exact sum_le_sum fun i hi => scalar _ _ (hp i) (cap i hi)

variable [Fintype ι] (H : Finset ι) (a : ℝ)
    (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)

include hp total

-- The designated part may carry a second, weaker cap.
theorem split (b : ℝ) (light : ∀ i ∉ H, p i ≤ exp (-a))
    (heavy : ∀ i ∈ H, p i ≤ exp (-b)) :
    a * (1 - ∑ i ∈ H, p i) + b * (∑ i ∈ H, p i) ≤ -(∑ i, p i * log (p i)) := by
  classical
  have outside := cappedSum p (univ \ H) a hp
    (fun i hi => light i (mem_sdiff.mp hi).2)
  have hm : ∑ i ∈ univ \ H, p i = 1 - ∑ i ∈ H, p i := by
    rw [eq_sub_iff_add_eq, sum_sdiff (subset_univ H), total]
  rw [hm] at outside
  have h := add_le_add outside (cappedSum p H b hp heavy)
  rwa [← neg_add, sum_sdiff (subset_univ H)] at h

theorem entropy (light : ∀ i ∉ H, p i ≤ exp (-a)) :
    a * (1 - ∑ i ∈ H, p i) ≤ -(∑ i, p i * log (p i)) := by
  have cap (i : ι) (_ : i ∈ H) : p i ≤ exp (-(0 : ℝ)) := by
    rw [neg_zero, exp_zero, ← total]
    exact single_le_sum (fun j _ => hp j) (mem_univ i)
  simpa only [zero_mul, add_zero] using split p H a hp total 0 light cap

-- Charging the lumped heavy mass m also recovers the contribution -m log m.
theorem lumped (light : ∀ i ∉ H, p i ≤ exp (-a)) :
    a * (1 - ∑ i ∈ H, p i) - (∑ i ∈ H, p i) * log (∑ i ∈ H, p i) ≤
      -(∑ i, p i * log (p i)) := by
  have cap (i : ι) (hi : i ∈ H) :
      p i ≤ exp (-(-log (∑ j ∈ H, p j))) := by
    rw [neg_neg]
    exact (single_le_sum (fun j _ => hp j) hi).trans (le_exp_log _)
  simpa only [sub_eq_add_neg, neg_mul, mul_comm (log _)] using
    split p H a hp total _ light cap

theorem projection (ε c : ℝ) (ha : 0 ≤ a) (light : ∀ i ∉ H, p i ≤ exp (-a))
    (test : ∑ i ∈ H, p i ≤ ε + c) :
    a * (1 - ε - c) ≤ -(∑ i, p i * log (p i)) := by
  refine le_trans (mul_le_mul_of_nonneg_left ?_ ha) (entropy p H a hp total light)
  rw [sub_sub]
  exact sub_le_sub_left test _

-- If the upper bound u on heavy mass is at least the cutoff,
-- one can retain the extra term directly in the test.
theorem projectionPlus (u : ℝ) (hu : exp (-a) ≤ u)
    (light : ∀ i ∉ H, p i ≤ exp (-a)) (test : ∑ i ∈ H, p i ≤ u) :
    a * (1 - u) - u * log u ≤ -(∑ i, p i * log (p i)) := by
  have cap (i : ι) (hi : i ∈ H) : p i ≤ exp (-(-log u)) := by
    rw [neg_neg]
    exact ((single_le_sum (fun j _ => hp j) hi).trans test).trans (le_exp_log _)
  have hlog := (le_log_iff_exp_le ((exp_pos _).trans_le hu)).mpr hu
  refine le_trans ?_ (split p H a hp total _ light cap)
  linarith only [mul_nonneg (neg_le_iff_add_nonneg'.mp hlog) (sub_nonneg.mpr test)]

noncomputable def large (p : ι → ℝ) (a : ℝ) : Finset ι :=
  univ.filter (fun i => exp (-a) < p i)

-- A strict threshold gives a strict count, including the empty subset.
theorem count : ((large p a).card : ℝ) * exp (-a) < 1 := by
  rcases (large p a).eq_empty_or_nonempty with hempty | hne
  · simp [hempty]
  calc
    _ = ∑ _i ∈ large p a, exp (-a) := by rw [sum_const, nsmul_eq_mul]
    _ < ∑ i ∈ large p a, p i := sum_lt_sum_of_nonempty hne
      (fun _ hi => (mem_filter.mp hi).2)
    _ ≤ ∑ i, p i := sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun i _ _ => hp i)
    _ = 1 := total

theorem thresholdTest (ε c : ℝ) (ha : 0 ≤ a)
    (test : ∑ i ∈ large p a, p i ≤ ε + c) :
    a * (1 - ε - c) ≤ -(∑ i, p i * log (p i)) := by
  refine projection p (large p a) a hp total ε c ha ?_ test
  exact fun i hi => le_of_not_gt (fun h => hi (mem_filter.mpr ⟨mem_univ i,h⟩))

end Entropy439

#print axioms Entropy439.scalar
#print axioms Entropy439.cappedSum
#print axioms Entropy439.split
#print axioms Entropy439.entropy
#print axioms Entropy439.lumped
#print axioms Entropy439.projection
#print axioms Entropy439.projectionPlus
#print axioms Entropy439.count
#print axioms Entropy439.thresholdTest
