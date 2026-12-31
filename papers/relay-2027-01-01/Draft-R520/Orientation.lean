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

namespace Inside520.Orientation

open scoped InnerProductSpace

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Three aggregate error budgets suffice. Here s is the sum of the
three translated projections. No group structure is needed for the bound. -/
theorem approximate (z p s : V) (a b c : ℝ)
    (projection : ⟪z, p⟫_ℝ ≤ ‖p‖^2 + a)
    (readout : 3 * ‖p‖^2 ≤ ⟪z, s⟫_ℝ + b)
    (size : ‖s‖^2 ≤ 6 * ‖p‖^2 + c) :
    ‖z‖^2 ≤ 3 * ‖z-p‖^2 + 6*a + 2*b + c/2 := by
  have h := sq_nonneg ‖z + z - s‖
  rw [norm_sub_sq_real, norm_add_sq_real, real_inner_self_eq_norm_sq,
    inner_add_left] at h
  rw [norm_sub_sq_real]
  linarith only [h, projection, readout, size]

/-- Three equal-length translates with pairwise inner products at most
half the squared length have a bounded sum. -/
theorem sizeOfSum (p q r : V) (qp : ‖q‖ = ‖p‖) (rp : ‖r‖ = ‖p‖)
    (pq : ⟪p, q⟫_ℝ ≤ ‖p‖^2/2) (pr : ⟪p, r⟫_ℝ ≤ ‖p‖^2/2)
    (qr : ⟪q, r⟫_ℝ ≤ ‖p‖^2/2) : ‖p+q+r‖^2 ≤ 6 * ‖p‖^2 := by
  rw [norm_add_sq_real, norm_add_sq_real, inner_add_left, qp, rp]
  linarith only [pq, pr, qr]

/-- Exact cyclic readings force at least one third of the squared norm
to remain outside the projection. -/
theorem orientation (z p q r : V)
    (zp : ⟪z, p⟫_ℝ = ‖p‖^2) (zq : ⟪z, q⟫_ℝ = ‖p‖^2) (zr : ⟪z, r⟫_ℝ = ‖p‖^2)
    (qp : ‖q‖ = ‖p‖) (rp : ‖r‖ = ‖p‖)
    (pq : ⟪p, q⟫_ℝ ≤ ‖p‖^2/2) (pr : ⟪p, r⟫_ℝ ≤ ‖p‖^2/2)
    (qr : ⟪q, r⟫_ℝ ≤ ‖p‖^2/2) : ‖z‖^2 ≤ 3 * ‖z-p‖^2 := by
  have readout : 3 * ‖p‖^2 ≤ ⟪z, p+q+r⟫_ℝ + 0 := by
    rw [inner_add_right, inner_add_right, zp, zq, zr]
    linarith
  have h := approximate z p (p+q+r) 0 0 0 (by rw [zp, add_zero]) readout
    (by rw [add_zero]; exact sizeOfSum p q r qp rp pq pr qr)
  linarith only [h]

/-- For an actual cycle only one pairwise bound must be supplied. -/
theorem cyclic (R : V →ₗᵢ[ℝ] V) (z p : V) (fixed : R z = z)
    (cycle : R (R (R p)) = p) (zp : ⟪z, p⟫_ℝ = ‖p‖^2)
    (pair : ⟪p, R p⟫_ℝ ≤ ‖p‖^2/2) : ‖z‖^2 ≤ 3 * ‖z-p‖^2 := by
  have invariant (v : V) : ⟪z, R v⟫_ℝ = ⟪z, v⟫_ℝ := by
    simpa only [fixed] using R.inner_map_map z v
  have backward : ⟪p, R (R p)⟫_ℝ = ⟪p, R p⟫_ℝ := by
    rw [← R.inner_map_map p (R (R p)), cycle, real_inner_comm]
  exact orientation z p (R p) (R (R p)) zp ((invariant p).trans zp)
    ((invariant (R p)).trans ((invariant p).trans zp)) (R.norm_map p)
    ((R.norm_map (R p)).trans (R.norm_map p)) pair (backward.le.trans pair)
    ((R.inner_map_map p (R p)).le.trans pair)

/-- A triple return and a one-step reversal cannot both be accurate on
the same nonzero input. -/
theorem reversal (R : V →ₗᵢ[ℝ] V) (x : V) :
    2 * ‖x‖ ≤ ‖R (R (R x)) - x‖ + 3 * ‖R x + x‖ := by
  have e : x + x = (x - R (R (R x))) +
      ((R (R (R x)) + R (R x)) - (R (R x) + R x)) + (R x + x) := by abel
  have h := norm_add_le (x - R (R (R x)))
    ((R (R (R x)) + R (R x)) - (R (R x) + R x))
  have k := norm_sub_le (R (R (R x)) + R (R x)) (R (R x) + R x)
  have step (v : V) : ‖R (R v) + R v‖ = ‖R v + v‖ := by
    rw [← map_add, R.norm_map]
  rw [step (R x), step x] at k
  rw [norm_sub_rev x] at h
  have twice : 2 * ‖x‖ = ‖x+x‖ := by
    rw [← two_smul ℝ, norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0:ℝ) < 2)]
  rw [twice, e]
  apply (norm_add_le _ _).trans
  linarith only [h, k]

theorem exactReturn (R : V →ₗᵢ[ℝ] V) (x : V) (cycle : R (R (R x)) = x) :
    2/3 * ‖x‖ ≤ ‖R x + x‖ := by
  have h := reversal R x
  rw [cycle, sub_self, norm_zero] at h
  linarith only [h]

end Inside520.Orientation

#print axioms Inside520.Orientation.approximate
#print axioms Inside520.Orientation.sizeOfSum
#print axioms Inside520.Orientation.orientation
#print axioms Inside520.Orientation.cyclic
#print axioms Inside520.Orientation.reversal
#print axioms Inside520.Orientation.exactReturn
