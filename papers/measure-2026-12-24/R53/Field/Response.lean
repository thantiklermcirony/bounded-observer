import Mathlib

/-! R53. Pointwise consequences of the linear scalar field system.
Symbols for differentiated fields represent values of their jets.
The continuum and support arguments are in README.md and Action.md. -/

namespace ScalarField
noncomputable section

theorem shift_speed {h k w : ℝ} (hh : h ≠ 0) (hk : k ≠ 0)
    (hw : 3*w = 2*h*k) :
    w / (2 * (k / (3*h)) * h^2) = 1 := by
  have a : w = 2*h*k/3 := by linarith
  rw [a]
  field_simp


-- From 3wF=R and the work law.  wp, fp and rp are proper derivatives.
theorem force_rate {h k w f p r wp fp rp : ℝ}
    (hw : w ≠ 0) (wf : r = 3*w*f)
    (wd : wp = -(3*h+k)*w) (rd : rp = -3*h*(r+p))
    (fd : rp = 3*wp*f + 3*w*fp) :
    fp = k*f - h*p/w := by
  apply (mul_right_cancel₀ hw)
  rw [sub_mul, div_mul_cancel₀ _ hw]
  rw [wd] at fd
  rw [wf] at rd
  linarith only [rd,fd]

-- On a common time slice, u = delta expansion.  d = (Delta zeta)/b^2.
theorem hamiltonian {h k w q d u : ℝ}
    (hh : h ≠ 0) (hw : 3*w = 2*h*k)
    (hu : u = d/(3*h)-k*q) :
    2*h*u - 2*d/3 = -3*w*q := by
  rw [hu, show -3*w = -(2*h*k) by linarith]
  field_simp
  ring

theorem fixed_volume {h k f q d : ℝ} :
    (d/(3*h)-k*q) + k*(q+f) = k*f+d/(3*h) := by ring

-- Differentiate d/(3h) by the quotient rule, where h'=-hk.
-- j = (Delta lapse)/b^2.  du is the derivative of the expansion perturbation.
theorem shear_source {h k q d j du : ℝ} (hh : h ≠ 0)
    (hd : du = (-2*h*d+h*j)/(3*h) + k*d/(3*h)
              + 3*h*k*q - k*(d/(3*h))) :
    du + 3*h*(d/(3*h)-k*q) = (d+j)/3 := by
  rw [hd]
  field_simp
  ring

theorem trace_evolution {h k w u du d j r p lapse : ℝ}
    (hw : 3*w = 2*h*k) (euler : p = -w*lapse)
    (ham : 2*h*u-2*d/3 = r)
    (shear : du+3*h*u = (d+j)/3) :
    du + lapse*h*k = -2*h*u - (r+3*p)/2 + j/3 := by
  rw [euler, ← ham]
  linarith only [shear,congrArg (fun x : ℝ => x*lapse) hw]

theorem scalar_wave {h k q d acc vel : ℝ} (hh : h ≠ 0)
    (hv : vel = k*q) (ha : acc = -3*h*k*q+k*(d/(3*h))) :
    acc + 3*h*vel = k/(3*h)*d := by
  rw [ha,hv]
  field_simp
  ring

-- Differentiating the completed-square action in a second source.
theorem local_response {h k r f g d : ℝ} (hh : h ≠ 0)
    (hr : r = 2*h*k*g) :
    2*k^2*g*f + 2*(k/(3*h))*g*d =
    r/h*(k*f+d/(3*h)) := by
  rw [hr]
  field_simp


-- Mode cancellation when fixed-volume response vanishes.
theorem cancellation {h k f d : ℝ} (hh : 0 < h)
    (stop : k*f+d/(3*h) = 0) : d = -3*h*k*f := by
  field_simp at stop
  linarith

-- Flux bound for the moving surface of the acoustic past cone.
theorem cone_flux {s u n tangentSq : ℝ}
    (hs : 0 ≤ s) (ht : 0 ≤ tangentSq) :
    s^2*u*n ≤ s*(u^2+s^2*(n^2+tangentSq))/2 := by
  nlinarith only [mul_nonneg hs (sq_nonneg (u-s*n)),
    mul_nonneg (pow_nonneg hs 3) ht]

-- F and G are the two source shifts.  T=KF-F' is hP/w.
-- Delta E terms have already been integrated by parts in space.
theorem source_work (k f g fp gp u : ℝ) :
    -2*gp*(u+fp) + 2*(k*f-fp)*(k*g-gp) =
    -2*gp*u + 2*k^2*f*g - 2*k*(fp*g + f*gp) := by ring

-- Homogeneous density interaction at second order.
theorem root_match {h k r f : ℝ} (hh : h ≠ 0) (hr : r = 2*h*k*f) :
    k^2*f^2 = r^2/(4*h^2) := by
  rw [hr]
  field_simp
  ring

#print axioms shift_speed
#print axioms force_rate
#print axioms hamiltonian
#print axioms fixed_volume
#print axioms shear_source
#print axioms trace_evolution
#print axioms scalar_wave
#print axioms local_response
#print axioms cancellation
#print axioms cone_flux
#print axioms source_work
#print axioms root_match
end
end ScalarField
