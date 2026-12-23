import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! R64. Algebra of the volume clock in a diagonal homogeneous model.
The field theory reduction, differentiation, ordering and evolution
questions are written arguments in the companion note. -/
namespace VolumeClock
noncomputable section

/-- Velocities in lapse V. W is the logarithmic volume velocity. -/
theorem kinetic (W U H : ℝ) :
    ((W/3+U/2-H/3)^2 + (W/3-U/2-H/3)^2 + (W/3+2*H/3)^2 - W^2)/2
       = -W^2/3+U^2/4+H^2/3 := by ring

/-- Legendre transform in the same lapse. B is the entire potential. -/
theorem legendre {V : ℝ} (hv : 0 < V) (W U H P B : ℝ) :
    (-2*W/(3*V))*(V*W) + (U/2)*U + (2*H/3)*H + P*P
       - (-W^2/3+U^2/4+H^2/3+P^2/2-B) =
    -(3/4)*V^2*(-2*W/(3*V))^2 + (U/2)^2 + (3/4)*(2*H/3)^2 + P^2/2+B := by
  field_simp
  ring

/-- Only the expanding root gives the stated sign. -/
theorem reduced_root {D V W : ℝ} (hv : 0 < V) (hw : 0 < W) (hc : W^2=3*D) :
    -(-2*W/(3*V)) = 2*Real.sqrt D/(Real.sqrt 3*V) := by
  have hd : 0 < D := by nlinarith
  have e : W = Real.sqrt 3 * Real.sqrt D := by
    rw [← Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 3), ← hc, Real.sqrt_sq hw.le]
  rw [e]
  have hp : 0 < Real.sqrt 3 := by positivity
  field_simp
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)]

/-- Derivative of 2W/(3V) at fixed V, using the differentiated constraint. -/
theorem response {V W dW dD : ℝ} (hv : 0 < V) (hw : 0 < W)
    (hc : 2*W*dW = 3*dD) :
    2*dW/(3*V) = dD/(V*W) := by
  field_simp
  linarith

theorem proper_time {V W : ℝ} (hv : 0 < V) (hw : 0 < W) :
    V/(V*W) = 1/W := by field_simp

/-- Coefficient of the shear kick and the two transverse equations. -/
theorem force (A B C V Eu Er : ℝ) :
    -2*((-A+B)/2+V*Eu) = A-B-2*V*Eu ∧
    -(3/2)*((A+B-2*C)/3+V*Er) = C-(A+B)/2-(3/2)*V*Er := by
  constructor <;> ring

/-- The cyclic permutation and its cotangent lift preserve both quadratic forms. -/
theorem cycle (u r p q : ℝ) :
    3/4*(-u/2-r)^2+(3*u/4-r/2)^2 = 3/4*u^2+r^2 ∧
    (-p/2-3*q/4)^2+3/4*(p-q/2)^2 = p^2+3/4*q^2 := by
  constructor <;> ring

/-- Global lower bound in the optional example after the linear terms
are bounded by b*s, with s the weighted strain length. -/
theorem coercive {s b : ℝ} (hs : 0 ≤ s) (hb : b ≤ 4/9) :
    1/16 + s^2/256 ≤ 15/16 + s^2/16 - b*s := by
  nlinarith [mul_le_mul_of_nonneg_right hb hs, sq_nonneg (135*s-512)]

#print axioms kinetic
#print axioms legendre
#print axioms reduced_root
#print axioms response
#print axioms proper_time
#print axioms force
#print axioms cycle
#print axioms coercive
end
end VolumeClock
