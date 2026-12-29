import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R394. Algebra of the matched-pair certificate and the supporting-line
bound on arbitrary allocations. Operator and calculus steps are on paper. -/
namespace Pairs394

theorem averagePrice (cost finalCost drop entropyDeficit scaledGain idealEntropy
    sourceShift readerShift interaction logShift overlap ell : ℝ)
    (finalNonneg : 0 ≤ finalCost)
    (difference : cost - finalCost = drop - entropyDeficit)
    (energy : drop = scaledGain + readerShift + interaction)
    (expand : entropyDeficit = idealEntropy + sourceShift + overlap)
    (processing : overlap ≤ ell - logShift) :
    scaledGain - idealEntropy + (logShift + readerShift - sourceShift + interaction)
      - ell ≤ cost := by
  linarith

theorem detector (cost gain entropy delta ell n M p p₀ : ℝ)
    (hn : 0 < n)
    (linear : n*gain - n*entropy + delta - ell ≤ cost)
    (measurement : delta = n*(2*M*(p-p₀))) :
    gain - entropy + 2*M*(p-p₀) - ell/n ≤ cost/n := by
  rw [sub_le_iff_le_add, ← add_div, le_div_iff₀ hn]
  rw [measurement] at linear
  linarith

theorem exclusion (cost gain entropy ell M p p₀ gap : ℝ)
    (bound : gain - entropy + 2*M*(p-p₀) - ell ≤ cost)
    (cheap : cost ≤ gain - entropy - ell - gap) :
    gap ≤ 2*M*(p₀-p) := by
  linarith

theorem allocate {ι : Type} (s : Finset ι) (x y : ι → ℝ) (slope intercept limit : ℝ)
    (slopePos : 0 ≤ slope)
    (support : ∀ i ∈ s, y i ≤ slope * x i + intercept)
    (budget : ∑ i ∈ s, x i ≤ limit) :
    ∑ i ∈ s, y i ≤ slope * limit + s.card * intercept := by
  calc
    _ ≤ ∑ i ∈ s, (slope * x i + intercept) := Finset.sum_le_sum support
    _ = slope * (∑ i ∈ s, x i) + s.card * intercept := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum]
      simp
    _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left budget slopePos) le_rfl

theorem rounded (k n angle slope value b : ℝ)
    (hit : value = slope * angle)
    (hs : 0 ≤ slope)
    (below : k * angle ≤ n * b)
    (above : n * b ≤ (k+1) * angle) :
    n * (slope*b) - value ≤ k * value ∧ k * value ≤ n * (slope*b) := by
  rw [hit]
  constructor
  · linarith [mul_le_mul_of_nonneg_left above hs]
  · linarith [mul_le_mul_of_nonneg_left below hs]

theorem fixedSize (weight ideal atom product : ℝ)
    (hw : 0 < weight)
    (mixture : weight * ideal + atom = product)
    (remaining : 0 ≤ atom) :
    ideal ≤ product / weight := by
  rw [le_div_iff₀ hw]
  linarith

end Pairs394
#print axioms Pairs394.averagePrice
#print axioms Pairs394.detector
#print axioms Pairs394.exclusion
#print axioms Pairs394.allocate
#print axioms Pairs394.rounded
#print axioms Pairs394.fixedSize
