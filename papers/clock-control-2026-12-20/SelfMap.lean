import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Which moment pays for checking the observer?
These are identities in the stated decision model. -/
namespace SelfMap

theorem world_gauge (x b : Bool) : ((!x) ^^ (!b)) = (x ^^ b) := by
  cases x <;> cases b <;> rfl

theorem compare_readers (x b d : Bool) :
    ((x ^^ b) ^^ (x ^^ d)) = (b ^^ d) := by
  cases x <;> cases b <;> cases d <;> rfl

theorem compare_objects (x y b : Bool) :
    ((x ^^ b) ^^ (y ^^ b)) = (x ^^ y) := by
  cases x <;> cases y <;> cases b <;> rfl

theorem calibration_undoes (x b : Bool) : ((x ^^ b) ^^ b) = x := by
  cases x <;> cases b <;> rfl

theorem terminal_gain (T c p : ℝ) :
    (T-c)/2 - (1/2-p)*T = p*T-c/2 := by ring

theorem delay_difference (p r c prev w next later : ℝ) :
    ((1/2-p)*(prev + next + (c-1)*next) + (1/2-r)*later) -
    ((1/2-p)*(prev + (c-1)*w) + (1/2-r)*(w+later)) =
      c*(1/2-p)*(next-w)-(p-r)*w := by ring

theorem switch_once (a b w v x y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hw : w ≤ v) (hy : y ≤ x) (h : a*x ≤ b*w) :
    a*y ≤ b*v :=
  le_trans (mul_le_mul_of_nonneg_left hy ha) (le_trans h (mul_le_mul_of_nonneg_left hw hb))

theorem five_first (k : ℝ) (h : k ≤ 4) :
    0 < 2*(1/2-3/20) - (3/20)*k := by linarith

theorem five_last (k : ℝ) (h : 5 ≤ k) :
    2*(1/2-3/20) - (3/20)*k < 0 := by linarith

theorem anchor_minimax (x y : ℝ) (h : x+y=1) :
    x ≤ 1/2 ∨ y ≤ 1/2 := by
  by_cases h' : x ≤ 1/2
  · exact Or.inl h'
  · exact Or.inr (by linarith)

theorem note_decodes (x r f e d : Bool) :
    (((x ^^ r) ^^ e) ^^ ((r ^^ f) ^^ d)) = (((x ^^ f) ^^ e) ^^ d) := by
  cases x <;> cases r <;> cases f <;> cases e <;> cases d <;> rfl

theorem note_gain (e d : ℝ) :
    1/2 - (e*(1-d)+(1-e)*d) = (1-2*e)*(1-2*d)/2 := by ring

theorem role_lottery (cost benefit : ℝ) :
    0 < ((-cost)/2 + benefit/2) ↔ cost < benefit := by
  constructor <;> intro h <;> linarith

theorem two_broken_handoffs (e d : ℝ) :
    1-2*(e*(1-d)+(1-e)*d) = (1-2*e)*(1-2*d) := by ring

end SelfMap
