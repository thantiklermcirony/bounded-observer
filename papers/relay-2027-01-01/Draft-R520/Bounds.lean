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

namespace Inside520.Bounds

/-- For a positive x, insert log x in the second slot and supply its
tangent bound. Only this scalar consequence of the logarithm is used. -/
theorem tangent (x logx : ℝ) (upper : logx ≤ x-1) :
    (x-1)^2 ≤ x^2 - 1 - 2*logx := by
  linarith

/-- A nonnegative unused budget bounds the amplitude as well as any
smaller quadratic cost. -/
theorem budget (z b k d D : ℝ) (hz : 0 ≤ z) (hk : 0 ≤ k)
    (unit : 1 ≤ D) (cost : d ≤ D) (total : z + D*b^2 ≤ k^2) :
    z + d*b^2 ≤ k^2 ∧ b ≤ k := by
  have lower := mul_le_mul_of_nonneg_right unit (sq_nonneg b)
  refine ⟨(add_le_add_right (mul_le_mul_of_nonneg_right cost (sq_nonneg b)) z).trans total, ?_⟩
  have sq : b^2 ≤ k^2 := by linarith only [lower, hz, total]
  exact (le_abs_self b).trans ((sq_le_sq₀ (abs_nonneg b) hk).mp (by rw [sq_abs]; exact sq))

theorem budgetFour (z b k : ℝ) (hz : 0 ≤ z) (hk : 0 ≤ k)
    (total : z + 20*b^2 ≤ k^2) : z + 4*b^2 ≤ k^2 ∧ b ≤ k := by
  exact budget z b k 4 20 hz hk (by norm_num) (by norm_num) total

/-- Propagate the two individual quadratic budgets through the weighted
error estimate. The signs of h, c and q are unnecessary. -/
theorem weighted (h c q k : ℝ) (hk : 0 ≤ k)
    (hc : 20*c ≤ k^2) (hq : 20*q ≤ k^2)
    (bound : h^2/120 ≤ (3/2+k)*c + 3*k*q) :
    h^2 ≤ (9+24*k)*k^2 := by
  have first := mul_le_mul_of_nonneg_left hc (show 0 ≤ 3/2+k by linarith)
  have second := mul_le_mul_of_nonneg_left hq (show 0 ≤ 3*k by linarith)
  linarith only [bound, first, second]

/-- The squared estimates initially control only the absolute value of a.
The triple return rules out its nonpositive branch. -/
theorem sign (a p h r s e : ℝ) (hp : 0 ≤ p)
    (angle : (1-a^2)*30 ≤ 9*h^2) (lower : p^2 ≤ 1-3*h^2/10)
    (reversal : a ≤ 0 → 2 ≤ r+3*s) (small : r+3*e < 2)
    (hs : 0 ≤ s) (he : 0 ≤ e) (sqS : s^2 = 2*(1+a)) (sqE : e^2 = 2*(1-p)) :
    p ≤ a := by
  have sq : p^2 ≤ a^2 := by linarith only [angle, lower]
  rcases le_total 0 a with ha | ha
  · exact (sq_le_sq₀ hp ha).mp sq
  · have neg : p ≤ -a := (sq_le_sq₀ hp (neg_nonneg.mpr ha)).mp (by rw [neg_sq]; exact sq)
    have se : s ≤ e := (sq_le_sq₀ hs he).mp (by linarith only [sqS, sqE, neg])
    linarith only [reversal ha, small, se]

/-- Convert the cubic deficit to a displacement bound. Nonnegative d
suffices, and no separate upper bound on the eigenvalue is required. -/
theorem cubic (d lam l v u : ℝ) (hd : 0 ≤ d) (deficit : d^3-l ≤ lam*d^2)
    (square : v^2 = 2*d*(d-lam)) (hu : 0 ≤ u) (distance : u ≤ 2*v) :
    d*u^2 ≤ 8*l := by
  have h := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hu distance 2) hd
  rw [mul_pow, square] at h
  linarith only [h, deficit]

/-- The strict squared comparison and the linear cap determine the sign. -/
theorem negative (m n ν : ℝ) (gap : m^2 < n^2) (value : n = 2*ν-1)
    (cap : 2*ν ≤ 1+m) : n < 0 := by
  by_contra! hn
  have nm : n ≤ m := by linarith only [value, cap]
  exact (not_le_of_gt gap) (pow_le_pow_left₀ hn nm 2)

end Inside520.Bounds

#print axioms Inside520.Bounds.tangent
#print axioms Inside520.Bounds.budget
#print axioms Inside520.Bounds.budgetFour
#print axioms Inside520.Bounds.weighted
#print axioms Inside520.Bounds.sign
#print axioms Inside520.Bounds.cubic
#print axioms Inside520.Bounds.negative
