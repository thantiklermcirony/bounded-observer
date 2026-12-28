import Mathlib

/-! Scalar optimization for simultaneous readers after reduction to the
distribution of the count of good sectors. No independence assumption on
the output. The reference count law is determined by ranks. -/
namespace Batch359

theorem mul_bound (x s K : ℝ) (lo : 1 ≤ s) (hi : s ≤ K) :
    x*s ≤ x+(K-1)*max x 0 := by
  rcases le_total 0 x with e | e
  · rw [max_eq_left e]
    nlinarith
  · rw [max_eq_right e]
    nlinarith

theorem optimal (x K : ℝ) :
    x*(if 0 < x then K else 1) = x+(K-1)*max x 0 := by
  split
  · rename_i h
    rw [max_eq_left h.le]
    ring
  · rename_i h
    rw [max_eq_right (le_of_not_gt h)]
    ring

theorem need {ι : Type*} (u : Finset ι) (p x s : ι → ℝ) (K L : ℝ)
    (nonneg : ∀ i ∈ u, 0 ≤ p i) (lo : ∀ i ∈ u, 1 ≤ s i)
    (hi : ∀ i ∈ u, s i ≤ K)
    (gap : ∑ i ∈ u, p i*x i = -L)
    (pass : 0 ≤ ∑ i ∈ u, p i*(x i*s i)) :
    L ≤ (K-1)*(∑ i ∈ u, p i * max (x i) 0) := by
  have h : (∑ i ∈ u, p i*(x i*s i)) ≤
      ∑ i ∈ u, (p i*x i+(K-1)*(p i * max (x i) 0)) := by
    refine Finset.sum_le_sum ?_
    intro i hi'
    have h := mul_le_mul_of_nonneg_left (mul_bound (x i) _ _ (lo i hi') (hi i hi')) (nonneg i hi')
    linear_combination h
  rw [Finset.sum_add_distrib, gap, ← Finset.mul_sum] at h
  linarith

theorem attain {ι : Type*} (u : Finset ι) (p x : ι → ℝ) (K L : ℝ)
    (gap : ∑ i ∈ u, p i*x i = -L)
    (tight : L = (K-1)*(∑ i ∈ u, p i * max (x i) 0)) :
    (∑ i ∈ u, p i*(x i*(if 0 < x i then K else 1))) = 0 := by
  have h : (∑ i ∈ u, p i*(x i*(if 0 < x i then K else 1))) =
      ∑ i ∈ u, (p i*x i+(K-1)*(p i * max (x i) 0)) := by
    refine Finset.sum_congr rfl ?_
    intro i _
    rw [optimal]
    ring
  rw [h, Finset.sum_add_distrib, gap, ← Finset.mul_sum]
  linarith

theorem pair_covariance {K h s t : ℝ} (ratio : 9*h ≤ K*(1-s-t+h))
    (hs : 3/4 ≤ s) (ht : 3/4 ≤ t) (cap : t ≤ 1) (pos : 9 < K) :
    81-K ≤ 16*(K-9)*(h-s*t) := by
  have h₁ : 0 ≤ K-(K-9)*t := by nlinarith
  have h₂ : 0 ≤ K-(K-9)*(3/4) := by linarith
  have a := mul_nonneg (sub_nonneg.mpr hs) h₁
  have b := mul_nonneg (sub_nonneg.mpr ht) h₂
  linarith

theorem independent {K h s t : ℝ} (ratio : 9*h ≤ K*(1-s-t+h))
    (hs : 3/4 ≤ s) (ht : 3/4 ≤ t) (cap : t ≤ 1) (pos : 9 < K)
    (factor : h=s*t) : 81 ≤ K := by
  have a := pair_covariance ratio hs ht cap pos
  rw [factor] at a
  linarith

theorem ratio_above {K h s t : ℝ} (ratio : 9*h ≤ K*(1-s-t+h))
    (hs : 3/4 ≤ s) (ht : 3/4 ≤ t) (nonneg : 0 ≤ 1-s-t+h) : 9 < K := by
  by_contra! he
  nlinarith

theorem width_floor {K h s t : ℝ} (hs : 3/4 ≤ s) (ht : 3/4 ≤ t)
    (r₁ : 9*h ≤ K*(1-s-t+h)) (r₂ : 3*h ≤ K*(s-h))
    (pos : 0 ≤ K) (hpos : 0 < h) : 33 ≤ K := by
  by_contra! bad
  have aux : 9*h ≤ K*(h-1/2) := by nlinarith
  have hh : 12*h ≤ K/4 := by nlinarith
  have a : 11/16 ≤ h := by nlinarith [mul_nonneg (sub_nonneg.mpr bad.le) (show 0 ≤ h-1/2 by by_contra! q; nlinarith)]
  linarith

end Batch359

#print axioms Batch359.mul_bound
#print axioms Batch359.optimal
#print axioms Batch359.need
#print axioms Batch359.attain
#print axioms Batch359.pair_covariance
#print axioms Batch359.independent
#print axioms Batch359.ratio_above
#print axioms Batch359.width_floor
