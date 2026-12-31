import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside522.Angle

/-- The quadratic and linear contributions together cost at most 16/25
of the available budget. -/
theorem budget (S W v m C : ℝ) (hs : 0 ≤ S) (hw : W ≤ S) (hv : 0 ≤ v)
    (small : v ≤ W) (lo : 0 ≤ m) (hi : m ≤ 1/5)
    (estimate : C ≤ m^2*S + (1/5+2*m)*v) : C ≤ (16/25)*S := by
  have a := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ lo hi 2) hs
  have b := mul_le_mul_of_nonneg_right hi hv
  linarith only [estimate, a, b, small, hw]

theorem strict (S W v m C : ℝ) (hs : 0 < S) (hw : W ≤ S) (hv : 0 ≤ v)
    (small : v ≤ W) (lo : 0 ≤ m) (hi : m ≤ 1/5)
    (estimate : C ≤ m^2*S + (1/5+2*m)*v) : 4*C - 3*S < 0 := by
  have h := budget S W v m C hs.le hw hv small lo hi estimate
  linarith only [h, hs]

variable {ι : Type*} [Fintype ι] (u : ι → ℝ) (m : ℝ)
    (mean : ∑ i, u i = m * (Fintype.card ι : ℝ))

include mean

/-- Exact decomposition of the cubic moment around the observed mean. -/
theorem cubic :
    ∑ i, (u i)^3 = m^2 * (∑ i, u i) + ∑ i, (u i-m)^2 * (u i+2*m) := by
  have expand (i : ι) : (u i-m)^2 * (u i+2*m) = (u i)^3 - 3*m^2*u i + 2*m^3 := by
    ring
  simp only [expand, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    mean, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  ring

theorem upper (bound : ∀ i, u i ≤ 1/5) :
    ∑ i, (u i)^3 ≤ m^2 * (∑ i, u i) + (1/5+2*m) * ∑ i, (u i-m)^2 := by
  rw [cubic u m mean, Finset.mul_sum (f := fun i => (u i-m)^2)]
  apply add_le_add_right
  apply Finset.sum_le_sum
  intro i _
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_right (add_le_add_left (bound i) _) (sq_nonneg _)

theorem finiteStrict (W : ℝ) (positive : 0 < ∑ i, u i) (hw : W ≤ ∑ i, u i)
    (variance : ∑ i, (u i-m)^2 ≤ W) (lo : 0 ≤ m) (hi : m ≤ 1/5)
    (bound : ∀ i, u i ≤ 1/5) : 4*(∑ i, (u i)^3) - 3*(∑ i, u i) < 0 := by
  exact strict _ W _ m _ positive hw (Finset.sum_nonneg (fun _ _ => sq_nonneg _))
    variance lo hi (upper u m mean bound)

omit mean in
theorem returnThreshold : ((4 : ℝ) + 10)/20 = 7/10 := by
  norm_num

end Inside522.Angle

#print axioms Inside522.Angle.budget
#print axioms Inside522.Angle.strict
#print axioms Inside522.Angle.cubic
#print axioms Inside522.Angle.upper
#print axioms Inside522.Angle.finiteStrict
#print axioms Inside522.Angle.returnThreshold
