import Mathlib

/-!
# Pointwise algebra for spherical perfect-fluid motion

Notation: x suffix is the comoving radial derivative. The prefix d means
D_t = (1/N) ∂_t, so dRx is D_t(∂_x R), not ∂_x(D_t R).
The variables are real values and jets at a point. The differentiated mass
laws, differentiability and commutation of ordinary partial derivatives are
physical and regularity inputs. No spacetime or solution is assumed to have
been constructed by these algebraic checks.
-/
noncomputable section
namespace SphericalMotion

variable {R Rx N Nx U Ux dRx ρ p px dρ n dn μ μx B dB Γ dΓ G M dM dU : ℝ}

/-- ∂_x(N μ)=0 and p_x=n μ_x imply the radial lapse equation. -/
theorem lapse (hN : 0 < N) (he : 0 < ρ + p)
    (enthalpy : ρ + p = n * μ) (pressure : px = n * μx)
    (phase : Nx * μ + N * μx = 0) :
    Nx / N = -px / (ρ + p) := by
  rw [div_eq_div_iff hN.ne' he.ne', enthalpy, pressure]
  linear_combination n * phase

/-- Expansion of ∂_t M_x = ∂_x(∂_t M). Mixed denotes the common value.
The identities supplied are the ordinary derivatives of M_x=4πR²ρR_x
and ∂_t M = -4π N R²pU, with ∂_t R = NU. -/
theorem compatibility {mixed : ℝ} (hN : 0 < N) (hR : 0 < R) (hx : 0 < Rx)
    (cross : N * dRx = Nx * U + N * Ux)
    (mass : mixed = 4 * Real.pi * N *
      (2 * R * U * ρ * Rx + R^2 * dρ * Rx + R^2 * ρ * dRx))
    (work : mixed = -4 * Real.pi *
      (Nx * R^2 * p * U + 2 * N * R * Rx * p * U +
       N * R^2 * px * U + N * R^2 * p * Ux)) :
    (ρ + p) * (2 * U / R + dRx / Rx) + dρ + px * U / Rx = 0 := by
  have z : 4 * Real.pi * N * R * Rx *
      ((ρ + p) * (2 * U / R + dRx / Rx) + dρ + px * U / Rx) = 0 := by
    have z' : 4 * Real.pi * N *
        ((ρ + p) * (2 * U * Rx + R * dRx) + R * Rx * dρ + R * px * U) = 0 := by
      apply mul_left_cancel₀ hR.ne'
      linear_combination work - mass + 4 * Real.pi * R^2 * p * cross
    calc
      _ = 4 * Real.pi * N *
          ((ρ + p) * (2 * U * Rx + R * dRx) + R * Rx * dρ + R * px * U) := by
            field_simp
      _ = 0 := z'
  exact (mul_eq_zero.mp z).resolve_left (by positivity)

/-- Local barotropic first law and the moving-coordinate normalization. -/
theorem first_law (hn : 0 < n) (he : 0 < ρ + p)
    (enthalpy : ρ + p = n * μ) (chain : dρ = μ * dn) :
    dn / n = dρ / (ρ + p) := by
  rw [div_eq_div_iff hn.ne' he.ne', chain, enthalpy]
  ring

/-- Log derivative of Γ = 4π R² n R_x, for unit shell label density. -/
theorem geometric_rate (hR : 0 < R) (hx : 0 < Rx) (hn : 0 < n)
    (geom : Γ = 4 * Real.pi * R^2 * n * Rx)
    (product : dΓ = 4 * Real.pi *
      (2 * R * U * n * Rx + R^2 * dn * Rx + R^2 * n * dRx)) :
    dΓ / Γ = 2 * U / R + dRx / Rx + dn / n := by
  rw [geom, product]
  field_simp
  ring

theorem gamma_rate (he : 0 < ρ + p)
    (compatible : (ρ + p) * (2 * U / R + dRx / Rx) + dρ + px * U / Rx = 0)
    (first : dn / n = dρ / (ρ + p))
    (geom : dΓ / Γ = 2 * U / R + dRx / Rx + dn / n) :
    dΓ / Γ = -(px * U / Rx) / (ρ + p) := by
  rw [geom, first, eq_div_iff he.ne', add_mul, div_mul_cancel₀ _ he.ne']
  linear_combination compatible

theorem gamma_motion (hx : 0 < Rx) (hb : 0 < B) (he : 0 < ρ + p)
    (geom : Γ = Rx / B)
    (rate : dΓ / Γ = -(px * U / Rx) / (ρ + p)) :
    dΓ = -(U * px) / ((ρ + p) * B) := by
  rw [geom, div_eq_iff (div_ne_zero hx.ne' hb.ne')] at rate
  rw [rate]
  field_simp

/-- Consistency with the comoving mixed time-space equation. -/
theorem radial_scale (hN : 0 < N) (hx : 0 < Rx) (he : 0 < ρ + p)
    (cross : N * dRx = Nx * U + N * Ux)
    (clock : Nx / N = -px / (ρ + p))
    (quot : dΓ / Γ = dRx / Rx - dB / B)
    (rate : dΓ / Γ = -(px * U / Rx) / (ρ + p)) :
    dB / B = Ux / Rx := by
  have r : dRx = (Nx/N) * U + Ux := by
    field_simp
    linarith
  rw [clock] at r
  have z := quot.symm.trans rate
  rw [r] at z
  rw [← sub_eq_zero]
  have lin : ((-px / (ρ+p) * U + Ux) / Rx) =
      -(px * U / Rx) / (ρ+p) + Ux / Rx := by
    field_simp
  rw [lin] at z
  linarith only [z]

/-- Differentiated Γ² = 1 + U² - 2GM/R gives a product. One must not
cancel U on a static region. -/
theorem acceleration_product (hR : 0 < R) (_hb : 0 < B) (_he : 0 < ρ + p)
    (work : dM = -4 * Real.pi * R^2 * p * U)
    (motion : dΓ = -(U * px) / ((ρ + p) * B))
    (mass : 2 * Γ * dΓ = 2 * U * dU - 2 * G * (dM / R - M * U / R^2)) :
    U * (dU + G * M / R^2 + 4 * Real.pi * G * R * p + Γ * px / ((ρ+p) * B)) = 0 := by
  rw [work, motion] at mass
  have w : -4 * Real.pi * R^2 * p * U / R = -4 * Real.pi * R * p * U := by
    field_simp
  rw [w] at mass
  linear_combination -mass / 2

theorem acceleration (moving : U ≠ 0)
    (prod : U * (dU + G * M / R^2 + 4 * Real.pi * G * R * p +
      Γ * px / ((ρ+p) * B)) = 0) :
    dU = -(G * M) / R^2 - 4 * Real.pi * G * R * p - Γ * px / ((ρ+p) * B) := by
  rw [neg_div]
  linear_combination (mul_eq_zero.mp prod).resolve_left moving

/-- The continuous acceleration residual must vanish at every
accumulation point of moving events. This covers isolated turnarounds
but does not assume motion accumulates in a stationary region. -/
theorem turnaround {α : Type} [TopologicalSpace α] (u residual : α → ℝ)
    (smooth : Continuous residual) (prod : ∀ y, u y * residual y = 0)
    {x : α} (reach : x ∈ closure {y | u y ≠ 0}) :
    residual x = 0 := by
  have h : {y | u y ≠ 0} ⊆ {y | residual y = 0} := by
    intro y hy
    exact (mul_eq_zero.mp (prod y)).resolve_left hy
  exact closure_minimal h (isClosed_eq smooth continuous_const) reach

#print axioms lapse
#print axioms compatibility
#print axioms first_law
#print axioms geometric_rate
#print axioms gamma_rate
#print axioms gamma_motion
#print axioms radial_scale
#print axioms acceleration_product
#print axioms acceleration
#print axioms turnaround
end SphericalMotion
