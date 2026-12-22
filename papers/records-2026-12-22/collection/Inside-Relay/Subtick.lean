import Slice
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge PhaseWindow
open Immediate MustMeet Writer ThreePorts
open scoped InnerProductSpace
namespace Subtick

def wave (x : ℝ) : ℂ := Complex.exp ((x:ℂ)*Complex.I)
def line (s : ℝ) := (1-cos (π*s))/2
def lead (a t s : ℝ) : ℂ :=
  ↑(1-line s) + Complex.I * ↑(sin (π*s)) * ↑(1+a*(t/π))
def gain (t s : ℝ) : ℂ := Complex.I * ↑(sin (π*s)*(t/π))

theorem unit (x : ℝ) : ‖wave x‖ = 1 := Complex.norm_exp_ofReal_mul_I x

theorem form (x : ℝ) : wave x = ↑(cos x) + Complex.I*↑(sin x) := by
  apply Complex.ext <;> simp only [wave,Complex.exp_ofReal_mul_I_re,Complex.exp_ofReal_mul_I_im, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im] <;> ring

theorem combine (u s t E : ℝ) :
    wave (s*u) * phase 1 (s*t) E = wave (s*(u-t*E)) := by
  unfold wave phase
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

def levels (a t E : ℝ) := t*(E-a) = 0 ∨ t*(E-a) = π ∨ t*(E-a) = 2*π

theorem points {t a E : ℝ} (le : a ≤ E) (ht : 0 < t) (cap : t*(E-a) ≤ 2*π)
    (eq : phase 2 t a = phase 2 t E) : levels a t E := by
  obtain ⟨r,e⟩ := integer eq
  norm_num at e
  have r0 : 0 ≤ (r:ℝ) := by
    apply nonneg_of_mul_nonneg_left _ (by positivity : 0 < 2*π)
    rw [← e]
    exact mul_nonneg (by positivity) (sub_nonneg.mpr le)
  have r1 : (r:ℝ) ≤ 2 := by
    apply le_of_mul_le_mul_right _ (by positivity : 0 < 2*π)
    linarith
  have u : (0:ℤ) ≤ r := by exact_mod_cast r0
  have v : r ≤ (2:ℤ) := by exact_mod_cast r1
  unfold levels
  interval_cases r <;> norm_num only [Int.cast_zero,Int.cast_one,Int.cast_ofNat] at e <;> first | (left; linarith) | (right; left; linarith) | (right; right; linarith)

theorem sign {a t E : ℝ} (h : levels a t E) :
    wave (t*a) * phase 1 t E = 1 ∨ wave (t*a) * phase 1 t E = -1 := by
  have id : wave (t*a)*phase 1 t E = wave (-(t*(E-a))) := by
    simpa [show t*a-t*E = -(t*(E-a)) by ring] using combine (t*a) 1 t E
  rw [id,form]
  rcases h with u|u|u <;> simp [u]

theorem interpolate {a t E : ℝ} (h : levels a t E) (s : ℝ) :
    wave (s*(t*a+π))*phase 1 (s*t) E =
    lead a t s - ↑(line s)*(wave (t*a)*phase 1 t E) - gain t s * ↑E := by
  have id : wave (t*a)*phase 1 t E = wave (-(t*(E-a))) := by
    simpa [show t*a-t*E = -(t*(E-a)) by ring] using combine (t*a) 1 t E
  rw [id,combine,show t*a+π-t*E = π-t*(E-a) by ring,form,form]
  unfold lead line gain
  have nz : (π:ℂ) ≠ 0 := by exact_mod_cast pi_ne_zero
  rcases h with u|u|u <;>
    rw [u] <;>
    simp [show π-2*π = -π by ring,mul_comm s π] <;>
    have e := congrArg Complex.ofReal u <;> push_cast at e ⊢ <;>
    field_simp <;> ring_nf <;> linear_combination (2 * Complex.I * Complex.sin (π*s)) * e

end Subtick

#print axioms Subtick.unit
#print axioms Subtick.form
#print axioms Subtick.combine
#print axioms Subtick.points
#print axioms Subtick.sign
#print axioms Subtick.interpolate
