import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Scalar consequences of the mode equations and a pointwise dust ansatz.
The geometric origin of the constraints, norm and directional rates is
outside this file. For the dust calculation f is fixed along a worldline.
-/
namespace ShearTest
noncomputable section

variable {K l z d U : ℝ}

/-- The scalar constraint and the shear norm determine the correction.
Only the spectral gap is needed for division. -/
theorem mode_correction (gap : 3*K < l) (mode : (3*K-l)*z = 3*d)
    (norm : U = (2/3)*l*(l-3*K)*z^2) :
    U/6 - d^2 = 3*K/(l-3*K)*d^2 := by
  have h := sub_pos.mpr gap
  rw [norm, show d = -(l-3*K)*z/3 by linarith]
  field_simp
  ring

theorem mode_sign (gap : 3*K < l) (mode : (3*K-l)*z = 3*d)
    (norm : U = (2/3)*l*(l-3*K)*z^2) (hd : d ≠ 0) :
    (0 < U/6 - d^2 ↔ 0 < K) ∧ (U/6 - d^2 = 0 ↔ K = 0) ∧
    (U/6 - d^2 < 0 ↔ K < 0) := by
  rw [mode_correction gap mode norm]
  have hpos : 0 < 3/(l-3*K)*d^2 :=
    mul_pos (div_pos (by norm_num) (sub_pos.mpr gap)) (sq_pos_of_ne_zero hd)
  rw [show 3*K/(l-3*K)*d^2 = K*(3/(l-3*K)*d^2) by ring]
  simp [mul_pos_iff_of_pos_right hpos, hpos.ne']
  exact ⟨fun hn => lt_of_not_ge fun h => hn.not_ge (mul_nonneg h hpos.le),
    fun hn => mul_neg_of_neg_of_pos hn hpos⟩

theorem zero_mode_amplitude (gap : 3*K < l) (mode : (3*K-l)*z = 3*d)
    (norm : U = (2/3)*l*(l-3*K)*z^2) (hd : d = 0) :
    U/6 - d^2 = 0 := by rw [mode_correction gap mode norm, hd]; ring

def H (t : ℝ) := 2/(3*t)
def r (f t : ℝ) := -f/(t*(t+f))
def rdot (f t : ℝ) := f*(2*t+f)/(t^2*(t+f)^2)
/-- M is 8πGρ. -/
def M (f t : ℝ) := 4/(3*t*(t+f))

variable {t f : ℝ}

theorem derivative_r (ht : 0 < t) (hf : 0 < t+f) :
    HasDerivAt (r f) (rdot f t) t := by
  have dt := hasDerivAt_id' t
  have den := dt.fun_mul (dt.add_const f)
  convert (hasDerivAt_const t (-f)).fun_div den (mul_pos ht hf).ne' using 1
  · rfl
  unfold rdot
  ring

theorem derivative_H (ht : 0 < t) :
    HasDerivAt H (-2/(3*t^2)) t := by
  convert (hasDerivAt_const t (2:ℝ)).fun_div (hasDerivAt_const_mul (x := t) (3:ℝ))
    (show 3*t ≠ 0 by positivity) using 1
  · rfl
  ring

theorem relative_evolution (ht : 0 < t) (hf : 0 < t+f) :
    rdot f t + 3*H t*r f t + r f t^2 = 0 := by
  unfold rdot H r
  field_simp
  ring

theorem dust_constraint (ht : 0 < t) (hf : 0 < t+f) :
    (H t + r f t/3)^2 - r f t^2/9 = M f t/3 := by
  unfold H r M
  field_simp
  ring

theorem dust_gap (ht : 0 < t) (hf : 0 < t+f) (hne : f ≠ 0) :
    M f t/3 < (H t + r f t/3)^2 := by
  have hr : r f t ≠ 0 := div_ne_zero (neg_ne_zero.mpr hne) (mul_pos ht hf).ne'
  linarith [dust_constraint ht hf, sq_pos_of_ne_zero hr]

/-- Both directional evolution equations use the same density. -/
theorem directional_rates (ht : 0 < t) (hf : 0 < t+f) :
    deriv H t + (3*H t+r f t)*H t = M f t/2 ∧
    deriv (fun s => H s+r f s) t + (3*H t+r f t)*(H t+r f t) = M f t/2 := by
  have base : -2/(3*t^2) + (3*H t+r f t)*H t = M f t/2 := by
    unfold H r M
    field_simp
    ring
  rw [(derivative_H ht).deriv, ((derivative_H ht).fun_add (derivative_r ht hf)).deriv]
  exact ⟨base, by linarith [relative_evolution ht hf]⟩

theorem dust_continuity (ht : 0 < t) (hf : 0 < t+f) :
    HasDerivAt (M f) (-(3*H t+r f t)*M f t) t := by
  have den := (hasDerivAt_const_mul (x := t) (3:ℝ)).fun_mul ((hasDerivAt_id' t).add_const f)
  convert (hasDerivAt_const t (4:ℝ)).fun_div den
    (show 3*t*(t+f) ≠ 0 by positivity) using 1
  · rfl
  unfold H r M
  field_simp
  ring

/-- The proper volume factor t(t+f) weights the two scalar loads. -/
theorem volume_moments (ht : 0 < t) (hf : 0 < t+f) :
    t*(t+f)*M f t = 4/3 ∧ t*(t+f)*r f t = -f := by
  unfold M r
  constructor <;> field_simp

#print axioms mode_correction
#print axioms mode_sign
#print axioms zero_mode_amplitude
#print axioms derivative_r
#print axioms derivative_H
#print axioms relative_evolution
#print axioms dust_constraint
#print axioms dust_gap
#print axioms directional_rates
#print axioms dust_continuity
#print axioms volume_moments
end
end ShearTest
