import Mathlib

/-!
# Two tilted radial readings and a mass law

Units c_light=1. The letter c in the formulas denotes the Lorentz factor.
The future and outward vectors transform to c(u+v s), c(s+v u).
Here Γ=sR, U=uR, ρ=T(u,u), j=−T(u,s), p=T(s,s).
The mass gradients L=sM, D=uM are not divided by the sphere area A.

The selection theorem is conditional on a common additive reading
Γρ+b(Γ,U)j. Its symmetry test compares a rest state and a nonzero-current
state across geometries. It is not an inference from one physical sphere.
-/
noncomputable section
namespace RadialFrames

def tilt (c v a z : ℝ) : ℝ := c * (a + v*z)
def density (c v ρ j p : ℝ) : ℝ := c^2 * (ρ - 2*v*j + v^2*p)
def current (c v ρ j p : ℝ) : ℝ := c^2 * ((1+v^2)*j - v*(ρ+p))

variable {c v : ℝ}

theorem inverse_tilt (lor : c^2*(1-v^2)=1) (a z : ℝ) :
    tilt c (-v) (tilt c v a z) (tilt c v z a) = a := by
  unfold tilt
  linear_combination a * lor

/-- The two components of the flux covector in one finite boost. -/
theorem boost (lor : c^2*(1-v^2)=1) (Γ U ρ j p : ℝ) :
    density c v ρ j p * tilt c v Γ U + current c v ρ j p * tilt c v U Γ =
      c * ((ρ*Γ+j*U) - v*(p*U+j*Γ)) := by
  unfold density current tilt
  linear_combination c * ((ρ*Γ+j*U) - v*(p*U+j*Γ)) * lor

theorem residual (lor : c^2*(1-v^2)=1) (A L D Γ U ρ j p : ℝ) :
    tilt c v L D - A*(density c v ρ j p * tilt c v Γ U +
      current c v ρ j p * tilt c v U Γ) =
    c * ((L-A*(ρ*Γ+j*U)) + v*(D+A*(p*U+j*Γ))) := by
  rw [boost lor, tilt]
  ring

/-- The original reading and one nonzero boost test both components. -/
theorem tilted_iff (lor : c^2*(1-v^2)=1) (hc : 0 < c) (hv : v ≠ 0)
    {A L D Γ U ρ j p : ℝ} (base : L=A*(ρ*Γ+j*U)) :
    tilt c v L D = A*(density c v ρ j p * tilt c v Γ U +
      current c v ρ j p * tilt c v U Γ) ↔ D = -A*(p*U+j*Γ) := by
  rw [← sub_eq_zero, residual lor, base, sub_self, zero_add,
    mul_eq_zero, or_iff_right hc.ne', mul_eq_zero, or_iff_right hv]
  constructor <;> intro e <;> linear_combination e

theorem work_iff (lor : c^2*(1-v^2)=1) (hc : 0 < c) (hv : v ≠ 0)
    {A L D Γ U ρ p : ℝ} (base : L=A*ρ*Γ) :
    tilt c v L D = A*(density c v ρ 0 p * tilt c v Γ U +
      current c v ρ 0 p * tilt c v U Γ) ↔ D = -A*p*U := by
  have e : L=A*(ρ*Γ+0*U) := by rw [base]; ring
  simpa only [zero_mul, add_zero, mul_assoc] using
    (tilted_iff lor hc hv (D := D) (p := p) e)

/-! ## Selection within a pressure-blind linear family -/

def reading (b : ℝ → ℝ → ℝ) (Γ U ρ j : ℝ) : ℝ := ρ*Γ + j*b Γ U

def observed (b : ℝ → ℝ → ℝ) (c v Γ U ρ j p : ℝ) : ℝ :=
  reading b (tilt c v Γ U) (tilt c v U Γ) (density c v ρ j p) (current c v ρ j p)

/-- A necessary condition for the three readings to be projections of
one covector. The unknown time component cancels in the sum. -/
def pairRule (b : ℝ → ℝ → ℝ) (c v Γ U ρ j p : ℝ) : Prop :=
    observed b c v Γ U ρ j p + observed b c (-v) Γ U ρ j p =
    2*c * reading b Γ U ρ j

def gap (b : ℝ → ℝ → ℝ) (Γ U : ℝ) := b Γ U - U
def movedGap (b : ℝ → ℝ → ℝ) (c v Γ U : ℝ) :=
  gap b (tilt c v Γ U) (tilt c v U Γ)

theorem pair_of_flux (b : ℝ → ℝ → ℝ) (c v Γ U ρ j p D : ℝ)
    (a : observed b c v Γ U ρ j p = tilt c v (reading b Γ U ρ j) D)
    (d : observed b c (-v) Γ U ρ j p = tilt c (-v) (reading b Γ U ρ j) D) :
    pairRule b c v Γ U ρ j p := by
  unfold pairRule
  rw [a,d]
  unfold tilt
  ring

theorem pair_gap (lor : c^2*(1-v^2)=1) {b : ℝ → ℝ → ℝ} {Γ U ρ j p : ℝ}
    (pair : pairRule b c v Γ U ρ j p) :
    current c v ρ j p * movedGap b c v Γ U +
      current c (-v) ρ j p * movedGap b c (-v) Γ U =
      2*c*j * gap b Γ U := by
  have inv : c^2*(1-(-v)^2)=1 := by simpa using lor
  unfold pairRule observed reading at pair
  unfold movedGap gap
  linear_combination pair - boost lor Γ U ρ j p - boost inv Γ U ρ j p

/-- The same b applies to two stress states, one at rest and one moving. -/
theorem multiplier (lor : c^2*(1-v^2)=1) (hc : 0 < c) (hv : v ≠ 0)
    {b : ℝ → ℝ → ℝ} {Γ U e P ρ j p : ℝ}
    (he : e + P ≠ 0) (hj : j ≠ 0)
    (rest : pairRule b c v Γ U e 0 P)
    (flow : pairRule b c v Γ U ρ j p) :
    gap b Γ U = c*(1+v^2)*movedGap b c v Γ U ∧
    gap b Γ U = c*(1+v^2)*movedGap b c (-v) Γ U := by
  have a := pair_gap lor rest
  have d := pair_gap lor flow
  unfold current at a d
  have same : movedGap b c v Γ U = movedGap b c (-v) Γ U := by
    apply mul_left_cancel₀ (mul_ne_zero (mul_ne_zero (pow_ne_zero 2 hc.ne') hv) he)
    linear_combination -a
  rw [← same] at d ⊢
  apply and_self_iff.mpr
  apply mul_left_cancel₀ (mul_ne_zero (mul_ne_zero (by norm_num : (2:ℝ) ≠ 0) hc.ne') hj)
  linear_combination -d

/-- Only the two sample states need be available at every geometry.
One fixed speed and its opposite suffice. -/
theorem unique_flux (lor : c^2*(1-v^2)=1) (hc : 0 < c) (hv : v ≠ 0)
    {b : ℝ → ℝ → ℝ} {e P ρ j p : ℝ}
    (he : e + P ≠ 0) (hj : j ≠ 0)
    (rest : ∀ Γ U, pairRule b c v Γ U e 0 P)
    (flow : ∀ Γ U, pairRule b c v Γ U ρ j p) :
    ∀ Γ U, b Γ U = U := by
  intro Γ U
  have fwd := (multiplier lor hc hv he hj (rest Γ U) (flow Γ U)).1
  have back := (multiplier lor hc hv he hj
    (rest (tilt c v Γ U) (tilt c v U Γ)) (flow _ _)).2
  unfold movedGap at back fwd
  rw [inverse_tilt lor, inverse_tilt lor] at back
  have gt : 1 < (c * (1+v^2))^2 := by
    have hs : 1 < c^2 := by
      nlinarith only [lor, mul_pos (sq_pos_of_pos hc) (sq_pos_of_ne_zero hv)]
    rw [mul_pow]
    exact one_lt_mul_of_lt_of_le hs (one_le_pow₀ (by nlinarith))
  have z : ((c * (1+v^2))^2 - 1) * gap b Γ U = 0 := by
    linear_combination -fwd - c*(1+v^2)*back
  exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_left (sub_pos.mpr gt).ne')

#print axioms inverse_tilt
#print axioms boost
#print axioms residual
#print axioms tilted_iff
#print axioms work_iff
#print axioms pair_of_flux
#print axioms pair_gap
#print axioms multiplier
#print axioms unique_flux
end RadialFrames
