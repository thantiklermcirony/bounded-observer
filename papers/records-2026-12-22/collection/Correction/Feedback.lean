import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Two signed targets, squared loss, and the algebra of a wave split.
Probabilities p and q enter as weights. No frequencies are inferred here.
-/

namespace Feedback
noncomputable section

def risk (p m d : ℝ) : ℝ := p * (d - m) ^ 2 + (1 - p) * (d + m) ^ 2

/-- For either signed target, opposite controls isolate the interaction. -/
theorem controls (b m : ℝ) :
    ((b + m) ^ 2 + (b - m) ^ 2) / 2 = b ^ 2 + m ^ 2 ∧
    (b + m) ^ 2 - (b - m) ^ 2 = 4 * b * m ∧
    b ^ 2 - (b - m) ^ 2 = ((b + m) ^ 2 - (b - m) ^ 2) / 2 - m ^ 2 := by
  constructor
  · ring
  · constructor <;> ring

/-- On training, matching the sign helps and reversing it harms. -/
theorem training {m a : ℝ} (hm : 0 < m) (ha : m < a) :
    (a - m) ^ 2 < a ^ 2 ∧ a ^ 2 < (a + m) ^ 2 := by
  constructor <;> nlinarith [mul_pos hm (sub_pos.mpr ha)]

/-- Opposite-control comparison gives the actual score against a blank estimate. -/
theorem score (p m d : ℝ) :
    risk p 0 d = d ^ 2 ∧
    d ^ 2 - risk p m d = (risk p (-m) d - risk p m d) / 2 - m ^ 2 ∧
    d ^ 2 - risk p m d = m * (2 * d * (2 * p - 1) - m) := by
  unfold risk
  constructor
  · ring
  · constructor <;> ring

/-- A positive memory improves the later forecast exactly below this threshold. -/
theorem improves_iff {p m d : ℝ} (hm : 0 < m) :
    risk p m d < d ^ 2 ↔ m < 2 * d * (2 * p - 1) := by
  rw [← sub_pos, (score p m d).2.2, ← mul_zero m, mul_lt_mul_iff_right₀ hm, sub_pos]

/-- Equivalently the matching fraction must exceed chance by m/(4d). -/
theorem frequency_threshold {p m d : ℝ} (hm : 0 < m) (hd : 0 < d) :
    risk p m d < d ^ 2 ↔ 1 / 2 + m / (4 * d) < p := by
  rw [improves_iff hm, ← lt_sub_iff_add_lt', div_lt_iff₀ (by linarith : 0 < 4 * d)]
  constructor <;> intro h <;> linarith

/-- On balanced targets a fixed blind estimate adds its square to the risk. -/
theorem blind (z d : ℝ) :
    ((d - z) ^ 2 + (-d - z) ^ 2) / 2 = d ^ 2 + z ^ 2 := by ring

/-- Independent randomization between ±m costs exactly m² for any mixing weight. -/
theorem independent_sign (q m d : ℝ) :
    q * (((d - m) ^ 2 + (-d - m) ^ 2) / 2) +
    (1 - q) * (((d - -m) ^ 2 + (-d - -m) ^ 2) / 2) = d ^ 2 + m ^ 2 := by
  rw [blind m d, blind (-m) d]
  ring

/-- Unique optimum among signed estimates. A negative value reverses the channel. -/
theorem minimizer (p m d : ℝ) :
    risk p (d * (2 * p - 1)) d = 4 * p * (1 - p) * d ^ 2 ∧
    risk p m d - risk p (d * (2 * p - 1)) d = (m - d * (2 * p - 1)) ^ 2 ∧
    (risk p m d ≤ risk p (d * (2 * p - 1)) d ↔ m = d * (2 * p - 1)) := by
  have h : risk p m d - risk p (d * (2 * p - 1)) d = (m - d * (2 * p - 1)) ^ 2 := by
    unfold risk
    ring
  refine ⟨by unfold risk; ring, h, ?_⟩
  rw [← sub_nonpos, h]
  exact ⟨fun hl => sub_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm hl (sq_nonneg _))),
    fun he => by rw [he, sub_self]; simp⟩

/-- With a nonnegative amplitude constraint, blank is optimal at or below chance. -/
theorem weak_channel {p m d : ℝ} (hp : p ≤ 1 / 2) (hm : 0 ≤ m) (hd : 0 < d) :
    d ^ 2 + m ^ 2 ≤ risk p m d := by
  have h := mul_nonpos_of_nonneg_of_nonpos (mul_nonneg hm hd.le)
    (show 2 * p - 1 ≤ 0 by linarith)
  linarith only [h, (score p m d).2.2]

/-- Half-sum and half-difference of the characteristic channels. -/
def B (r l : ℝ → ℝ → ℝ) (t x : ℝ) : ℝ := (r t x + l t x) / 2
def D (r l : ℝ → ℝ → ℝ) (t x : ℝ) : ℝ := (r t x - l t x) / 2

/-- Equivalence of the first-order systems at a regular point. -/
theorem wave_split {r l : ℝ → ℝ → ℝ} {t x : ℝ} (ht : 0 < t)
    (rt : DifferentiableAt ℝ (fun u => r u x) t)
    (lt : DifferentiableAt ℝ (fun u => l u x) t)
    (rx : DifferentiableAt ℝ (r t) x) (lx : DifferentiableAt ℝ (l t) x) :
    (deriv (fun u => B r l u x) t = deriv (D r l t) x ∧
     deriv (fun u => D r l u x) t = deriv (B r l t) x - D r l t x / t) ↔
    (deriv (fun u => r u x) t - deriv (r t) x = -(r t x - l t x) / (2 * t) ∧
     deriv (fun u => l u x) t + deriv (l t) x = (r t x - l t x) / (2 * t)) := by
  have bt := ((rt.hasDerivAt.add lt.hasDerivAt).div_const 2).deriv
  have dt := ((rt.hasDerivAt.sub lt.hasDerivAt).div_const 2).deriv
  have bx := ((rx.hasDerivAt.add lx.hasDerivAt).div_const 2).deriv
  have dx := ((rx.hasDerivAt.sub lx.hasDerivAt).div_const 2).deriv
  unfold B D
  simp only [Pi.add_apply, Pi.sub_apply] at bt dt bx dx
  rw [bt, dt, bx, dx]
  constructor <;> rintro ⟨h₁, h₂⟩ <;> constructor <;>
    field_simp at h₁ h₂ ⊢ <;> nlinarith

end
end Feedback

#print axioms Feedback.controls
#print axioms Feedback.training
#print axioms Feedback.score
#print axioms Feedback.improves_iff
#print axioms Feedback.frequency_threshold
#print axioms Feedback.blind
#print axioms Feedback.independent_sign
#print axioms Feedback.minimizer
#print axioms Feedback.weak_channel
#print axioms Feedback.wave_split
