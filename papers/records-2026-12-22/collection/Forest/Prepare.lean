import Mathlib.Topology.MetricSpace.Basic
import Mathlib.Tactic.Linarith

namespace Prepare

variable {X : Type*} [PseudoMetricSpace X]

/-- Preparation inputs within disjoint cones are taken to have zero covariance.
    The stochastic independence premise has to be supplied by the model. -/
theorem separated {x y : X} {r : ℝ} (h : 2 * r < dist x y) :
    Disjoint (Metric.closedBall x r) (Metric.closedBall y r) := by
  refine Set.disjoint_left.mpr ?_
  intro z hx hy
  have h₁ := Metric.mem_closedBall.mp hx
  have h₂ := Metric.mem_closedBall.mp hy
  rw [dist_comm z x] at h₁
  linarith [dist_triangle x z y]

theorem preparation_radius (C : X → X → ℝ) (r : ℝ)
    (locality : ∀ x y, Disjoint (Metric.closedBall x r) (Metric.closedBall y r) → C x y = 0)
    {x y : X} (h : C x y ≠ 0) : dist x y ≤ 2 * r := by
  by_contra! e
  exact h (locality x y (separated e))

/-- Exact knowledge of a short-range radial covariance inside the accessible
    interval determines its extension if the support bound is known. -/
theorem range_extension (C D : ℝ → ℝ) {r s : ℝ} (hs : 2 * r ≤ s)
    (agree : ∀ t, 0 ≤ t → t ≤ s → C t = D t)
    (stopC : ∀ t, 2 * r < t → C t = 0) (stopD : ∀ t, 2 * r < t → D t = 0)
    {t : ℝ} (ht : 0 ≤ t) : C t = D t := by
  by_cases h : t ≤ s
  · exact agree t ht h
  · have a : 2 * r < t := by linarith
    rw [stopC t a, stopD t a]

theorem contrast_floor {low mid tail scale : ℝ} (s : 0 < scale)
    (l : 4.71 * scale ≤ low) (m : 0 ≤ mid) (t : -0.99 * scale ≤ tail) :
    3.7 * scale < low + mid + tail := by
  linarith

end Prepare

#print axioms Prepare.separated
#print axioms Prepare.preparation_radius
#print axioms Prepare.range_extension
#print axioms Prepare.contrast_floor
