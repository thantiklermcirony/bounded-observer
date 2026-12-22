import Swing
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge PhaseWindow
open Immediate MustMeet Writer ThreePorts Subtick Swing
open scoped InnerProductSpace
namespace Contrast

variable {n h R F : ℕ} {ι : Type*}
  {X : ι → Space n} {q : ι → ℝ} {p : Fin n → ℝ} {t b W a : ℝ} {i : ι}

def chance (p : Fin n → ℝ) (t : ℝ) (X : ι → Space n) (i : ι) (y : Space n) (s : ℝ) :=
  ‖⟪y,roll (cost p) (s*t) X 1 i⟫_ℂ‖^2

theorem modulate (grid : onLine p X i a t) (s : ℝ)
    (y : Space n) (z : ⟪y,X i⟫_ℂ = 0) :
    chance p t X i y s =
      ‖-↑(line s)*(wave (t*a)*⟪y,later p t X i⟫_ℂ) - gain t s * ⟪y,generator p (X i)⟫_ℂ‖^2 := by
  rw [← amplitude grid s y z,norm_mul,Subtick.unit,one_mul]
  rfl

theorem dark (grid : onLine p X i a t) (s : ℝ) (y : Space n)
    (z : ⟪y,X i⟫_ℂ = 0) (w : ⟪y,later p t X i⟫_ℂ = 0) :
    chance p t X i y s = ‖gain t s‖^2 * ‖⟪y,generator p (X i)⟫_ℂ‖^2 := by
  rw [modulate grid s y z,w,mul_zero,mul_zero,zero_sub,norm_neg,norm_mul,mul_pow]

theorem bright (grid : onLine p X i a t) (s : ℝ)
    (z : ⟪later p t X i,X i⟫_ℂ = 0) (w : ⟪later p t X i,later p t X i⟫_ℂ = 1) :
    chance p t X i (later p t X i) s = line s ^ 2 +
      ‖gain t s‖^2 * ‖⟪later p t X i,generator p (X i)⟫_ℂ‖^2 := by
  rw [modulate grid s _ z,w,mul_one]
  let c := wave (t*a)
  let u := ⟪later p t X i,generator p (X i)⟫_ℂ
  have real : (starRingEnd ℂ c * u).im = 0 := by
    simpa only [inner_smul_left] using realPart grid
  have id : starRingEnd ℂ c * c = 1 := by
    rw [mul_comm,Complex.mul_conj,Complex.normSq_eq_norm_sq,Subtick.unit]
    simp
  have aux : ‖starRingEnd ℂ c‖ = 1 := by simp [c,Subtick.unit]
  change ‖-↑(line s)*c - gain t s * u‖^2 = _
  rw [← one_mul ‖-↑(line s)*c - gain t s * u‖,← aux,← norm_mul,
    show starRingEnd ℂ c * (-↑(line s)*c - gain t s * u) =
        -↑(line s) - gain t s * (starRingEnd ℂ c * u) by
          rw [mul_sub,mul_left_comm,mul_left_comm (starRingEnd ℂ c) (gain t s),id,mul_one]]
  rw [← mul_pow,← norm_mul,← one_mul ‖gain t s * u‖,← aux,← norm_mul,
    mul_left_comm (starRingEnd ℂ c) (gain t s)]
  generalize starRingEnd ℂ c * u = x at real ⊢
  simp only [Complex.sq_norm,Complex.normSq_apply,Complex.sub_re,Complex.sub_im,
    Complex.neg_re,Complex.neg_im,Complex.ofReal_re,Complex.ofReal_im,gain,Complex.mul_re,
    Complex.mul_im,Complex.I_re,Complex.I_im,real]
  ring

end Contrast

#print axioms Contrast.modulate
#print axioms Contrast.dark
#print axioms Contrast.bright
