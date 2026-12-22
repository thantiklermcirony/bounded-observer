import Mathlib.Geometry.Euclidean.Angle.Unoriented.TriangleInequality

namespace Motion
open InnerProductGeometry Real
open scoped RealInnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

theorem step {x y : V} (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    {r : ℝ} (h : 0 ≤ r) (k : r ≤ π) (s : cos r ≤ ⟪x,y⟫) :
    angle x y ≤ r := by
  rw [inner_eq_cos_angle_of_norm_eq_one hx hy] at s
  simpa [arccos_cos (angle_nonneg x y) (angle_le_pi x y),arccos_cos h k]
    using arccos_le_arccos s

theorem travel (v : ℕ → V) (δ : ℕ → ℝ) (n : ℕ) (h : v 0 ≠ 0)
    (run : ∀ j < n, angle (v j) (v (j+1)) ≤ δ j) :
    angle (v 0) (v n) ≤ ∑ j ∈ Finset.range n, δ j := by
  induction n with
  | zero => simp [angle_self h]
  | succ n ih =>
    rw [Finset.sum_range_succ]
    exact (angle_le_angle_add_angle _ (v n) _).trans
      (add_le_add (ih (fun j hj => run j (by omega))) (run n (by omega)))

theorem readout {x y z : V} (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hz : ‖z‖ = 1)
    {b R : ℝ} (prior : ⟪x,z⟫ ≤ b) (budget : angle x y ≤ R)
    (early : R ≤ arccos b) : ⟪y,z⟫ ≤ cos (arccos b - R) := by
  rw [inner_eq_cos_angle_of_norm_eq_one hx hz] at prior
  have h := arccos_le_arccos prior
  rw [arccos_cos (angle_nonneg x z) (angle_le_pi x z)] at h
  rw [inner_eq_cos_angle_of_norm_eq_one hy hz]
  apply cos_le_cos_of_nonneg_of_le_pi (sub_nonneg.mpr early) (angle_le_pi y z)
  linarith [angle_le_angle_add_angle x y z]

theorem limit (v : ℕ → V) (δ : ℕ → ℝ) (n : ℕ) (z : V)
    (unit : ∀ j, ‖v j‖ = 1) (hz : ‖z‖ = 1)
    (ticks : ∀ j < n, 0 ≤ δ j ∧ δ j ≤ π ∧ cos (δ j) ≤ ⟪v j,v (j+1)⟫)
    {b : ℝ} (prior : ⟪v 0,z⟫ ≤ b)
    (early : ∑ j ∈ Finset.range n, δ j ≤ arccos b)
    (success : 0 ≤ ⟪v n,z⟫) :
    ⟪v n,z⟫ ^ 2 ≤ cos (arccos b - ∑ j ∈ Finset.range n, δ j) ^ 2 := by
  have a := travel v δ n (by intro e; simpa [e] using unit 0)
    (fun j hj => step (unit j) (unit _) (ticks j hj).1 (ticks j hj).2.1 (ticks j hj).2.2)
  have r := readout (unit 0) (unit n) hz prior a early
  exact pow_le_pow_left₀ success r _

end Motion

#print axioms Motion.step
#print axioms Motion.travel
#print axioms Motion.readout
#print axioms Motion.limit
