import Mathlib

/-!
# Static perfect fluid and a radial residual

The conformal volume factor, the barotropic equation of state, the
stationarity of the redshifted chemical potential and the radial divergence
equation are hypotheses. This file verifies scalar calculus, including
regularity at the center. No tensor geometry is formalized here.
-/
noncomputable section
open Set Filter Topology
namespace StaticRadial

/-- Coordinate energy under a change in conformal factor at fixed
coordinate particle density. Pressure p = n ε'(n) - ε(n). -/
theorem energy_response (e : ℝ → ℝ) (b z μ : ℝ) (hz : 0 < z)
    (he : HasDerivAt e μ (b / z^6)) :
    HasDerivAt (fun t => t^6 * e (b / t^6))
      (-6 * z^5 * (b / z^6 * μ - e (b / z^6))) z := by
  have hz6 := hasDerivAt_pow 6 z
  have hd := (hasDerivAt_const z b).fun_div hz6 (pow_ne_zero _ hz.ne')
  refine (hz6.mul (he.comp z hd)).congr_deriv ?_
  simp only [Function.comp_apply]
  norm_num
  field_simp
  ring

def pressure (n μ e : ℝ → ℝ) (r : ℝ) : ℝ := n r * μ r - e (n r)

/-- A locally constant redshifted chemical potential implies the
hydrostatic equation at the point. -/
theorem hydrostatic (n μ e N : ℝ → ℝ) {r dn dμ dN C : ℝ}
    (hn : HasDerivAt n dn r) (hm : HasDerivAt μ dμ r)
    (he : HasDerivAt e (μ r) (n r))
    (hN : HasDerivAt N dN r) (pos : 0 < N r)
    (stationary : ∀ᶠ x in 𝓝 r, N x * μ x = C) :
    HasDerivAt (pressure n μ e)
      (-(e (n r) + pressure n μ e r) * (dN / N r)) r := by
  have hconst : HasDerivAt (fun x => N x * μ x) 0 r :=
    (hasDerivAt_const r C).congr_of_eventuallyEq stationary
  have h : dN * μ r + N r * dμ = 0 := (hN.mul hm).unique hconst
  refine ((hn.mul hm).sub (he.comp r hn)).congr_deriv ?_
  unfold pressure
  field_simp
  linear_combination n r * h

def flux (N R q : ℝ → ℝ) (r : ℝ) : ℝ := N r * R r ^ 3 * q r

theorem flux_deriv (N R q : ℝ → ℝ) {r dN dR : ℝ}
    (hN : HasDerivAt N dN r) (hR : HasDerivAt R dR r)
    (pn : 0 < N r) (pr : 0 < R r)
    (ode : HasDerivAt q (-(dN / N r + 3 * dR / R r) * q r) r) :
    HasDerivAt (flux N R q) 0 r := by
  refine (((hN.mul (hR.pow 3)).mul ode)).congr_deriv ?_
  simp only [Pi.pow_apply]
  norm_num
  field_simp
  ring

/-- If the flux extends continuously to zero at a regular center,
the trace-free spatial residual vanishes at every positive radius. -/
theorem regular_center (N R q : ℝ → ℝ) {B : ℝ}
    (center : ContinuousWithinAt (flux N R q) (Ici 0) 0)
    (zero : flux N R q 0 = 0)
    (pos : ∀ r ∈ Ioo 0 B, 0 < N r ∧ 0 < R r)
    (eq : ∀ r ∈ Ioo 0 B, ∃ dN dR, HasDerivAt N dN r ∧ HasDerivAt R dR r ∧
      HasDerivAt q (-(dN / N r + 3 * dR / R r) * q r) r) :
    ∀ r ∈ Ioo 0 B, q r = 0 := by
  have flat : ∀ x ∈ Ioo 0 B, HasDerivAt (flux N R q) 0 x := by
    intro x hx
    obtain ⟨_, _, hN, hR, ode⟩ := eq x hx
    exact flux_deriv N R q hN hR (pos x hx).1 (pos x hx).2 ode
  intro r hr
  have cont : ContinuousOn (flux N R q) (Icc 0 r) := by
    intro y hy
    rcases hy.1.eq_or_lt with h | h
    · subst y
      exact center.mono (fun _ hm => hm.1)
    · exact (flat y ⟨h, hy.2.trans_lt hr.2⟩).continuousAt.continuousWithinAt
  obtain ⟨x, _, hx⟩ := exists_hasDerivAt_eq_slope (flux N R q) (fun _ => 0) hr.1 cont
    (fun y hy => flat y ⟨hy.1, hy.2.trans hr.2⟩)
  rw [zero, sub_zero, sub_zero] at hx
  have h : flux N R q r = 0 := by
    simpa using (div_eq_iff hr.1.ne').mp hx.symm
  exact (mul_eq_zero.mp h).resolve_left
    (mul_ne_zero (pos r hr).1.ne' (pow_ne_zero 3 (pos r hr).2.ne'))

#print axioms energy_response
#print axioms hydrostatic
#print axioms flux_deriv
#print axioms regular_center
end StaticRadial
