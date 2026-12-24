import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Real coordinates of the supplied spin-one rotation and statistical bounds.
    The full four-spin identities are verified separately in check.py. -/
namespace SectorCopy

def rotate (c x y w : ℝ) : ℝ × ℝ × ℝ := (-w, c*(x+y), c*(x-y))

theorem action (c : ℝ) (h : 2*c^2 = 1) :
    rotate c c c 0 = (0,1,0) ∧
    rotate c c (-c) 0 = (0,0,1) ∧
    rotate c 0 0 1 = (-1,0,0) := by
  simp [rotate]
  nlinarith

theorem isometry (c x y w : ℝ) (h : 2*c^2 = 1) :
    (-w)^2 + (c*(x+y))^2 + (c*(x-y))^2 = x^2 + y^2 + w^2 := by
  linear_combination (x^2+y^2) * h

noncomputable def rate (r p : ℝ) := (1-r)/6 + (1+2*r)*p/3

theorem calibrated (r p : ℝ) :
    rate r p = 1/4 + ((1+2*r)/3)*(p-1/4) := by
  unfold rate
  ring

theorem disagreement (r p : ℝ) :
    2*(rate r p - r*p) = (1-r)*(1+2*p)/3 := by
  unfold rate
  ring

/-- At singlet input, both yes requires support on a rank-one projector.
    q upper bounds this joint probability. Fitting the affine gains at
    p=1 then bounds the weaker gain. -/
theorem gain_cap (q joint left right : ℝ)
    (hj : joint ≤ q)
    (hu : (1/4 + 3*left/4) + (1/4 + 3*right/4) - joint ≤ 1) :
    min left right ≤ (1+2*q)/3 := by
  by_contra! h
  obtain ⟨hl,hr⟩ := lt_min_iff.mp h
  linarith

theorem perfect_needs_blank (r j : ℝ) (hr : r ≤ 1) (hj : j ≤ r) (hp : j = 1) :
    r = 1 := by
  linarith

theorem white_gain (p : ℝ) : rate (1/4) p = 1/4 + (p-1/4)/2 := by
  unfold rate
  ring

theorem exact_copy (p : ℝ) : rate 1 p = p := by
  unfold rate
  ring

theorem energy_change (r p gap : ℝ) :
    gap * ((2 - 2*rate r p) - (2-p-r)) = gap*(4*r-1)*(1-p)/3 := by
  unfold rate
  ring

theorem random_rates :
    (1/4 : ℝ) + (1493/3380 - 1/4)/8 = 463/1690 ∧
    (1/16 : ℝ) + (1493/3380 - 1/4)/16 = 1007/13520 := by
  norm_num

end SectorCopy

#print axioms SectorCopy.action
#print axioms SectorCopy.isometry
#print axioms SectorCopy.calibrated
#print axioms SectorCopy.disagreement
#print axioms SectorCopy.gain_cap
#print axioms SectorCopy.perfect_needs_blank
#print axioms SectorCopy.white_gain
#print axioms SectorCopy.exact_copy
#print axioms SectorCopy.energy_change
#print axioms SectorCopy.random_rates
