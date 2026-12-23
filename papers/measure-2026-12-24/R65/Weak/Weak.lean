import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeakDrive

/-- Motion in one canonical pair. Sum this identity over the endpoint coordinates. -/
theorem phase_derivative {u : ℝ} {S T p r q w : ℝ → ℝ}
    {P R Q W i j : ℝ}
    (hs : HasDerivAt S (p u*Q-i) u) (ht : HasDerivAt T (r u*W-j) u)
    (hp : HasDerivAt p P u) (hr : HasDerivAt r R u)
    (hq : HasDerivAt q Q u) (hw : HasDerivAt w W u) :
    HasDerivAt (fun t => S t-T t-(p t+r t)/2*(q t-w t))
      (-(i-j)+(p u-r u)*((Q+W)/2)-(P+R)/2*(q u-w u)) u := by
  convert (hs.sub ht).sub (((hp.add hr).div_const 2).mul (hq.sub hw)) using 1
  simp only [Pi.add_apply, Pi.sub_apply]
  ring

theorem window_jet {t : ℝ} {z y v p : ℝ → ℝ} {A K g b B : ℝ}
    (hz : HasDerivAt z (v t) t) (hy : HasDerivAt y (p t) t)
    (hv : HasDerivAt v (-(A*z t)+b) t)
    (hp : HasDerivAt p (-(A*y t)-(K*g+B)) t) :
    HasDerivAt (fun s => v s*y s-z s*p s) (b*y t+z t*(K*g+B)) t := by
  convert (hv.mul hy).sub (hz.mul hp) using 1
  ring

theorem drive_phase (I K R beta c j B H : ℝ) (h : I=j*(K*R+beta*(H-c*B)))
    (hb : B≠0) (hc : c=H/B) : I=j*K*R := by
  rw [h,hc,div_mul_cancel₀ _ hb]
  ring

theorem tilt_and_gap (T G D : ℝ) (hg : G≠0)
    (ht : -G+G*(1+T)+2*G*T=0) (hd : D= -G+G*T) :
    T=0 ∧ D= -G := by
  have h : 3*G*T=0 := by linarith
  have t : T=0 := (mul_eq_zero.mp h).resolve_left (mul_ne_zero (by norm_num) hg)
  exact ⟨t, by rw [hd,t]; ring⟩

theorem phase_scale (a e g J R h : ℝ) (ha : a≠0) (he : e≠0)
    (hg : g≠0) (hh : h=a*g*e^4) :
    (a*e^4*J+a*e^6*R)/h=J/g+e^2*R/g := by
  rw [hh]
  field_simp

theorem residual_scale (a e h g : ℝ) (ha : a≠0) (he : e≠0)
    (hg : g≠0) (hh : h=a*g*e^4) :
    (a*e^3)^2/h=a*e^2/g ∧ a^2/h=(a/e^4)/g := by
  rw [hh]
  constructor <;> field_simp

theorem rounding (c m e g : ℝ) (hm : m≠0) (he : e≠0)
    (hg : g≠0) :
    (c/(m^3*e*g))*g*e^4=c/(m/e)^3 := by field_simp

theorem calibrated_cost (h a g e : ℝ) (hh : h=a*g*e^4)
    (ha : a≠0) (he : e≠0) (hg : g≠0) :
    e^8/h = 1/(g*(a/e^4)) := by
  rw [hh]
  field_simp

end WeakDrive

#print axioms WeakDrive.phase_derivative
#print axioms WeakDrive.window_jet
#print axioms WeakDrive.drive_phase
#print axioms WeakDrive.tilt_and_gap
#print axioms WeakDrive.phase_scale
#print axioms WeakDrive.residual_scale
#print axioms WeakDrive.rounding
#print axioms WeakDrive.calibrated_cost
