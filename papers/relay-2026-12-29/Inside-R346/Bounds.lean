import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
R346. The population contrast of six levels.

Ordering is the only physical input to the bounds. For probabilities the
mean is 1/6 and D is total variation from the uniform distribution. Both
extremal examples are normalized. The reduction from a quantum experiment
to this scalar contrast is a separate step.
-/

namespace Bounds346

noncomputable section

def mean (a b c d e f : ℝ) : ℝ := (a+b+c+d+e+f)/6

def D (a b c d e f : ℝ) : ℝ :=
  let m := mean a b c d e f
  (|a-m| + |b-m| + |c-m| + |d-m| + |e-m| + |f-m|)/2

def G (a b e f : ℝ) : ℝ := a+b-e-f

variable {a b c d e f : ℝ}

/-- Six times each absolute deviation is bounded by the sum of distances
from that level to the other five. Summing counts each pair twice. -/
theorem pair_bound (ab : a ≥ b) (bc : b ≥ c) (cd : c ≥ d)
    (de : d ≥ e) (ef : e ≥ f) :
    6 * D a b c d e f ≤ 5*a+3*b+c-d-3*e-5*f := by
  let m := mean a b c d e f
  have hm : 6*m = a+b+c+d+e+f := by
    unfold m mean
    linarith
  have ha : |a-m| ≤ (5*a-b-c-d-e-f)/6 := abs_le.mpr ⟨by linarith, by linarith⟩
  have hb : |b-m| ≤ (a+3*b-c-d-e-f)/6 := abs_le.mpr ⟨by linarith, by linarith⟩
  have hc : |c-m| ≤ (a+b+c-d-e-f)/6 := abs_le.mpr ⟨by linarith, by linarith⟩
  have hd : |d-m| ≤ (a+b+c-d-e-f)/6 := abs_le.mpr ⟨by linarith, by linarith⟩
  have he : |e-m| ≤ (a+b+c+d-3*e-f)/6 := abs_le.mpr ⟨by linarith, by linarith⟩
  have hf : |f-m| ≤ (a+b+c+d+e-5*f)/6 := abs_le.mpr ⟨by linarith, by linarith⟩
  change 6 * ((|a-m| + |b-m| + |c-m| + |d-m| + |e-m| + |f-m|)/2) ≤ _
  linarith only [ha,hb,hc,hd,he,hf]

theorem lower (ab : a ≥ b) (bc : b ≥ c) (cd : c ≥ d)
    (de : d ≥ e) (ef : e ≥ f) :
    (6/5) * D a b c d e f ≤ G a b e f := by
  unfold G
  linarith [pair_bound ab bc cd de ef]

/-- No ordering is required in this direction. -/
theorem upper (a b c d e f : ℝ) :
    G a b e f ≤ 2 * D a b c d e f := by
  let m := mean a b c d e f
  unfold G
  change a+b-e-f ≤ 2 * ((|a-m| + |b-m| + |c-m| + |d-m| + |e-m| + |f-m|)/2)
  linarith only [le_abs_self (a-m), le_abs_self (b-m),
    abs_nonneg (c-m), abs_nonneg (d-m),
    neg_le_abs (e-m), neg_le_abs (f-m)]

theorem bounds (ab : a ≥ b) (bc : b ≥ c) (cd : c ≥ d)
    (de : d ≥ e) (ef : e ≥ f) :
    (6/5) * D a b c d e f ≤ G a b e f ∧ G a b e f ≤ 2 * D a b c d e f :=
  ⟨lower ab bc cd de ef, upper a b c d e f⟩

theorem zero_iff (ab : a ≥ b) (bc : b ≥ c) (cd : c ≥ d)
    (de : d ≥ e) (ef : e ≥ f) :
    G a b e f = 0 ↔ a = b ∧ b = c ∧ c = d ∧ d = e ∧ e = f := by
  unfold G
  constructor
  · intro h
    exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨h₁,h₂,h₃,h₄,h₅⟩
    linarith

/-- A nonuniform ordered preparation preserves the sign of the
interaction in a readout with an additional positive factor. -/
theorem sign {s δ : ℝ} (hs : 0 < s) (af : f < a) (be : e ≤ b) :
    (0 < s * δ * G a b e f ↔ 0 < δ) ∧
    (s * δ * G a b e f < 0 ↔ δ < 0) := by
  have hg : 0 < G a b e f := by unfold G; linarith
  constructor
  · rw [mul_pos_iff_of_pos_right hg, mul_pos_iff_of_pos_left hs]
  · rw [← neg_pos, ← neg_mul, ← mul_neg,
      mul_pos_iff_of_pos_right hg, mul_pos_iff_of_pos_left hs, neg_pos]

def orderedProb (a b c d e f : ℝ) : Prop :=
  a ≥ b ∧ b ≥ c ∧ c ≥ d ∧ d ≥ e ∧ e ≥ f ∧ f ≥ 0 ∧ a+b+c+d+e+f = 1

theorem sharp_lower :
    ∃ a b c d e f, orderedProb a b c d e f ∧ 0 < D a b c d e f ∧
      (6/5) * D a b c d e f = G a b e f := by
  refine ⟨1, 0, 0, 0, 0, 0, ?_⟩
  norm_num [orderedProb, G, D, mean, abs_of_nonneg, abs_of_nonpos]

theorem sharp_upper :
    ∃ a b c d e f, orderedProb a b c d e f ∧ 0 < D a b c d e f ∧
      G a b e f = 2 * D a b c d e f := by
  refine ⟨1/3, 1/6, 1/6, 1/6, 1/6, 0, ?_⟩
  norm_num [orderedProb, G, D, mean, abs_of_nonneg, abs_of_nonpos]

end

end Bounds346

#print axioms Bounds346.pair_bound
#print axioms Bounds346.lower
#print axioms Bounds346.upper
#print axioms Bounds346.bounds
#print axioms Bounds346.zero_iff
#print axioms Bounds346.sign
#print axioms Bounds346.sharp_lower
#print axioms Bounds346.sharp_upper
