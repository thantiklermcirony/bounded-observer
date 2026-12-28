import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Conditional scalar proof of the sharp occupancy cost in Sector.md.
eps is the relative expectation error. alpha is minority-sector mass.
t is the nuclear norm of the negatively oriented corrected transfer.
w denotes the squared sum of square roots of observed singular values. -/
namespace Sector358

theorem trace_limit {t alpha : ℝ} (bell : -alpha/2 ≤ (1-t)/4) :
    t ≤ 1+2*alpha := by linarith

theorem forced_weight {w eps t alpha : ℝ}
    (corner : 9*(1-eps) ≤ w) (volume : w ≤ 3*t)
    (bell : -alpha/2 ≤ (1-t)/4) :
    1-3*eps/2 ≤ alpha := by linarith

theorem no_minority {w eps t : ℝ}
    (corner : 9*(1-eps) ≤ w) (volume : w ≤ 3*t)
    (bell : 0 ≤ (1-t)/4) :
    2/3 ≤ eps := by linarith

theorem perfect {w t alpha : ℝ} (up : alpha ≤ 1)
    (corner : 9 ≤ w) (volume : w ≤ 3*t) (bell : -alpha/2 ≤ (1-t)/4) :
    alpha = 1 := by linarith

theorem loss_threshold {q delta a : ℝ} (hh : (3*q-1)/2 ≤ a) :
    q ≤ (1-a)/3+a ∧ q ≤ 1-(2/3)*min delta (1-a) := by
  constructor
  · linarith
  · rcases le_total delta (1-a) with h|h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith

theorem inverted_mix (a : ℝ) :
    (1-a)/3+a = (1+2*a)/3 := by ring

theorem ordinary_mix (a : ℝ) :
    (1-a)+a/3 = 1-2*a/3 := by ring

theorem min_visibility {q d : ℝ} (hq : 0 ≤ q) (hd : 0 ≤ d)
    (top : q ≤ d) (nz : 0 < d) : 0 ≤ q/d ∧ q/d ≤ 1 := by
  exact ⟨div_nonneg hq hd,(div_le_iff₀ nz).mpr (by simpa using top)⟩

theorem entropy_comparison {a L : ℝ} (ha : 1/2 ≤ a) (hl : 0 ≤ L) :
    0 ≤ (2*a-1)*L := mul_nonneg (by linarith) hl

theorem finite_projection {k d alpha : ℝ} (weight : alpha ≤ k*d) (small : k*d < 1) : alpha < 1 :=
  weight.trans_lt small

end Sector358

#print axioms Sector358.trace_limit
#print axioms Sector358.forced_weight
#print axioms Sector358.no_minority
#print axioms Sector358.perfect
#print axioms Sector358.loss_threshold
#print axioms Sector358.inverted_mix
#print axioms Sector358.ordinary_mix
#print axioms Sector358.min_visibility
#print axioms Sector358.entropy_comparison
#print axioms Sector358.finite_projection
