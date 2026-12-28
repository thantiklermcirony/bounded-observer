import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two-event estimate after the smallest site has been selected.
The reduction from a decoding measurement to a trace bound is in After.md. -/
namespace After358

theorem pick (r : ℝ) : r ≤ 1/2 ∨ 1-r ≤ 1/2 := by
  rcases le_total r (1/2) with h|h
  · exact Or.inl h
  · exact Or.inr (by linarith)

theorem missed_event {s p r c : ℝ} (hp : 0 ≤ p) (hr : r ≤ c) (hc : c ≤ 1)
    (hs : 0 ≤ c) : s*(1-c) ≤ s-p*r ∨ s*(1-c) ≤ p*(1-r) := by
  rcases le_total p s with h|h
  · left
    nlinarith [mul_le_mul_of_nonneg_left hr hp,mul_le_mul_of_nonneg_right h hs]
  · right
    nlinarith [mul_le_mul_of_nonneg_left hr hp,
      mul_le_mul_of_nonneg_right h (sub_nonneg.mpr hc)]

theorem quarter {p r : ℝ} (hp : 0 ≤ p) (hr : r ≤ 1/2) :
    1/4 ≤ 1/2-p*r ∨ 1/4 ≤ p*(1-r) := by
  have h := missed_event (s:=1/2) hp hr (by norm_num) (by norm_num)
  norm_num at h
  exact h

theorem saturate :
    (1:ℝ)/2-1/2*(1/2)=1/4 ∧ (1:ℝ)/2*(1-1/2)=1/4 := by
  norm_num

end After358

#print axioms After358.pick
#print axioms After358.missed_event
#print axioms After358.quarter
#print axioms After358.saturate
