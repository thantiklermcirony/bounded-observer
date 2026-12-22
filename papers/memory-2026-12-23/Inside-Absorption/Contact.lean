import Mathlib

noncomputable section
open scoped InnerProductSpace
namespace Contact

variable {M : Type*} [NormedAddCommGroup M] [InnerProductSpace ℂ M]

/-- x,y are the 02 and 20 input vectors in the pointer. z is the
11 vector with phase -i and scale sqrt 2. Squared norms below include
the corresponding output denominators. -/
def hit (x y : M) := ‖x+y‖^2 / 2
def miss (x y z : M) := (‖z+(x-y)‖^2+‖z-(x-y)‖^2)/4

theorem rest (x y z : M) :
    miss x y z = ‖z‖^2/2 + ‖x-y‖^2/2 := by
  unfold miss
  rw [parallelogram_law_with_norm ℂ]
  ring

theorem all (x y z : M) : hit x y + miss x y z = ‖x‖^2 + ‖y‖^2 + ‖z‖^2/2 := by
  rw [rest]
  unfold hit
  linarith [parallelogram_law_with_norm ℂ x y]

theorem cross (x y : M) :
    hit x y = (‖x‖^2+‖y‖^2)/2 + (⟪x,y⟫_ℂ).re := by
  unfold hit
  rw [norm_add_sq (𝕜 := ℂ)]
  change (‖x‖^2 + 2 * (⟪x,y⟫_ℂ).re + ‖y‖^2)/2 = _
  ring

theorem tagged (x y z : M) (orth : ⟪x,y⟫_ℂ = 0) :
    hit x y = (‖x‖^2+‖y‖^2)/2 ∧
    miss x y z = (‖x‖^2+‖y‖^2)/2 + ‖z‖^2/2 := by
  have a := cross x y
  rw [orth,Complex.zero_re,add_zero] at a
  exact ⟨a,by linarith [all x y z]⟩

theorem twoPhases (x y : M) :
    (hit x y = (‖x‖^2+‖y‖^2)/2 ∧
     hit x (Complex.I • y) = (‖x‖^2+‖Complex.I • y‖^2)/2) ↔ ⟪x,y⟫_ℂ = 0 := by
  rw [cross,cross,inner_smul_right,Complex.mul_re,Complex.I_re,Complex.I_im]
  constructor
  · rintro ⟨a,b⟩
    apply Complex.ext
    · rw [Complex.zero_re]
      linarith
    · rw [Complex.zero_im]
      linarith
  · intro h
    simp [h]

theorem visibility (x y : M) {q : ℝ}
    (bound : ‖⟪x,y⟫_ℂ‖ ≤ q * ((‖x‖^2 + ‖y‖^2)/2)) :
    |hit x y - (‖x‖^2+‖y‖^2)/2| ≤ q * ((‖x‖^2 + ‖y‖^2)/2) := by
  rw [cross,add_sub_cancel_left]
  exact (Complex.abs_re_le_norm _).trans bound

end Contact

#print axioms Contact.rest
#print axioms Contact.all
#print axioms Contact.cross
#print axioms Contact.tagged
#print axioms Contact.twoPhases
#print axioms Contact.visibility
