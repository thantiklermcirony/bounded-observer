import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace Null
noncomputable section

def den (x z : ℝ) := (1+x^2)^2*(1+z^2)
def forward (x z h k : ℝ) :=
  1/4 + 3*z*(z-2*h*k*x)/(4*(1+x^2)*(1+z^2))
def backward (x z h k : ℝ) :=
  1/4 + 3*x*(2*h^2*x*(1-z^2)+2*h*k*z*(x^2-1)+x*(z^2+2))/(4*den x z)
def witness (x z h k : ℝ) :=
  2*x^2*(1-h^2)*(1+z^2) + 4*x^2*h^2*(1-k^2) + (z-2*h*k*x)^2

theorem one_coin (x z h k : ℝ) :
    (forward x z h k + backward x z h k)/2 =
      1/4 + 3*witness x z h k/(8*den x z) := by
  unfold forward backward witness den
  field_simp
  ring

theorem lower {x z h k : ℝ} (hh : h^2 ≤ 1) (hk : k^2 ≤ 1) :
    0 ≤ witness x z h k := by
  have h1 := sub_nonneg.mpr hh
  have h2 := sub_nonneg.mpr hk
  unfold witness
  positivity

theorem sharp {x z h k : ℝ} (hx : 0 < x) (hz : 0 ≤ z) (hh : h^2 ≤ 1) (hk : k^2 ≤ 1) :
    witness x z h k = 0 ↔ z = 2*x ∧ h^2 = 1 ∧ k = h := by
  constructor
  · intro hw
    unfold witness at hw
    have a := sub_nonneg.mpr hh
    have b := sub_nonneg.mpr hk
    have h1 : 0 ≤ 2*x^2*(1-h^2)*(1+z^2) := by positivity
    have h2 : 0 ≤ 4*x^2*h^2*(1-k^2) := by positivity
    have h3 := sq_nonneg (z-2*h*k*x)
    have he : h^2 = 1 := by
      by_contra ne
      have t := sub_pos.mpr (lt_of_le_of_ne hh ne)
      have : 0 < 2*x^2*(1-h^2)*(1+z^2) := by positivity
      linarith
    have ke : k^2 = 1 := by
      by_contra ne
      have t := sub_pos.mpr (lt_of_le_of_ne hk ne)
      have hs : 0 < h^2 := by linarith
      have : 0 < 4*x^2*h^2*(1-k^2) := by positivity
      linarith
    have eq : z-2*h*k*x = 0 := sq_eq_zero_iff.mp (by linarith)
    have same : k = h := by
      have signs : (k-h)*(k+h) = 0 := by nlinarith
      rcases mul_eq_zero.mp signs with a1|a1
      · exact sub_eq_zero.mp a1
      · rw [show k = -h by linarith] at eq
        nlinarith [congrArg (fun t => t*x) he]
    rw [same] at eq
    exact ⟨by nlinarith [congrArg (fun t => t*x) he],he,same⟩
  · rintro ⟨rfl,he,ke⟩
    subst k
    unfold witness
    rw [he,show 2*h*h*x=2*h^2*x by ring,he]
    ring

theorem one_record {x z h k gain : ℝ} (hx : 0 < x) (hz : 0 ≤ z)
    (hh : h^2 ≤ 1) (hk : k^2 ≤ 1) (hg : 0 < gain) :
    1/4 + gain*((forward x z h k + backward x z h k)/2 - 1/4) = 1/4 ↔
      z = 2*x ∧ h^2 = 1 ∧ k = h := by
  rw [one_coin,← sharp hx hz hh hk]
  have hd : 0 < den x z := by unfold den; positivity
  simp [mul_eq_zero, hg.ne', div_eq_zero_iff,hd.ne']

theorem finite_error {x z h k : ℝ} (hk : k^2 ≤ 1) :
    3*x^2*(1-h^2) ≤
      4*(1+x^2)^2*((forward x z h k + backward x z h k)/2 - 1/4) := by
  rw [one_coin,add_sub_cancel_left]
  have h2 := sub_nonneg.mpr hk
  have h3 : 0 ≤ 4*x^2*h^2*(1-k^2) := by positivity
  unfold den witness
  field_simp
  nlinarith [sq_nonneg (z-2*h*k*x)]

end
end Null

#print axioms Null.one_coin
#print axioms Null.lower
#print axioms Null.sharp
#print axioms Null.one_record
#print axioms Null.finite_error
