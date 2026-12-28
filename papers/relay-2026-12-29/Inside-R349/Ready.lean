import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Exact return after controlled recording and undoing the probe.
The notebook is a real inner product space (or a complex one restricted to reals).
The branch weights and the projected notebook vector are given by the circuit. -/
namespace Ready349
noncomputable section
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {r s : E} (hr : ‖r‖ = 1) (hs : ‖s‖ = 1)
include hr hs

theorem probability (p : ℝ) :
    ‖(1-p) • r + p • s‖^2 = 1 - p*(1-p)*‖s-r‖^2 := by
  rw [← real_inner_self_eq_norm_sq,← real_inner_self_eq_norm_sq]
  simp only [inner_add_left,inner_add_right,inner_sub_left,inner_sub_right,
    real_inner_smul_left,real_inner_smul_right]
  simp only [real_inner_self_eq_norm_sq,hr,hs]
  rw [real_inner_comm s r]
  ring

theorem orthogonal (p : ℝ) (h : inner ℝ s r = 0) :
    ‖(1-p) • r + p • s‖^2 = p^2+(1-p)^2 := by
  rw [probability hr hs,← real_inner_self_eq_norm_sq]
  simp only [inner_sub_left,inner_sub_right,real_inner_self_eq_norm_sq,hr,hs,
    real_inner_comm s r,h]
  ring

theorem reset_iff {p : ℝ} (hp : 0 < p) (hq : p < 1) :
    ‖(1-p) • r + p • s‖^2 = 1 ↔ s = r := by
  rw [probability hr hs,sub_eq_self, mul_eq_zero]
  have h : p*(1-p) ≠ 0 := mul_ne_zero hp.ne' (sub_pos.mpr hq).ne'
  simp [h,sub_eq_zero]

end
end Ready349
#print axioms Ready349.probability
#print axioms Ready349.orthogonal
#print axioms Ready349.reset_iff
