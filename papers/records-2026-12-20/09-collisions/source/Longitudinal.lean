import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
The paper derives radiality and the grazing expansion in a local chart.
Here we check algebraic consequences of those inputs and the singular
radial ODE, including the zero endpoint. Variables range over the reals.
The derivative hypotheses below are needed only on positive radii.
-/

namespace Longitudinal

/-- Component equations for the radial and transverse currents yield
the numerator of the derivative of their ratio. -/
theorem transverse (a b da db μ : ℝ)
    (ha : da = 1 + μ*a) (hb : db = μ*b) :
    db*a-b*da = -b := by
  rw [ha, hb]
  ring

/-- Write r_out = r + k h² + o(h²) and p·q = l h² + o(h²)
for unit tangential transfer. The hypotheses are the coefficients from
energy conservation, the momentum triangle, and the current pairing.
The conclusion is the second derivative of that scalar pairing. -/
theorem grazing_second (r m v j d k l F : ℝ)
    (hr : 0 < r) (hm : 0 < m) (hv : 0 < v)
    (energy : 2*m*v*k = -1)
    (triangle : 2*r*k = 1-2*l)
    (current : F = 2*((r*d-j)*k + (1-j/r)*l)) :
    F = r*(1-d)/(m*v)+1-j/r := by
  have hk : k = -1/(2*m*v) := by
    apply (eq_div_iff (by positivity : 2*m*v ≠ 0)).mpr
    simpa only [mul_comm k] using energy
  have hl : l = (1-2*r*k)/2 := by linarith
  rw [current, hl, hk]
  field_simp
  ring

/-- Multiply the scalar response by m v r. This form also applies
when the longitudinal response is small but nonzero. -/
theorem forced_ode (r m v j d F : ℝ)
    (hr : 0 < r) (hm : 0 < m) (hv : 0 < v)
    (resp : F = r*(1-d)/(m*v)+1-j/r) :
    r^2*(d-1)+m*v*(j-r) = -(m*v*r)*F := by
  rw [resp]
  field_simp
  ring

theorem defect_sign (r m v j d : ℝ)
    (hr : 0 < r) (hm : 0 < m) (hv : 0 < v)
    (resp : r*(1-d)/(m*v)+1-j/r = 0) :
    (j-r)*(d-1) ≤ 0 := by
  have he := forced_ode r m v j d 0 hr hm hv resp.symm
  have e : r^2*(d-1) = -m*v*(j-r) := by linarith
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hr)
  rw [mul_zero, ← mul_assoc, mul_right_comm, e]
  have h : 0 ≤ m*v*(j-r)^2 :=
    mul_nonneg (mul_nonneg hm.le hv.le) (sq_nonneg _)
  linarith

/-- A continuous function on [0,∞) with u(0)=0 and u u' ≤ 0
on the open ray vanishes there, by monotonicity of its square. -/
theorem vanish (u : ℝ → ℝ) (cont : ContinuousOn u (Set.Ici 0))
    (zero : u 0 = 0)
    (slope : ∀ r : ℝ, 0 < r → ∃ d, HasDerivAt u d r ∧ u r*d ≤ 0)
    (x : ℝ) (hx : 0 ≤ x) : u x = 0 := by
  have hd (r : ℝ) (hr : r ∈ interior (Set.Ici (0 : ℝ))) :
      ∃ k, HasDerivAt (fun s => u s ^ 2) k r ∧ k ≤ 0 := by
    rw [interior_Ici] at hr
    obtain ⟨d, h, sign⟩ := slope r hr
    refine ⟨2*u r*d, ?_, by linarith⟩
    simpa using h.fun_pow 2
  have anti : AntitoneOn (fun s => u s ^ 2) (Set.Ici 0) := by
    apply antitoneOn_of_deriv_nonpos (convex_Ici (0 : ℝ)) (cont.pow 2)
    · intro r hr
      obtain ⟨_, h, _⟩ := hd r hr
      exact h.differentiableAt.differentiableWithinAt
    · intro r hr
      obtain ⟨_, h, hk⟩ := hd r hr
      exact h.deriv.le.trans hk
  have h : u x ^ 2 ≤ u 0 ^ 2 := anti (Set.mem_Ici.mpr (le_refl 0)) (Set.mem_Ici.mpr hx) hx
  rw [zero] at h
  nlinarith [sq_nonneg (u x)]

/-- The scalar condition on every positive radius fixes j(r)=r.
No derivative bound at zero or division at zero is required. -/
theorem amplitude (m : ℝ) (j v : ℝ → ℝ)
    (hm : 0 < m) (hv : ∀ r, 0 < r → 0 < v r)
    (cont : ContinuousOn j (Set.Ici 0)) (zero : j 0 = 0)
    (slope : ∀ r : ℝ, 0 < r → ∃ d, HasDerivAt j d r ∧
      r*(1-d)/(m*v r)+1-j r/r = 0)
    (x : ℝ) (hx : 0 ≤ x) : j x = x := by
  apply sub_eq_zero.mp
  refine vanish (fun r => j r - r) (cont.sub continuousOn_id)
    (by simp [zero]) ?_ x hx
  intro r hr
  obtain ⟨d, hd, resp⟩ := slope r hr
  exact ⟨d-1, hd.sub (hasDerivAt_id' r),
    defect_sign r m (v r) (j r) d hr hm (hv r hr) resp⟩

/-- Radial integration of H H' = r with a prescribed rest energy. -/
theorem shell (H : ℝ → ℝ)
    (cont : ContinuousOn H (Set.Ici 0))
    (slope : ∀ r : ℝ, 0 < r → ∃ v, HasDerivAt H v r ∧ H r*v = r)
    (x : ℝ) (hx : 0 ≤ x) : H x^2 = H 0^2 + x^2 := by
  let u : ℝ → ℝ := fun r => H r^2 - H 0^2 - r^2
  have h : u x = 0 := by
    refine vanish u (((cont.pow 2).sub continuousOn_const).sub (continuousOn_id.pow 2))
      (by simp [u]) ?_ x hx
    intro r hr
    obtain ⟨v, hv, eq⟩ := slope r hr
    refine ⟨0, ?_, by simp⟩
    have d : HasDerivAt (fun s => H s^2) (2*r) r := by
      rw [show 2*r=2*H r*v by linarith]
      simpa using hv.fun_pow 2
    have e : HasDerivAt (fun s : ℝ => s^2) (2*r) r := by
      simpa using (hasDerivAt_id' r).fun_pow 2
    have f := (d.sub_const (H 0^2)).sub e
    rw [sub_self] at f
    exact f
  unfold u at h
  linarith

#print axioms transverse
#print axioms grazing_second
#print axioms forced_ode
#print axioms defect_sign
#print axioms vanish
#print axioms amplitude
#print axioms shell
end Longitudinal
