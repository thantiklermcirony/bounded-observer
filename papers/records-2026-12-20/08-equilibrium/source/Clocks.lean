import Mathlib

/-!
# Co-moving beats and canonical Fisher calibration

For a dispersion centred at zero momentum, write H for the positive energy,
m for the rest energy and q for the squared speed in the clock metric.
The phase rate evaluated along the packet is H − H q. The mass shell,
kinematic interpretation of the phase, and the two integration by parts
identities used below are inputs.
-/

namespace ThermalClocks

variable {H m q : ℝ}

theorem phase_squared (shell : H ^ 2 * (1 - q) = m ^ 2) :
    (H - H * q) ^ 2 = m ^ 2 * (1 - q) := by
  rw [← shell]
  ring

theorem phase_positive (energy : 0 < H) (mass : 0 < m)
    (shell : H ^ 2 * (1 - q) = m ^ 2) :
    0 < H - H * q := by
  apply pos_of_mul_pos_right _ energy.le
  calc
    0 < m ^ 2 := by positivity
    _ = H ^ 2 * (1 - q) := shell.symm
    _ = H * (H - H * q) := by ring

theorem phase_formula (energy : 0 < H) (mass : 0 < m)
    (shell : H ^ 2 * (1 - q) = m ^ 2) :
    H - H * q = m * Real.sqrt (1 - q) := by
  have eq := congrArg Real.sqrt (phase_squared shell)
  rw [Real.sqrt_sq (phase_positive energy mass shell).le,
    Real.sqrt_mul (sq_nonneg m), Real.sqrt_sq mass.le] at eq
  exact eq

/-- The difference of the two phase rates, in units of the rest beat.
The packets have the same speed and distinct rest energies. -/
theorem beat_ratio {H₁ H₂ m₁ m₂ : ℝ}
    (e₁ : 0 < H₁) (e₂ : 0 < H₂) (a : 0 < m₁) (b : 0 < m₂)
    (different : m₂ ≠ m₁)
    (s₁ : H₁ ^ 2 * (1 - q) = m₁ ^ 2) (s₂ : H₂ ^ 2 * (1 - q) = m₂ ^ 2) :
    ((H₂ - H₂ * q) - (H₁ - H₁ * q)) / (m₂ - m₁) = Real.sqrt (1 - q) := by
  rw [phase_formula e₂ b s₂, phase_formula e₁ a s₁]
  apply (div_eq_iff (sub_ne_zero.mpr different)).2
  ring

variable {β μ g A B : ℝ}

/-- In a fixed direction u, g is its squared clock norm, μ is mean energy,
A is the mean of (p · u)(v · g_C u), B is the mean of (p · u)².
The centred canonical drift score is β(p · u) at rest.
The two inputs are the integrated derivative identities for p · u
and H(p · u), using H v = C p in the second. -/
theorem canonical_fisher (first : β * A = g) (second : β * B = μ * g + A) :
    β ^ 2 * B = (1 + β * μ) * g := by
  linear_combination first + β * second

theorem canonical_normalization (temp : 0 < β) (mean : 0 ≤ μ)
    (first : β * A = g) (second : β * B = μ * g + A) :
    β ^ 2 * B / (1 + β * μ) = g := by
  rw [canonical_fisher first second, mul_div_cancel_left₀]
  positivity

#print axioms phase_squared
#print axioms phase_positive
#print axioms phase_formula
#print axioms beat_ratio
#print axioms canonical_fisher
#print axioms canonical_normalization

end ThermalClocks
