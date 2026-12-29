import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R396. The speed bound in SpeedTest, supporting steps only.
The endpoint action identity and Wirtinger estimate are hypotheses.
The geometric proof uses a real Hilbert space (e.g. matrix space
with the real part of the normalized trace inner product). -/

open scoped InnerProductSpace
namespace Speed396

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem quarterArc (x y a : E) (c s : ℝ)
    (hx : ⟪x,x⟫_ℝ = 1) (hy : ⟪y,y⟫_ℝ = 1) (ha : ⟪a,a⟫_ℝ = 1)
    (hxa : ⟪x,a⟫_ℝ = 0) (hxy : c ≤ ⟪x,y⟫_ℝ) (hay : s ≤ ⟪a,y⟫_ℝ)
    (hc : 0 ≤ c) (hs : 0 ≤ s) (hcircle : c^2 + s^2 = 1) :
    y = c • x + s • a := by
  have e : ⟪y - (c • x + s • a),y - (c • x + s • a)⟫_ℝ ≤ 0 := by
    simp only [inner_sub_left, inner_sub_right, inner_add_left, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, hx, hy, ha, hxa,
      real_inner_comm x y, real_inner_comm a y, real_inner_comm x a]
    nlinarith [mul_le_mul_of_nonneg_left hxy hc, mul_le_mul_of_nonneg_left hay hs]
  rw [real_inner_self_eq_norm_sq] at e
  exact sub_eq_zero.mp (norm_eq_zero.mp (by nlinarith))

theorem angularBound (u v V q : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (poincare : v^2 ≤ u^2)
    (action : u^2 - v^2/4 = Real.pi*q)
    (variance : Real.pi^2 * V ≤ (2*u+v)^2) :
    Real.pi * V ≤ 12 * q := by
  have h : v ≤ u := by nlinarith
  apply le_of_mul_le_mul_left _ Real.pi_pos
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 8*u+4*v by linarith)]

theorem detector (u v V q e₀ e₁ : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (poincare : v^2 ≤ u^2)
    (action : u^2 - v^2/4 = Real.pi*q)
    (variance : Real.pi^2 * V ≤ (2*u+v)^2)
    (observed : q ≤ e₀ + e₁) :
    V ≤ 12 / Real.pi * (e₀ + e₁) := by
  rw [div_mul_eq_mul_div, le_div_iff₀ Real.pi_pos]
  linarith [angularBound u v V q hu hv poincare action variance]

theorem exactVariance (u v V q : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hV : 0 ≤ V) (poincare : v^2 ≤ u^2)
    (action : u^2 - v^2/4 = Real.pi*q)
    (variance : Real.pi^2 * V ≤ (2*u+v)^2)
    (perfect : q ≤ 0) : V = 0 := by
  have bound := angularBound u v V q hu hv poincare action variance
  apply le_antisymm _ hV
  apply le_of_mul_le_mul_left _ Real.pi_pos
  linarith

end Speed396
#print axioms Speed396.quarterArc
#print axioms Speed396.angularBound
#print axioms Speed396.detector
#print axioms Speed396.exactVariance
