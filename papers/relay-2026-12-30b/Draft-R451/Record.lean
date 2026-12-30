import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace Record451

variable {X : Type*} [NormedAddCommGroup X]

-- The errors track evolution between readings.
theorem transport (U : X → X) (x y z : X) (e : ℝ)
    (contract : ∀ a b, ‖U a - U b‖ ≤ ‖a - b‖) (err : ‖U y - z‖ ≤ e) :
    ‖U x - z‖ ≤ ‖x - y‖ + e := by
  exact (norm_sub_le_norm_sub_add_norm_sub (U x) (U y) z).trans
    (add_le_add (contract x y) err)

theorem readings (U : ℕ → X → X) (x y : ℕ → X) (cost : ℕ → ℝ)
    (contract : ∀ i a b, ‖U i a - U i b‖ ≤ ‖a - b‖)
    (realStep : ∀ i, x (i+1) = U i (x i))
    (budget : ∀ i, ‖U i (y i) - y (i+1)‖ ≤ cost (i+1) - cost i)
    (start : ‖x 0 - y 0‖ ≤ cost 0) (n : ℕ) :
    ‖x n - y n‖ ≤ cost n := by
  induction n with
  | zero => exact start
  | succ i ih =>
    rw [realStep i]
    have h := transport (U i) (x i) (y i) (y (i+1)) _ (contract i) (budget i)
    exact h.trans (by linarith)

theorem badTranscript (Q : X → X) (x y : X) (e : ℝ)
    (contract : ∀ a b, ‖Q a - Q b‖ ≤ ‖a - b‖)
    (good : Q y = 0) (bound : ‖x-y‖ ≤ e) :
    ‖Q x‖^2 ≤ e^2 := by
  have h := contract x y
  rw [good, sub_zero] at h
  exact pow_le_pow_left₀ (norm_nonneg _) (h.trans bound) 2

theorem response (v r : ℕ → ℝ) (R : ℝ) (start : v 0 ≤ R)
    (pos : ∀ i, 0 ≤ r i)
    (step : ∀ i, v (i+1) ≤ r i * v i + (1-r i)*R) (n : ℕ) :
    v n ≤ R := by
  induction n with
  | zero => exact start
  | succ i ih =>
    have h := mul_le_mul_of_nonneg_left ih (pos i)
    exact (step i).trans (by linarith)

theorem anyAlarm (x y : X) (e : ℝ) (approx : ‖x-y‖ ≤ e) (live : 1 ≤ ‖y‖) :
    1 - ‖x‖^2 ≤ 2*e := by
  have h := norm_sub_norm_le y x
  rw [norm_sub_rev] at h
  nlinarith [sq_nonneg (‖x‖ - 1)]

theorem forecastError (a b : ℝ) :
    min 1 ((a+b)^2) ≤ 2*a^2 + 2*min 1 (b^2) := by
  rcases le_total 1 (b^2) with h|h
  · rw [min_eq_left h]
    exact (min_le_left _ _).trans (by nlinarith [sq_nonneg a])
  · rw [min_eq_right h]
    exact (min_le_right _ _).trans (by nlinarith [sq_nonneg (a-b)])

theorem lowerSeparation (target miss falseLight fresh closed : ℝ)
    (lit : target - miss ≤ fresh) (quiet : closed ≤ falseLight) :
    target - miss - falseLight ≤ fresh - closed := by
  linarith

end Record451

#print axioms Record451.transport
#print axioms Record451.readings
#print axioms Record451.badTranscript
#print axioms Record451.response
#print axioms Record451.anyAlarm
#print axioms Record451.forecastError
#print axioms Record451.lowerSeparation
