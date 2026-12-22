import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Exact interpolation on the five attainable sums of four binary associations.
The angles and channel weights are prescribed.
-/

namespace Merge
noncomputable section

def weight : ℝ := (1 + Real.sqrt 2 / 2) / 2

def response (s : ℝ) : ℝ :=
  weight * Real.sin (Real.pi / 8 * s) +
  (1 - weight) * Real.sin (-3 * Real.pi / 8 * s)

theorem convex_weights : 0 < weight ∧ 0 < 1 - weight := by
  unfold weight
  have root := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
  constructor <;> nlinarith [Real.sqrt_nonneg 2]

theorem odd_response (s : ℝ) : response (-s) = -response s := by
  unfold response
  rw [mul_neg, mul_neg, Real.sin_neg, Real.sin_neg]
  ring

theorem at_two : response 2 = 1 / 2 := by
  unfold response weight
  rw [show Real.pi / 8 * 2 = Real.pi / 4 by ring,
      show -3 * Real.pi / 8 * 2 = Real.pi / 4 - Real.pi by ring,
      Real.sin_sub_pi, Real.sin_pi_div_four]
  linarith only [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]

theorem at_four : response 4 = 1 := by
  unfold response
  rw [show Real.pi / 8 * 4 = Real.pi / 2 by ring,
      show -3 * Real.pi / 8 * 4 = -(Real.pi / 2 + Real.pi) by ring,
      Real.sin_neg, Real.sin_add_pi, Real.sin_pi_div_two]
  ring

theorem exact_grid {s : ℝ} (h : s = -4 ∨ s = -2 ∨ s = 0 ∨ s = 2 ∨ s = 4) :
    response s = s / 4 := by
  rcases h with rfl | rfl | rfl | rfl | rfl
  · rw [odd_response, at_four]; norm_num
  · rw [odd_response, at_two]; norm_num
  · simp [response]
  · rw [at_two]; norm_num
  · rw [at_four]; norm_num

def binary (x : ℝ) : Prop := x = -1 ∨ x = 1

theorem four_signs {a b c d : ℝ} (ha : binary a) (hb : binary b)
    (hc : binary c) (hd : binary d) :
    response (a + b + c + d) = (a + b + c + d) / 4 := by
  apply exact_grid
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;> rcases hd with rfl | rfl <;> norm_num

/-- Even allowing an arbitrary constant gain on one zero-phase channel fails. -/
theorem one_channel_impossible (δ gain : ℝ) :
    ¬ (gain * Real.sin (δ * 2) = 1 / 2 ∧ gain * Real.sin (δ * 4) = 1) := by
  rintro ⟨h₂, h₄⟩
  rw [show δ * 4 = 2 * (δ * 2) by ring, Real.sin_two_mul] at h₄
  have hc : Real.cos (δ * 2) = 1 := by
    linarith only [h₄, congrArg (fun t : ℝ => t * Real.cos (δ * 2)) h₂]
  have hs := Real.sin_sq_add_cos_sq (δ * 2)
  rw [hc] at hs
  have hz : Real.sin (δ * 2) = 0 := sq_eq_zero_iff.mp (by linarith)
  rw [hz] at h₂
  norm_num at h₂

/-- A fixed phase or offset cannot rescue one channel. Comparing opposite
sums removes the offset and leaves a sine with gain scaled by cos phase. -/
theorem one_shifted_channel_impossible (δ gain phase bias : ℝ) :
    ¬ ∀ s : ℝ, (s = -4 ∨ s = -2 ∨ s = 0 ∨ s = 2 ∨ s = 4) →
      bias + gain * Real.sin (phase + δ * s) = s / 4 := by
  intro fit
  have oddPart (s : ℝ) (p : bias + gain * Real.sin (phase + δ * s) = s / 4)
      (n : bias + gain * Real.sin (phase + δ * -s) = -s / 4) :
      gain * Real.cos phase * Real.sin (δ * s) = s / 4 := by
    rw [mul_neg, Real.sin_add, Real.cos_neg, Real.sin_neg] at n
    rw [Real.sin_add] at p
    linarith only [p, n]
  apply one_channel_impossible δ (gain * Real.cos phase)
  constructor
  · linarith only [oddPart 2 (fit 2 (by norm_num)) (fit (-2) (by norm_num))]
  · linarith only [oddPart 4 (fit 4 (by norm_num)) (fit (-4) (by norm_num))]

def mse (a b c d z : ℝ) : ℝ :=
  ((a - z) ^ 2 + (b - z) ^ 2 + (c - z) ^ 2 + (d - z) ^ 2) / 4

/-- Squared excess error is exact for arbitrary real observations. -/
theorem excess (a b c d z : ℝ) :
    mse a b c d z - mse a b c d ((a + b + c + d) / 4) =
    (z - (a + b + c + d) / 4) ^ 2 := by
  unfold mse
  ring

/-- On four signs every forecast different from the two-channel output
has strictly larger empirical mean squared error. -/
theorem unique_minimizer {a b c d z : ℝ} (ha : binary a) (hb : binary b)
    (hc : binary c) (hd : binary d) (hz : z ≠ response (a + b + c + d)) :
    mse a b c d (response (a + b + c + d)) < mse a b c d z := by
  rw [four_signs ha hb hc hd] at hz ⊢
  rw [← sub_pos, excess]
  exact sq_pos_of_ne_zero (sub_ne_zero.mpr hz)

end
end Merge

#print axioms Merge.convex_weights
#print axioms Merge.odd_response
#print axioms Merge.at_two
#print axioms Merge.at_four
#print axioms Merge.exact_grid
#print axioms Merge.four_signs
#print axioms Merge.one_channel_impossible
#print axioms Merge.one_shifted_channel_impossible
#print axioms Merge.excess
#print axioms Merge.unique_minimizer
