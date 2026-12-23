import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The contact ansatz and the disjoint-probe cancellation equation are inputs.
All derivatives are ordinary real derivatives at the specified energies.
The interval need not be open, and no independent derivative of h is assumed.
-/
namespace ContactSelection
noncomputable section
open scoped Topology

def rate (F : ℝ → ℝ) (x : ℝ) : ℝ := (deriv F x)⁻¹

variable {F h : ℝ → ℝ} {I : Set ℝ} {E H κ β ε : ℝ}

/-- A single nondegenerate probe pair at this energy suffices. -/
theorem curvature {A B D : ℝ} (hm : A*B ≠ 0)
    (hc : (D + κ/(2*H^3)) * (A*B) = 0) :
    D = -κ/(2*H^3) := by
  have z := (mul_eq_zero.mp hc).resolve_right hm
  rw [neg_div]
  exact eq_neg_of_add_eq_zero_left z

theorem rate_at (hf : HasDerivAt F (1/H) E) : rate F E = H := by
  simp [rate, hf.deriv]

/-- Derive h' by inverting F' where the rate is positive. -/
theorem rate_derivative (hp : 0 < H) (hf : HasDerivAt F (1/H) E)
    (hg : DifferentiableAt ℝ (deriv F) E) :
    HasDerivAt (rate F) (-deriv (deriv F) E * H^2) E := by
  have hn : deriv F E ≠ 0 := by rw [hf.deriv]; exact one_div_ne_zero hp.ne'
  have hd := hg.hasDerivAt.inv hn
  rw [hf.deriv] at hd
  rw [show -deriv (deriv F) E * H^2 = -deriv (deriv F) E / (1/H)^2 by field_simp]
  exact hd

theorem square_derivative (hp : 0 < H) (hf : HasDerivAt F (1/H) E)
    (hg : DifferentiableAt ℝ (deriv F) E) :
    HasDerivAt (fun x => rate F x ^ 2) (-2*H^3 * deriv (deriv F) E) E := by
  convert (rate_derivative hp hf hg).fun_pow 2 using 1
  rw [rate_at hf]
  norm_num
  ring

/-- Pointwise slope of the inverse-square response at a tested energy. -/
theorem selected_slope {A B : ℝ} (hp : 0 < H) (hf : HasDerivAt F (1/H) E)
    (hg : DifferentiableAt ℝ (deriv F) E)
    (hm : A*B ≠ 0) (hc : (deriv (deriv F) E + κ/(2*H^3))*(A*B) = 0) :
    HasDerivAt (fun x => rate F x ^ 2) κ E := by
  have d := square_derivative hp hf hg
  rw [curvature hm hc] at d
  convert d using 1
  field_simp

/-- A uniform error bound on the scaled cancellation residual controls
the deviation from the affine squared rate over the full interval. -/
theorem stability (hi : Convex ℝ I) (hz : 0 ∈ I) (he : E ∈ I)
    (hp : ∀ x ∈ I, 0 < h x) (hf : ∀ x ∈ I, HasDerivAt F (1/h x) x)
    (hg : ∀ x ∈ I, DifferentiableAt ℝ (deriv F) x)
    (herr : ∀ x ∈ I, |2*h x^3 * (deriv (deriv F) x + κ/(2*h x^3))| ≤ ε) :
    |h E^2 - κ*E - h 0^2| ≤ ε * |E| := by
  let g := fun x => rate F x ^ 2 - κ*x
  let d := fun x => -(2*h x^3 * (deriv (deriv F) x + κ/(2*h x^3)))
  have hd : ∀ x ∈ I, HasDerivWithinAt g (d x) I x := by
    intro x hx
    have hpos := hp x hx
    apply HasDerivAt.hasDerivWithinAt
    convert (square_derivative hpos (hf x hx) (hg x hx)).fun_sub
      (hasDerivAt_const_mul (x := x) κ) using 1
    dsimp [d]
    field_simp
    ring
  have bd : ∀ x ∈ I, ‖d x‖ ≤ ε := by
    intro x hx
    simpa only [d, Real.norm_eq_abs, abs_neg] using herr x hx
  have result := hi.norm_image_sub_le_of_norm_hasDerivWithin_le hd bd hz he
  simpa only [g, rate_at (hf E he), rate_at (hf 0 hz), Real.norm_eq_abs,
    mul_zero, sub_zero] using result

/-- The pair can depend on energy. The coefficient κ must be common. -/
theorem selection (hi : Convex ℝ I) (hz : 0 ∈ I) (he : E ∈ I)
    (hp : ∀ x ∈ I, 0 < h x) (hf : ∀ x ∈ I, HasDerivAt F (1/h x) x)
    (hg : ∀ x ∈ I, DifferentiableAt ℝ (deriv F) x)
    (hc : ∀ x ∈ I, ∃ A B : ℝ, A*B ≠ 0 ∧
      (deriv (deriv F) x + κ/(2*h x^3)) * (A*B) = 0) :
    h E^2 = h 0^2 + κ*E ∧ κ*(F E - F 0) = 2*(h E - h 0) := by
  have hd : ∀ x ∈ I, deriv (deriv F) x = -κ/(2*h x^3) := by
    intro x hx
    obtain ⟨A, B, hm, hc'⟩ := hc x hx
    exact curvature hm hc'
  constructor
  · have bound := stability (κ := κ) (ε := 0) hi hz he hp hf hg (by
      intro x hx
      simp [hd x hx, neg_div])
    rw [zero_mul, abs_nonpos_iff] at bound
    linarith
  · let g := fun x => κ * F x - 2 * rate F x
    have hzero : ∀ x ∈ I, HasDerivWithinAt g ((fun _ => (0:ℝ)) x) I x := by
      intro x hx
      have hpos := hp x hx
      apply HasDerivAt.hasDerivWithinAt
      convert ((hf x hx).const_mul κ).fun_sub
        ((rate_derivative hpos (hf x hx) (hg x hx)).const_mul 2) using 1
      rw [hd x hx]
      field_simp
      ring
    have result := hi.norm_image_sub_le_of_norm_hasDerivWithin_le hzero
      (C := 0) (by simp) hz he
    simp only [g, rate_at (hf E he), rate_at (hf 0 hz), zero_mul, Real.norm_eq_abs,
      abs_nonpos_iff] at result
    linarith

/-- A formula that also determines the response at κ = 0. -/
theorem response_secant (hi : Convex ℝ I) (hz : 0 ∈ I) (he : E ∈ I)
    (hp : ∀ x ∈ I, 0 < h x) (hf : ∀ x ∈ I, HasDerivAt F (1/h x) x)
    (laws : ∀ x ∈ I, h x^2 = h 0^2 + κ*x ∧ κ*(F x - F 0) = 2*(h x - h 0)) :
    F E - F 0 = 2*E / (h E + h 0) := by
  have hh := hp 0 hz
  apply (eq_div_iff (add_pos (hp E he) hh).ne').mpr
  by_cases hk : κ = 0
  · have heq : ∀ x ∈ I, h x = h 0 := by
      intro x hx
      have eq := (laws x hx).2
      rw [hk, zero_mul] at eq
      linarith
    let g := fun x => F x - (1/h 0)*x
    have hd : ∀ x ∈ I, HasDerivWithinAt g ((fun _ => (0:ℝ)) x) I x := by
      intro x hx
      have d := (hf x hx).fun_sub (hasDerivAt_const_mul (x := x) (1/h 0))
      rw [heq x hx, sub_self] at d
      exact d.hasDerivWithinAt
    have result := hi.norm_image_sub_le_of_norm_hasDerivWithin_le hd
      (C := 0) (by simp) hz he
    simp only [g, zero_mul, mul_zero, sub_zero, Real.norm_eq_abs, abs_nonpos_iff] at result
    rw [heq E he]
    field_simp at result
    linarith
  · apply mul_left_cancel₀ hk
    rw [← mul_assoc, (laws E he).2]
    linarith only [(laws E he).1]

/-- A quadratic correction produces an exact residual even if the two
laws agree in value and slope at launch. Only local agreement is needed. -/
theorem quadratic_residual {h₀ : ℝ} (hp : 0 < H)
    (hf : HasDerivAt F (1/H) E) (hg : DifferentiableAt ℝ (deriv F) E)
    (hq : ∀ᶠ x in 𝓝 E, rate F x ^ 2 = h₀^2 + κ*x + β*x^2) :
    deriv (deriv F) E + κ/(2*H^3) = -(β*E)/H^3 := by
  have poly := ((hasDerivAt_const E (h₀^2)).fun_add
    (hasDerivAt_const_mul (x := E) κ)).fun_add (((hasDerivAt_id' E).fun_pow 2).const_mul β)
  have hder := (square_derivative hp hf hg).unique (poly.congr_of_eventuallyEq hq)
  norm_num at hder
  field_simp
  linarith

theorem quadratic_fails {D A B : ℝ} (hp : 0 < H) (he : β*E ≠ 0)
    (hm : A*B ≠ 0) (hr : D + κ/(2*H^3) = -(β*E)/H^3) :
    (D + κ/(2*H^3))*(A*B) ≠ 0 := by
  rw [hr]
  exact mul_ne_zero (div_ne_zero (neg_ne_zero.mpr he) (pow_ne_zero _ hp.ne')) hm

#print axioms curvature
#print axioms rate_at
#print axioms rate_derivative
#print axioms square_derivative
#print axioms selected_slope
#print axioms stability
#print axioms selection
#print axioms response_secant
#print axioms quadratic_residual
#print axioms quadratic_fails
end
end ContactSelection
