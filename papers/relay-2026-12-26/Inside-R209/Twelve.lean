import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Twelve
noncomputable section

-- Inverse Fourier coefficients at steps 3 and 6 for twelve residues.
def third (b d f : ℝ) := (2*b - 2*d + f)/12
def sixth (a b c d e f : ℝ) := (2*a - 2*b + 2*c - 2*d + 2*e - f)/12

theorem six_identity (b d f : ℝ) : f - 2 * (d-b) = 12 * third b d f := by
  unfold third
  ring

theorem five_identity (a b c d e f : ℝ) :
    e - (2*d-c-a) = 6 * (third b d f + sixth a b c d e f) := by
  unfold third sixth
  ring

theorem six_bound {b d f : ℝ} (h : 0 ≤ third b d f) : 2 * (d-b) ≤ f := by
  linarith only [six_identity b d f,h]

theorem five_bound {a b c d e f : ℝ} (h : 0 ≤ third b d f)
    (h' : 0 ≤ sixth a b c d e f) : 2*d-c-a ≤ e := by
  linarith only [five_identity a b c d e f,h,h']

theorem nominal {e f : ℝ} (h : 0 ≤ third (1.3626^2) (1.7385^2) f)
    (h' : 0 ≤ sixth 1 (1.3626^2) (1.5920^2) (1.7385^2) e f) :
    2.51030 ≤ e ∧ 2.33140 ≤ f := by
  constructor
  · linarith only [five_bound h h']
  · linarith only [six_bound h]

theorem with_errors {b c d e f : ℝ}
    (hb : b ≤ (1.3626+3*0.0019)^2)
    (hc : c ≤ (1.5920+3*0.0030)^2)
    (hd : (1.7385-3*0.0052)^2 ≤ d)
    (h : 0 ≤ third b d f) (h' : 0 ≤ sixth 1 b c d e f) :
    2.37356 ≤ e ∧ 2.19227 ≤ f := by
  constructor
  · linarith only [five_bound h h', hc, hd]
  · linarith only [six_bound h, hb, hd]

theorem damage {b d f δ : ℝ} (h : f ≤ 2*(d-b) - δ) :
    third b d f ≤ -δ / 12 := by
  linarith only [h, six_identity b d f]

end
end Twelve

#print axioms Twelve.six_identity
#print axioms Twelve.five_identity
#print axioms Twelve.six_bound
#print axioms Twelve.five_bound
#print axioms Twelve.nominal
#print axioms Twelve.with_errors
#print axioms Twelve.damage
