import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Tail392
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem split (x y : E) :
    ‖x + y‖^2 + ‖x - y‖^2 = 2 * (‖x‖^2 + ‖y‖^2) := by
  linarith [parallelogram_law_with_norm ℝ x y]

theorem difference (x y : E) (pos : 0 ≤ inner ℝ x y) :
    ‖x - y‖^2 ≤ ‖x + y‖^2 := by
  rw [norm_sub_sq_real, norm_add_sq_real]
  linarith

theorem pair (a b c d : ℝ) :
    (a*c + b*d)^2 ≤ (a^2 + b^2)*(c^2 + d^2) := by
  nlinarith [sq_nonneg (a*d-b*c)]

noncomputable def gain : ℝ := 1 + 1/25 + 1/1250 + 1/2600
noncomputable def auditGain : ℝ := (1+gain)/2 + 2/625

theorem game (m v : ℝ) :
    m^2 + (m^2 + m*v)/25 + (m^2 + v^2)/1250 ≤ gain * (m^2+v^2) := by
  unfold gain
  nlinarith [sq_nonneg (m-52*v), sq_nonneg v]

theorem audit (m v e b : ℝ) (mass : m^2 + v^2 ≤ b^2) (be : m*e ≤ b*e) :
    ((m^2 + v^2 - e^2/4) +
    (m^2 + (m^2 + m*v)/25 + (m^2 + v^2)/1250 + 2*m*e/25))/2
    ≤ auditGain * b^2 := by
  have g := game m v
  unfold gain at g
  unfold auditGain gain
  nlinarith [sq_nonneg (e - 4*b/25)]

theorem iterate (z : ℕ → ℝ) (a : ℝ) (ha : 0 ≤ a) (n : ℕ)
    (step : ∀ i < n, z (i+1) ≤ a*z i) :
    z n ≤ a^n * z 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ', mul_assoc]
    exact (step n (Nat.lt_succ_self n)).trans
      (mul_le_mul_of_nonneg_left (ih (fun i hi => step i (Nat.lt_succ_of_lt hi))) ha)

end Tail392
#print axioms Tail392.split
#print axioms Tail392.difference
#print axioms Tail392.pair
#print axioms Tail392.game
#print axioms Tail392.audit
#print axioms Tail392.iterate
