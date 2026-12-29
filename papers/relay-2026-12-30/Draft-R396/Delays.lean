import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module

/-! R396. Delayed two-time correlations. The ambient real inner product
can be the real part of the Hilbert-Schmidt inner product after weighting
by the square root of a preparation. No stationarity assumption is needed. -/

open scoped InnerProductSpace
namespace Delays396

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {x y z w : E} {c m : ℝ}

/-- The exact residual, with no hypothesis on the Gram entries. -/
theorem residual (x y z : E) (c : ℝ) :
    ‖x - (2*c) • y + z‖ ^ 2 =
    ‖x‖ ^ 2 + 4*c^2*‖y‖ ^ 2 + ‖z‖ ^ 2
      - 4*c*(⟪x,y⟫_ℝ + ⟪y,z⟫_ℝ) + 2*⟪x,z⟫_ℝ := by
  rw [norm_add_sq_real, norm_sub_sq_real, inner_sub_left, real_inner_smul_left,
    real_inner_smul_right, norm_smul, mul_pow, Real.norm_eq_abs, sq_abs]
  ring

/-- Works for a common squared norm of zero as well. -/
theorem recurrence (hx : ‖x‖ ^ 2 = m) (hy : ‖y‖ ^ 2 = m) (hz : ‖z‖ ^ 2 = m)
    (hxy : ⟪x,y⟫_ℝ = c*m) (hyz : ⟪y,z⟫_ℝ = c*m) (hxz : ⟪x,z⟫_ℝ = (2*c^2-1)*m) :
    x - (2*c) • y + z = 0 := by
  rw [← norm_eq_zero, ← sq_eq_zero_iff, residual, hx, hy, hz, hxy, hyz, hxz]
  ring

theorem singleDelay (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hz : ‖z‖ = 1)
    (hxy : ⟪x,y⟫_ℝ = c) (hyz : ⟪y,z⟫_ℝ = c) (hxz : ⟪x,z⟫_ℝ = 2*c^2-1) :
    x - (2*c) • y + z = 0 := by
  apply recurrence (m := 1) <;> simp_all

theorem stepSize (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (hxy : ⟪x,y⟫_ℝ = (1+c)/2) : ‖y-x‖ ^ 2 = 1-c := by
  rw [norm_sub_sq_real, real_inner_comm x y, hx, hy, hxy]
  ring

theorem nextStep (hy : ‖y‖ = 1) (hxy : ⟪x,y⟫_ℝ = (1+c)/2)
    (hyz : ⟪y,z⟫_ℝ = (1+c)/2) (hxz : ⟪x,z⟫_ℝ = c^2) :
    ⟪y-x,z-y⟫_ℝ = c*(1-c) := by
  rw [inner_sub_left, inner_sub_right, inner_sub_right, real_inner_self_eq_norm_sq,
    hy, hxy, hyz, hxz]
  ring

theorem skippedStep (hyz : ⟪y,z⟫_ℝ = (1+c)/2)
    (hxz : ⟪x,z⟫_ℝ = c^2) (hyw : ⟪y,w⟫_ℝ = c^2)
    (hxw : ⟪x,w⟫_ℝ = (1+4*c^3-3*c)/2) :
    ⟪y-x,w-z⟫_ℝ = (2*c^2-1)*(1-c) := by
  rw [inner_sub_left, inner_sub_right, inner_sub_right, hyz, hxz, hyw, hxw]
  ring

theorem linkedDelay (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hz : ‖z‖ = 1) (hw : ‖w‖ = 1)
    (hxy : ⟪x,y⟫_ℝ = (1+c)/2) (hyz : ⟪y,z⟫_ℝ = (1+c)/2)
    (hzw : ⟪z,w⟫_ℝ = (1+c)/2) (hxz : ⟪x,z⟫_ℝ = c^2) (hyw : ⟪y,w⟫_ℝ = c^2)
    (hxw : ⟪x,w⟫_ℝ = (1+4*c^3-3*c)/2) :
    (y-x) - (2*c) • (z-y) + (w-z) = 0 :=
  recurrence (stepSize hx hy hxy) (stepSize hy hz hyz) (stepSize hz hw hzw)
    (nextStep hy hxy hyz hxz) (nextStep hz hyz hzw hyw) (skippedStep hyz hxz hyw hxw)

theorem thirdOrder (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hz : ‖z‖ = 1) (hw : ‖w‖ = 1)
    (hxy : ⟪x,y⟫_ℝ = (1+c)/2) (hyz : ⟪y,z⟫_ℝ = (1+c)/2)
    (hzw : ⟪z,w⟫_ℝ = (1+c)/2) (hxz : ⟪x,z⟫_ℝ = c^2) (hyw : ⟪y,w⟫_ℝ = c^2)
    (hxw : ⟪x,w⟫_ℝ = (1+4*c^3-3*c)/2) :
    w - (1+2*c) • z + (1+2*c) • y - x = 0 := by
  calc
    _ = (y-x) - (2*c) • (z-y) + (w-z) := by module
    _ = 0 := linkedDelay hx hy hz hw hxy hyz hzw hxz hyw hxw

/-- With exactly unit lengths, the worst-case squared error in the single
recurrence is at most ten times the uniform correlation error. -/
theorem singleRobust {δ : ℝ} (hc : |c| ≤ 1)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hz : ‖z‖ = 1)
    (hxy : |⟪x,y⟫_ℝ - c| ≤ δ) (hyz : |⟪y,z⟫_ℝ - c| ≤ δ)
    (hxz : |⟪x,z⟫_ℝ - (2*c^2-1)| ≤ δ) :
    ‖x - (2*c) • y + z‖ ^ 2 ≤ 10*δ := by
  have aux (t : ℝ) (h : |t-c| ≤ δ) : -(c*(t-c)) ≤ δ := by
    apply (neg_le_abs _).trans
    rw [abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) hc).trans h
  rw [residual, hx, hy, hz]
  linarith [aux _ hxy, aux _ hyz, (abs_le.mp hxz).2]

theorem linkResidual (x y z w : E) (d : ℝ) :
    ‖w - d • z + d • y - x‖ ^ 2 =
      ‖w‖^2 + ‖x‖^2 + d^2 * (‖y‖^2 + ‖z‖^2) -
      2*⟪x,w⟫_ℝ - 2*d^2*⟪y,z⟫_ℝ +
      2*d*(⟪y,w⟫_ℝ - ⟪z,w⟫_ℝ - ⟪x,y⟫_ℝ + ⟪x,z⟫_ℝ) := by
  rw [show w - d • z + d • y - x = (w-x) + d • (y-z) by module]
  rw [norm_add_sq_real, norm_sub_sq_real, real_inner_smul_right,
    inner_sub_left, inner_sub_right, inner_sub_right,
    norm_smul, mul_pow, Real.norm_eq_abs, sq_abs, norm_sub_sq_real,
    real_inner_comm x w, real_inner_comm y w, real_inner_comm z w]
  ring

/-- A uniform error bound for all six off-diagonal correlations. -/
theorem linkRobust {δ : ℝ} (hc : |c| ≤ 1)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hz : ‖z‖ = 1) (hw : ‖w‖ = 1)
    (hxy : |⟪x,y⟫_ℝ - (1+c)/2| ≤ δ) (hyz : |⟪y,z⟫_ℝ - (1+c)/2| ≤ δ)
    (hzw : |⟪z,w⟫_ℝ - (1+c)/2| ≤ δ) (hxz : |⟪x,z⟫_ℝ - c^2| ≤ δ)
    (hyw : |⟪y,w⟫_ℝ - c^2| ≤ δ) (hxw : |⟪x,w⟫_ℝ - (1+4*c^3-3*c)/2| ≤ δ) :
    ‖w - (1+2*c) • z + (1+2*c) • y - x‖ ^ 2 ≤ 44*δ := by
  have hd : |1+2*c| ≤ 3 := by
    rw [abs_le] at hc ⊢
    constructor <;> linarith
  have scale {r t : ℝ} (h : |r| ≤ t) : |(1+2*c)*r| ≤ 3*t := by
    rw [abs_mul]
    exact mul_le_mul hd h (abs_nonneg _) (by norm_num)
  rw [linkResidual, hx, hy, hz, hw]
  linarith only [(abs_le.mp (scale hxy)).1, (abs_le.mp (scale (scale hyz))).1,
    (abs_le.mp (scale hzw)).1, (abs_le.mp (scale hxz)).2,
    (abs_le.mp (scale hyw)).2, (abs_le.mp hxw).1]

section Faithful

variable {M : Type*} [AddCommGroup M] [Module ℝ M]
variable {A B C D : M}

/-- An injective real-linear weighting transfers the vector recurrence to the operators. -/
theorem faithfulSingle (F : M →ₗ[ℝ] E) (inj : Function.Injective F)
    (ha : ‖F A‖ = 1) (hb : ‖F B‖ = 1) (hc : ‖F C‖ = 1)
    (hab : ⟪F A,F B⟫_ℝ = c) (hbc : ⟪F B,F C⟫_ℝ = c)
    (hac : ⟪F A,F C⟫_ℝ = 2*c^2-1) :
    A - (2*c) • B + C = 0 := by
  apply inj
  rw [map_add, map_sub, map_smul, map_zero]
  exact singleDelay ha hb hc hab hbc hac

theorem faithfulLink (F : M →ₗ[ℝ] E) (inj : Function.Injective F)
    (ha : ‖F A‖ = 1) (hb : ‖F B‖ = 1) (hc : ‖F C‖ = 1) (hd : ‖F D‖ = 1)
    (hab : ⟪F A,F B⟫_ℝ = (1+c)/2) (hbc : ⟪F B,F C⟫_ℝ = (1+c)/2)
    (hcd : ⟪F C,F D⟫_ℝ = (1+c)/2) (hac : ⟪F A,F C⟫_ℝ = c^2)
    (hbd : ⟪F B,F D⟫_ℝ = c^2) (had : ⟪F A,F D⟫_ℝ = (1+4*c^3-3*c)/2) :
    D - (1+2*c) • C + (1+2*c) • B - A = 0 := by
  apply inj
  rw [map_sub, map_add, map_sub, map_smul, map_smul, map_zero]
  exact thirdOrder ha hb hc hd hab hbc hcd hac hbd had

end Faithful

end Delays396
#print axioms Delays396.residual
#print axioms Delays396.recurrence
#print axioms Delays396.singleDelay
#print axioms Delays396.stepSize
#print axioms Delays396.nextStep
#print axioms Delays396.skippedStep
#print axioms Delays396.linkedDelay
#print axioms Delays396.thirdOrder
#print axioms Delays396.singleRobust
#print axioms Delays396.linkResidual
#print axioms Delays396.linkRobust
#print axioms Delays396.faithfulSingle
#print axioms Delays396.faithfulLink
