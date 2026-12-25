import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace IDAChoice

/-- Both possible scores are attached to the same pair of marginal tables. -/
theorem commonReport (u v e z : ℝ) (first : |z-u| ≤ e) (second : |z-v| ≤ e) :
    v-u ≤ 2*e := by
  linarith [(abs_le.mp first).2, (abs_le.mp second).1]

/-- If the extremes are compatible with the same data, the midpoint radius is sharp. -/
theorem midpoint (u v x : ℝ) (low : u ≤ x) (high : x ≤ v) :
    |(u+v)/2-x| ≤ (v-u)/2 := by
  apply abs_le.mpr
  constructor <;> linarith

/-- A binary score with joint cells a (both), b (first), c (second), d (neither). -/
theorem binaryBounds (a b c d x y : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (total : a+b+c+d=1) (first : a+b=x) (second : a+c=y) :
    max 0 (x-y) ≤ b ∧ b ≤ min x (1-y) := by
  exact ⟨max_le hb (by linarith), le_min (by linarith) (by linarith)⟩

theorem binaryAttainable (b x y : ℝ)
    (lo : max 0 (x-y) ≤ b) (hi : b ≤ min x (1-y)) :
    ∃ a c d : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧
      a+b+c+d=1 ∧ a+b=x ∧ a+c=y := by
  obtain ⟨h1,h2⟩ := max_le_iff.mp lo
  obtain ⟨h3,h4⟩ := le_min_iff.mp hi
  refine ⟨x-b, y-x+b, 1-y-b, ?_⟩
  constructor
  · linarith
  exact ⟨h1, by linarith, by linarith, by ring, by ring, by ring⟩

/-- Specialize only after separately verifying that the two couplings exist. -/
theorem sample (e z : ℝ) (low : |z-0| ≤ e) (high : |z-29/56| ≤ e) :
    29/112 ≤ e := by
  linarith [commonReport 0 (29/56) e z low high]

end IDAChoice
#print axioms IDAChoice.commonReport
#print axioms IDAChoice.midpoint
#print axioms IDAChoice.binaryBounds
#print axioms IDAChoice.binaryAttainable
#print axioms IDAChoice.sample
