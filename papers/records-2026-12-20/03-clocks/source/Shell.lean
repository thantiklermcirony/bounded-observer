import Mathlib

/-!
# Local identities for moving spherical shells

The face coefficients are matched independently of velocity. This is stronger
than equality of instantaneous power at a face that happens to be at rest.
The derivative results are conditional on the listed evolution laws.
-/

noncomputable section
namespace MovingShell

def theta (A aL aR pL pR : ℝ) := A * (pL - pR) / (aL + aR)
def pressure (aL aR pL pR : ℝ) := (aR * pL + aL * pR) / (aL + aR)

def matchFace (A aL aR pL pR Θ P : ℝ) : Prop :=
  aL * Θ = A * (pL - P) ∧ aR * Θ = A * (P - pR)

theorem face_iff {A aL aR : ℝ} (hA : 0 < A) (hl : 0 < aL) (hr : 0 ≤ aR)
    (pL pR Θ P : ℝ) :
    matchFace A aL aR pL pR Θ P ↔
      Θ = theta A aL aR pL pR ∧ P = pressure aL aR pL pR := by
  have den : 0 < aL + aR := by positivity
  unfold matchFace theta pressure
  constructor
  · rintro ⟨l, r⟩
    constructor
    · apply (eq_div_iff den.ne').mpr
      linear_combination l + r
    · apply (eq_div_iff den.ne').mpr
      apply mul_left_cancel₀ hA.ne'
      linear_combination aR * l - aL * r
  · rintro ⟨rfl, rfl⟩
    constructor <;> field_simp <;> ring

theorem unique_face {A aL aR : ℝ} (hA : 0 < A) (hl : 0 < aL) (hr : 0 ≤ aR)
    (pL pR : ℝ) : ∃! z : ℝ × ℝ, matchFace A aL aR pL pR z.1 z.2 := by
  refine ⟨(theta A aL aR pL pR, pressure aL aR pL pR),
    (face_iff hA hl hr pL pR _ _).mpr ⟨rfl, rfl⟩, ?_⟩
  rintro ⟨t, q⟩ eqn
  exact Prod.ext ((face_iff hA hl hr pL pR t q).mp eqn).1
    ((face_iff hA hl hr pL pR t q).mp eqn).2

/-- Left and right now denote the two faces of one cell. At the left face
this cell is on the right, and conversely at the right face. -/
theorem cell_cancel {a p AL AR PL PR θL θR dRL dRR dΓL dΓR dML dMR dE : ℝ}
    (left : a * θL = AL * (PL - p)) (right : a * θR = AR * (p - PR))
    (gl : dΓL = θL * dRL) (gr : dΓR = θR * dRR)
    (ml : dML = -AL * PL * dRL) (mr : dMR = -AR * PR * dRR)
    (energy : dE = a * (dΓR + dΓL) - p * (AR * dRR - AL * dRL)) :
    dMR - dML - dE = 0 := by
  rw [energy, gl, gr, ml, mr]
  linear_combination -dRL * left - dRR * right

theorem cell_derivative {t : ℝ} {ML MR E : ℝ → ℝ}
    {a p AL AR PL PR θL θR dRL dRR dΓL dΓR dML dMR dE : ℝ}
    (hML : HasDerivAt ML dML t) (hMR : HasDerivAt MR dMR t) (hE : HasDerivAt E dE t)
    (left : a * θL = AL * (PL - p)) (right : a * θR = AR * (p - PR))
    (gl : dΓL = θL * dRL) (gr : dΓR = θR * dRR)
    (ml : dML = -AL * PL * dRL) (mr : dMR = -AR * PR * dRR)
    (energy : dE = a * (dΓR + dΓL) - p * (AR * dRR - AL * dRL)) :
    HasDerivAt (fun s => MR s - ML s - E s) 0 t :=
  ((hMR.sub hML).sub hE).congr_deriv (cell_cancel left right gl gr ml mr energy)

/-- The reverse implication loses the acceleration precisely at U=0. -/
theorem mass_rate_iff {G A P N Θ R Γ U M dR dΓ dU dM : ℝ} (hr : R ≠ 0)
    (turn : dΓ = Θ * dR) (speed : dR = N * U) (work : dM = -A * P * dR) :
    2 * Γ * dΓ - 2 * U * dU + 2 * G * (dM * R - M * dR) / R^2 = 0 ↔
      U = 0 ∨ dU = N * (Γ * Θ - G * M / R^2 - G * A * P / R) := by
  have factor : 2 * Γ * dΓ - 2 * U * dU + 2 * G * (dM * R - M * dR) / R^2 =
      -2 * (U * (dU - N * (Γ * Θ - G * M / R^2 - G * A * P / R))) := by
    rw [turn, work, speed]
    field_simp
    ring
  rw [factor, mul_eq_zero, or_iff_right (by norm_num : (-2 : ℝ) ≠ 0),
    mul_eq_zero, sub_eq_zero]

/-- The differentiated mass relation cancels even at U=0. No division by
velocity or radial slope is used. The radius must be nonzero. -/
theorem mass_cancel {G A P N Θ R Γ U M dR dΓ dU dM : ℝ} (hr : R ≠ 0)
    (turn : dΓ = Θ * dR) (speed : dR = N * U)
    (acc : dU = N * (Γ * Θ - G * M / R^2 - G * A * P / R))
    (work : dM = -A * P * dR) :
    2 * Γ * dΓ - 2 * U * dU + 2 * G * (dM * R - M * dR) / R^2 = 0 := by
  exact (mass_rate_iff (G := G) (M := M) (Γ := Γ) (dU := dU) hr turn speed work).mpr
    (Or.inr acc)

theorem mass_derivative {G A P N Θ t dR dΓ dU dM : ℝ} {R Γ U M : ℝ → ℝ}
    (hr : R t ≠ 0) (hR : HasDerivAt R dR t) (hΓ : HasDerivAt Γ dΓ t)
    (hU : HasDerivAt U dU t) (hM : HasDerivAt M dM t)
    (turn : dΓ = Θ * dR) (speed : dR = N * U t)
    (acc : dU = N * (Γ t * Θ - G * M t / (R t)^2 - G * A * P / R t))
    (work : dM = -A * P * dR) :
    HasDerivAt (fun s => Γ s ^ 2 - 1 - U s ^ 2 + 2 * G * M s / R s) 0 t := by
  refine ((((hΓ.pow 2).sub_const 1).sub (hU.pow 2)).add
    ((hM.const_mul (2 * G)).div hR hr)).congr_deriv ?_
  simp only [Nat.cast_ofNat, Nat.reduceSub, pow_one]
  linear_combination mass_cancel hr turn speed acc work

#print axioms face_iff
#print axioms unique_face
#print axioms cell_cancel
#print axioms cell_derivative
#print axioms mass_rate_iff
#print axioms mass_cancel
#print axioms mass_derivative

end MovingShell
