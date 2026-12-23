import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
R63. Algebra of the tilted Bianchi I dust alternatives. Spacetime
evolution, the Ricci formulas and the ODE enclosures are in the note
and exact Python checks. The final evaluations use the supplied jets.
-/

namespace WeightVelocity
noncomputable section

/-- d = c⁻² and 1 + 2d = b⁻². The Lorentz factors share one time profile. -/
theorem time_profile {u v : ℝ} (huv : u^2 + v^2 = 1) (d : ℝ) :
    1 + u^2*(1+2*d) + v^2*d = (1+u^2)*(1+d) := by
  linear_combination d * huv

/-- Logarithmic derivative of the common time-dependent mass factor. -/
theorem continuity {c : ℝ} (hc : 0 < c) (h b : ℝ) :
    h + b + 1/c - 1/(c*(1+c^2)) = h+b+c/(1+c^2) := by
  have hp : 0 < 1+c^2 := by positivity
  field_simp
  ring

/-- The chosen expansion enforces Ric_xx/a² = density/2. -/
theorem common_kernel {h b c d h' : ℝ}
    (eqn : h' = d/2 - h*(h+b+c)) :
    h' + h*(h+b+c) = d/2 := by
  linarith

/-- Weighted Cauchy for the precise rank-one subtraction on (t,y,z). -/
theorem weighted_square {T Y Z : ℝ} (ht : 0 < T) (hy : 0 < Y) (hz : 0 < Z)
    (g u v x y z : ℝ) :
    (-g*x+u*y+v*z)^2 ≤ (g^2/T+u^2/Y+v^2/Z)*(T*x^2+Y*y^2+Z*z^2) := by
  have he : (g^2/T+u^2/Y+v^2/Z)*(T*x^2+Y*y^2+Z*z^2) - (-g*x+u*y+v*z)^2 =
      (T*u*x+Y*g*y)^2/(T*Y) + (T*v*x+Z*g*z)^2/(T*Z) + (Y*v*y-Z*u*z)^2/(Y*Z) := by
    field_simp
    ring
  apply sub_nonneg.mp
  rw [he]
  positivity

/-- Both tilts leave a strictly positive three-dimensional residual. -/
theorem residual_floor {T Y Z d g u v : ℝ}
    (ht : 0 < T) (hy : 0 < Y) (hz : 0 < Z) (hd : 0 < d)
    (hm : d*(g^2/T+u^2/Y+v^2/Z) ≤ 3/5) (x y z : ℝ) :
    2/5 * (T*x^2+Y*y^2+Z*z^2) ≤ T*x^2+Y*y^2+Z*z^2-d*(-g*x+u*y+v*z)^2 := by
  have h₁ := mul_le_mul_of_nonneg_left (weighted_square ht hy hz g u v x y z) hd.le
  have h₂ := mul_le_mul_of_nonneg_right hm
    (show 0 ≤ T*x^2+Y*y^2+Z*z^2 by positivity)
  linarith only [h₁,h₂]

def scalar (u du ddu v dv ddv l dl : ℝ) :=
  -(ddu/u+ddv/v-((du/u)^2+(dv/v)^2)/2
    -(dl/l)*(du/u+dv/v)/2+(du/u)*(dv/v)/2)/l

theorem y_scalar :
    scalar (1/8) (-329/432) (4901/1728) (13/8) (-33/16) (3727/576)
      (16/9) (-12613/1944) = 330149/259584 := by
  norm_num [scalar]

theorem z_scalar :
    scalar (5/24) (-407/432) (6115/1728) (37/24) (-271/144) (9967/1728)
      (479/222) (-74585/10952) = -991735243/619490700 := by
  norm_num [scalar]

/-- The shear evolution keeps the off-diagonal spatial Ricci entry zero. -/
theorem shear_kernel {h b s d h' s' : ℝ}
    (eh : h' = d/2 - h*(h+2*b) + 2*s^2)
    (es : s' = -(2*h+b)*s) :
    h' + (h+2*b)*h - 2*s^2 = d/2 ∧ s' + (h+2*b)*s + (h-b)*s = 0 := by
  constructor <;> linarith

theorem shear_y_scalar :
    scalar (5/2) (-341/12) (1635/8) (5/6) (-163/12) (2669/72)
      (146/45) (10148/675) = -11238231/426320 := by
  norm_num [scalar]

theorem shear_z_scalar :
    scalar (17/6) (-355/12) (15245/72) (1/2) (-149/12) (713/24)
      (26/9) (212/27) = 13830189/781456 := by
  norm_num [scalar]

#print axioms time_profile
#print axioms continuity
#print axioms common_kernel
#print axioms weighted_square
#print axioms residual_floor
#print axioms y_scalar
#print axioms z_scalar
#print axioms shear_kernel
#print axioms shear_y_scalar
#print axioms shear_z_scalar

end
end WeightVelocity
