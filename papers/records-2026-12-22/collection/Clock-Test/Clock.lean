import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-!
A homogeneous Einstein clock and a rotating quantum two-level block.

x = log (L / L₀), V = L A, S = H + 2h, H = x', h = A'/(2A), w = χ'.
At c = 1/2 the rate of the discrepancy d = log(A/A₀) - 2χ is 2h - 2w.
The physical equations, smoothness and initial Bloch data are hypotheses.
The results do not claim global existence or choose a transport law.
-/

namespace ClockTest
open Real Filter
open scoped Topology
noncomputable section

/-- Eliminate the longitudinal expansion using the constraint. These inputs
include total density and total longitudinal pressure, with factors cleared. -/
theorem einstein {K H h w hp wp ρ p : ℝ}
    (constraintEq : 2*K*(h^2 + 2*H*h) = ρ)
    (longitudinal : 2*K*(2*hp + 3*h^2) = -p)
    (phase : wp = -(H+2*h)*w) :
    2*K*((2*hp-2*wp)+(H+2*h)*(2*h-2*w)) = ρ-p := by
  rw [phase, ← constraintEq]
  linear_combination longitudinal

/-- The stiff phase carries energy but cancels out of the initial acceleration.
p is now the matter force, V the volume and L the longitudinal length. -/
theorem acceleration {K H h w hp wp ρ P V E L p u : ℝ}
    (constraintEq : 2*K*(h^2 + 2*H*h) = ρ)
    (longitudinal : 2*K*(2*hp + 3*h^2) = -P)
    (phase : wp = -(H+2*h)*w) (calibration : w = h)
    (density : V*ρ = E+u) (pressure : V*P = L*p+u) :
    2*K*V*(2*hp-2*wp) = E-L*p := by
  have e := einstein constraintEq longitudinal phase
  rw [calibration] at e
  linear_combination V * e + density - pressure

/-- Characteristic polynomial of the two-by-two real symmetric block.
Its two eigenvalues are independent of the rotation angle θ. -/
theorem spectrum (g θ r : ℝ) :
    (g/2*(1+cos θ) - r)*(g/2*(1-cos θ) - r) - (g/2*sin θ)^2 =
      r*(r-g) := by
  linear_combination -(g^2/4) * Real.sin_sq_add_cos_sq θ

/-- u and z are the two real Bloch components along σₓ and σ_z. -/
def energy (Δ k x u z : ℝ) :=
  (Δ/2) * exp (-x) * (1 + (cos (k*x)*z + sin (k*x)*u))

def source (Δ k x u z : ℝ) :=
  (Δ*k/2) * exp (-x) * (cos (k*x)*u - sin (k*x)*z)

/-- At fixed state, D = E + ∂ₓE is the force-sensitive part of the source. -/
theorem variation (Δ k x u z : ℝ) :
    energy Δ k x u z + deriv (fun y => energy Δ k y u z) x =
      source Δ k x u z := by
  have h := hasDerivAt_id' x
  have hr := h.const_mul k
  have hz := ((hr.cos.mul_const z).add (hr.sin.mul_const u)).const_add 1
  have he := ((h.neg.exp.const_mul (Δ/2)).mul hz).deriv
  change deriv (fun y => energy Δ k y u z) x = _ at he
  simp only [Pi.neg_apply, Pi.add_apply] at he
  unfold energy source at *
  rw [he]
  ring

/-- In the instantaneous Gibbs orientation the source vanishes for every k. -/
theorem aligned (Δ k x t : ℝ) :
    source Δ k x (-t*sin (k*x)) (-t*cos (k*x)) = 0 ∧
    energy Δ k x (-t*sin (k*x)) (-t*cos (k*x)) = Δ/2 * exp (-x) * (1-t) := by
  unfold source energy
  constructor
  · ring
  · linear_combination -(Δ/2 * exp (-x) * t) * Real.sin_sq_add_cos_sq (k*x)

/-- Evolving with the same fixed transport convention, the initial state
commutes with the Hamiltonian. Its Bloch derivatives vanish initially. -/
theorem moving {Δ k t H : ℝ} {x u z : ℝ → ℝ}
    (x₀ : x 0 = 0) (u₀ : u 0 = 0) (z₀ : z 0 = -t)
    (hx : HasDerivAt x H 0) (hu : HasDerivAt u 0 0) (hz : HasDerivAt z 0 0) :
    HasDerivAt (fun τ => source Δ k (x τ) (u τ) (z τ)) (k^2*Δ*t*H/2) 0 := by
  have hr := hx.const_mul k
  have hb := (hr.cos.mul hu).sub (hr.sin.mul hz)
  unfold source
  convert ((hx.neg.exp.const_mul (Δ*k/2)).mul hb) using 1
  simp [x₀, u₀, z₀]
  ring

/-- A zero initial discrepancy rate and zero initial trace give zero
acceleration. The trace derivative fixes the third proper-time derivative. -/
theorem third {K : ℝ} {V S d D : ℝ → ℝ} {r : ℝ}
    (pos : 0 < 2*K*V 0)
    (vreg : DifferentiableAt ℝ V 0) (sreg : DifferentiableAt ℝ S 0)
    (d1reg : DifferentiableAt ℝ (deriv d) 0)
    (d2reg : DifferentiableAt ℝ (deriv (deriv d)) 0)
    (rate : HasDerivAt d 0 0)
    (law : ∀ᶠ τ in 𝓝 (0:ℝ), 2*K*V τ *
      (deriv (deriv d) τ + S τ * deriv d τ) = D τ)
    (initial : D 0 = 0) (hs : HasDerivAt D r 0) :
    deriv (deriv d) 0 = 0 ∧ 2*K*V 0 * deriv (deriv (deriv d)) 0 = r := by
  have hd := rate.deriv
  have h0 := law.self_of_nhds
  rw [initial, hd, mul_zero, add_zero] at h0
  have zero := (mul_eq_zero.mp h0).resolve_left pos.ne'
  have hl := (vreg.hasDerivAt.const_mul (2*K)).mul
    (d2reg.hasDerivAt.add (sreg.hasDerivAt.mul d1reg.hasDerivAt))
  have ht := hl.unique (hs.congr_of_eventuallyEq law)
  refine ⟨zero, ?_⟩
  simpa [hd, zero] using ht

/-- Same equilibrium spectrum, but a k-dependent third derivative.
Compare k = 0 to any nonzero k with positive Δ, t and H. -/
theorem cubic {Δ k t H K : ℝ} {x u z V S d : ℝ → ℝ}
    (x₀ : x 0 = 0) (u₀ : u 0 = 0) (z₀ : z 0 = -t)
    (hx : HasDerivAt x H 0) (hu : HasDerivAt u 0 0) (hz : HasDerivAt z 0 0)
    (pos : 0 < 2*K*V 0)
    (vreg : DifferentiableAt ℝ V 0) (sreg : DifferentiableAt ℝ S 0)
    (d1reg : DifferentiableAt ℝ (deriv d) 0)
    (d2reg : DifferentiableAt ℝ (deriv (deriv d)) 0)
    (rate : HasDerivAt d 0 0)
    (law : ∀ᶠ τ in 𝓝 (0:ℝ), 2*K*V τ *
      (deriv (deriv d) τ + S τ * deriv d τ) = source Δ k (x τ) (u τ) (z τ)) :
    deriv (deriv d) 0 = 0 ∧
      deriv (deriv (deriv d)) 0 = k^2*Δ*t*H / (4*K*V 0) := by
  obtain ⟨ha, hj⟩ := third (D := fun τ => source Δ k (x τ) (u τ) (z τ))
    pos vreg sreg d1reg d2reg rate law (by simp [source, x₀, u₀])
    (moving x₀ u₀ z₀ hx hu hz)
  refine ⟨ha, (eq_div_iff (show 4*K*V 0 ≠ 0 by linarith only [pos])).mpr ?_⟩
  linear_combination 2 * hj

end
end ClockTest

#print axioms ClockTest.einstein
#print axioms ClockTest.acceleration
#print axioms ClockTest.spectrum
#print axioms ClockTest.variation
#print axioms ClockTest.aligned
#print axioms ClockTest.moving
#print axioms ClockTest.third
#print axioms ClockTest.cubic

