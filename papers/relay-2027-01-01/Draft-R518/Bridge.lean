import Mirror
import Ray
import Mathlib.Tactic.Module

namespace Inside518.Bridge
open Inside518.Mirror

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (D : Inside514.Device V)

theorem mixtures (w a b c : V) (s : Frame D.C w a b c) :
    w+c ∈ D.C ∧ w-c ∈ D.C := by
  constructor
  · rw [show w+c = (1/2 : ℝ) • ((w+a+b+c)+(w-a-b+c)) by module]
    exact D.scale (by norm_num) (D.add s.1 s.2.2.2)
  · rw [show w-c = (1/2 : ℝ) • ((w+a-b-c)+(w-a+b-c)) by module]
    exact D.scale (by norm_num) (D.add s.2.1 s.2.2.1)

theorem recover (w a b c : V) (tw : D.t w = 1)
    (sq : D.j w w = (1/4 : ℝ) • w)
    (l : w+a ∈ D.C) (m : w+b ∈ D.C) (n : w+c ∈ D.C)
    (cal : Calibration D w (w+a+b+c)) : w+a+b+c ∈ D.C := by
  apply Inside518.Ray.quarter D w _ tw cal.1 sq cal.2.1 cal.2.2
  rw [show w + (1/3 : ℝ) • (w+a+b+c-w) =
    (1/3 : ℝ) • ((w+a)+(w+b)+(w+c)) by module]
  exact D.scale (by norm_num) (D.add (D.add l m) n)

/-- Direct sign bound from three product frames, four calibrated linear
combinations and a control reading. No given Bell preparation or matrix type. -/
theorem experiment [FiniteDimensional ℝ V]
    (T : V →ₗ[ℝ] V) (step : ∀ x ∈ D.C, T x ∈ D.C)
    (w a b c d f g u v z : V)
    (tw : D.t w = 1) (sq : D.j w w = (1/4 : ℝ) • w)
    (hx : Frame D.C w a d u) (hy : Frame D.C w b f v)
    (hz : Frame D.C w c g z)
    (p : Calibration D w (w+u+v+z)) (q : Calibration D w (w+u-v-z))
    (r : Calibration D w (w-u+v-z)) (s : Calibration D w (w-u-v+z))
    (control : D.t (D.j (T w) w) = 1/4) :
    13/24 ≤ (1 + game (afterStep D T) w a b c d f g)/2 := by
  apply plusRate D T step w a b c d f g u v z hx hy hz _ control
  obtain ⟨i,j⟩ := mixtures D w a d u hx
  obtain ⟨k,l⟩ := mixtures D w b f v hy
  obtain ⟨m,n⟩ := mixtures D w c g z hz
  simp only [sub_eq_add_neg] at j l n q r s
  unfold Frame
  simp only [sub_eq_add_neg]
  exact ⟨recover D _ _ _ _ tw sq i k m p, recover D _ _ _ _ tw sq i l n q,
    recover D _ _ _ _ tw sq j k n r, recover D _ _ _ _ tw sq j l m s⟩

end Inside518.Bridge

#print axioms Inside518.Bridge.mixtures
#print axioms Inside518.Bridge.recover
#print axioms Inside518.Bridge.experiment
