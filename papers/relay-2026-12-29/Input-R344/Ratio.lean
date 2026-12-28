import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
R344. A ratio test using four source populations.

Here a and b denote the geometric means of two pairs of source
populations. The cap m is half the upper bound on the scan mean.
A positive partial transpose supplies a different scalar inequality
on each side of the test. The reduction from the measurement model
to those inequalities is an input.
-/

namespace Ratio344

variable {a b c u v m t x : ℝ}

/-- A positive partial transpose of the input imposes a lower bound. -/
theorem input_bound (ha : 0 ≤ a) (hb : 0 < b) (hm : 0 < m)
    (hc : t ≤ c) (hv : 0 ≤ v) (mass : u + v ≤ m) (minor : c * b ≤ a * u) :
    t / m ≤ a / b := by
  rw [div_le_div_iff₀ hm hb]
  exact (mul_le_mul_of_nonneg_right hc hb.le).trans
    (minor.trans (mul_le_mul_of_nonneg_left (by linarith only [mass, hv]) ha))

/-- A positive partial transpose of the effect imposes an upper bound. -/
theorem effect_bound (ha : 0 ≤ a) (hb : 0 < b) (ht : 0 < t)
    (hc : t ≤ c) (hu : c ≤ u) (mass : u + v ≤ m) (minor : c * a ≤ b * v) :
    a / b ≤ (m - t) / t := by
  rw [div_le_div_iff₀ hb ht, mul_comm a t, mul_comm (m - t) b]
  exact (mul_le_mul_of_nonneg_right hc ha).trans
    (minor.trans (mul_le_mul_of_nonneg_left (by linarith only [mass, hu, hc]) hb.le))

/-- Strict separation of the two ratio bounds in the original scale. -/
theorem gap_iff (ht : 0 < t) (hm : 0 < m) :
    (m - t) / t < t / m ↔ m ^ 2 < t ^ 2 + m * t := by
  rw [div_lt_div_iff₀ ht hm]
  constructor <;> intro h <;> linarith only [h]

/-- In normalized units, strict separation starts at the positive
root of x² + x = 1. -/
theorem normalized_iff (ht : 0 < t) (hm : 0 < m) (hx : x = t / m) :
    (m - t) / t < t / m ↔ 1 < x ^ 2 + x := by
  rw [gap_iff ht hm, hx]
  field_simp

/-- The critical ratio is the reciprocal of the golden ratio. -/
theorem golden_iff (ht : 0 < t) (hm : 0 < m) :
    (m - t) / t < t / m ↔ (Real.sqrt 5 - 1) / 2 < t / m := by
  rw [normalized_iff ht hm rfl]
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)
  have hpos : 0 < 2 * (t / m) + 1 + Real.sqrt 5 := by positivity
  have e : 1 < (t / m) ^ 2 + t / m ↔
      0 < (2 * (t / m) + 1 - Real.sqrt 5) * (2 * (t / m) + 1 + Real.sqrt 5) := by
    constructor <;> intro h <;> linarith only [hs, h]
  rw [e, mul_pos_iff_of_pos_right hpos]
  constructor <;> intro h <;> linarith only [h]

/-- Within the exact open interval neither candidate inequality holds. -/
theorem interior (ha : 0 ≤ a) (hb : 0 < b) (hm : 0 < m) (ht : 0 < t)
    (hc : t ≤ c) (hu : c ≤ u) (hv : 0 ≤ v) (mass : u + v ≤ m)
    (lo : (m - t) / t < a / b) (hi : a / b < t / m) :
    a * u < c * b ∧ b * v < c * a := by
  exact ⟨lt_of_not_ge (fun h => hi.not_ge (input_bound ha hb hm hc hv mass h)),
    lt_of_not_ge (fun h => lo.not_ge (effect_bound ha hb ht hc hu mass h))⟩

/-- At the level of the reduced inequalities every ratio at or above
the input threshold is possible. This makes no assertion of physical
realizability of the corresponding scalar data. -/
theorem input_sharp (ha : 0 ≤ a) (hb : 0 < b) (hm : 0 < m) (htm : t ≤ m) :
    t / m ≤ a / b ↔ ∃ c u v : ℝ,
      t ≤ c ∧ c ≤ u ∧ 0 ≤ v ∧ u + v ≤ m ∧ c * b ≤ a * u := by
  constructor
  · intro h
    exact ⟨t, m, 0, le_rfl, htm, le_rfl, by simp, (div_le_div_iff₀ hm hb).mp h⟩
  · rintro ⟨c, u, v, hc, _, hv, mass, minor⟩
    exact input_bound ha hb hm hc hv mass minor

/-- The effect threshold is sharp for its own scalar inequalities.
The two candidate models can have different u and v. -/
theorem effect_sharp (ha : 0 ≤ a) (hb : 0 < b) (ht : 0 < t) (htm : t ≤ m) :
    a / b ≤ (m - t) / t ↔ ∃ c u v : ℝ,
      t ≤ c ∧ c ≤ u ∧ 0 ≤ v ∧ u + v ≤ m ∧ c * a ≤ b * v := by
  constructor
  · intro h
    rw [div_le_div_iff₀ hb ht, mul_comm a t, mul_comm (m - t) b] at h
    exact ⟨t, t, m - t, le_rfl, le_rfl, sub_nonneg.mpr htm, by linarith, h⟩
  · rintro ⟨c, u, v, hc, hu, _, mass, minor⟩
    exact effect_bound ha hb ht hc hu mass minor

/-- Numerical thresholds use rational arithmetic. -/
theorem limits :
    (0.64798065 : ℝ) < 0.06541990 / (0.20191930 / 2) ∧
    ((0.20191930 / 2 : ℝ) - 0.06541990) / 0.06541990 < 0.54325596 := by
  norm_num

theorem input_numeric (ha : 0 ≤ a) (hb : 0 < b)
    (hc : 0.06541990 ≤ c) (hv : 0 ≤ v) (mass : u + v ≤ 0.20191930 / 2)
    (minor : c * b ≤ a * u) : 0.6479 < a / b := by
  have h := limits.1.trans_le (input_bound ha hb (by norm_num) hc hv mass minor)
  exact lt_trans (by norm_num) h

theorem effect_numeric (ha : 0 ≤ a) (hb : 0 < b)
    (hc : 0.06541990 ≤ c) (hu : c ≤ u) (mass : u + v ≤ 0.20191930 / 2)
    (minor : c * a ≤ b * v) : a / b < 0.5434 := by
  have h := (effect_bound ha hb (by norm_num) hc hu mass minor).trans_lt limits.2
  exact lt_trans h (by norm_num)

/-- In the closed middle interval both partial-transpose bounds fail. -/
theorem middle (ha : 0 ≤ a) (hb : 0 < b) (hc : 0.06541990 ≤ c)
    (hu : c ≤ u) (hv : 0 ≤ v) (mass : u + v ≤ 0.20191930 / 2)
    (lo : 0.5434 ≤ a / b) (hi : a / b ≤ 0.6479) :
    a * u < c * b ∧ b * v < c * a := by
  exact ⟨lt_of_not_ge (fun h => hi.not_gt (input_numeric ha hb hc hv mass h)),
    lt_of_not_ge (fun h => lo.not_gt (effect_numeric ha hb hc hu mass h))⟩

#print axioms input_bound
#print axioms effect_bound
#print axioms gap_iff
#print axioms normalized_iff
#print axioms golden_iff
#print axioms interior
#print axioms input_sharp
#print axioms effect_sharp
#print axioms limits
#print axioms input_numeric
#print axioms effect_numeric
#print axioms middle

end Ratio344
