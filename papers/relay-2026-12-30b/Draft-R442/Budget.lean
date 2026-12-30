import Mathlib.Basic.Real.Basic
import Mathlib.Order.Bounds.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Budget442

-- A choice of input and a fraction of the horizon give an attainable score.
variable {I : Type*} (H d : I → ℝ)

def rates (B : ℝ) : Set ℝ :=
  {r | ∃ i : I, ∃ x ∈ Set.Icc (0 : ℝ) 1, x * d i ≤ B ∧ r = x * H i}

theorem dual (u M B : ℝ) (hu : 0 < u) (hM : 0 ≤ M)
    (envelope : ∀ i, u * H i - d i ≤ M)
    (i : I) (x : ℝ) (hx : x ∈ Set.Icc (0 : ℝ) 1) (budget : x * d i ≤ B) :
    x * H i ≤ (M + B) / u := by
  apply (le_div_iff₀ hu).mpr
  have h := mul_le_mul_of_nonneg_left (envelope i) hx.1
  have k := mul_le_of_le_one_right hM hx.2
  linarith only [h, k, budget]

theorem upper (u M B : ℝ) (hu : 0 < u) (hM : 0 ≤ M)
    (envelope : ∀ i, u * H i - d i ≤ M) :
    (M + B) / u ∈ upperBounds (rates H d B) := by
  rintro _ ⟨i, x, hx, budget, rfl⟩
  exact dual H d u M B hu hM envelope i x hx budget

-- Equality requires all three nonnegative losses to vanish.
theorem equality (u M B : ℝ) (hu : 0 < u) (hM : 0 ≤ M)
    (envelope : ∀ i, u * H i - d i ≤ M)
    (i : I) (x : ℝ) (hx : x ∈ Set.Icc (0 : ℝ) 1) (budget : x * d i ≤ B) :
    x * H i = (M + B) / u ↔
      (1 - x) * M = 0 ∧ x * (M - (u * H i - d i)) = 0 ∧ x * d i = B := by
  rw [eq_div_iff hu.ne']
  have a := mul_nonneg (sub_nonneg.mpr hx.2) hM
  have b := mul_nonneg hx.1 (sub_nonneg.mpr (envelope i))
  constructor
  · intro he
    refine ⟨?_, ?_, ?_⟩
    all_goals linarith only [he, a, b, budget]
  · rintro ⟨h₁, h₂, h₃⟩
    linarith only [h₁, h₂, h₃]

-- A strict rate witness can always leave a strict budget margin.
theorem shrink (i : I) (x R B : ℝ) (hR : 0 ≤ R) (hB : 0 < B)
    (hx : x ∈ Set.Icc (0 : ℝ) 1) (budget : x * d i ≤ B) (beat : R < x * H i) :
    ∃ y : ℝ, 0 < y ∧ y < x ∧ y ≤ 1 ∧ y * d i < B ∧ R < y * H i := by
  have hH : 0 < H i := by
    by_contra! h
    exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos hx.1 h)) (hR.trans_lt beat)
  obtain ⟨y, lo, hi⟩ := exists_between ((div_lt_iff₀ hH).mpr beat)
  have hy := (div_nonneg hR hH.le).trans_lt lo
  refine ⟨y, hy, hi, hi.le.trans hx.2, ?_, (div_lt_iff₀ hH).mp lo⟩
  rcases le_or_gt (d i) 0 with hd | hd
  · exact (mul_nonpos_of_nonneg_of_nonpos hy.le hd).trans_lt hB
  · exact (mul_lt_mul_of_pos_right hi hd).trans_le budget

theorem strictWitness (R B : ℝ) (hR : 0 ≤ R) (hB : 0 < B) :
    (∃ r ∈ rates H d B, R < r) ↔
    ∃ i : I, ∃ x ∈ Set.Icc (0 : ℝ) 1, x * d i < B ∧ R < x * H i := by
  constructor
  · rintro ⟨_, ⟨i, x, hx, budget, rfl⟩, beat⟩
    obtain ⟨y, hy, _, hy', b, r⟩ := shrink H d i x R B hR hB hx budget beat
    exact ⟨i, y, ⟨hy.le, hy'⟩, b, r⟩
  · rintro ⟨i, x, hx, budget, beat⟩
    exact ⟨x * H i, ⟨i, x, hx, budget.le, rfl⟩, beat⟩

-- Eliminate the horizon fraction from the strict comparison, even at d i = 0.
theorem ratioTest (R B : ℝ) (hR : 0 ≤ R) (hB : 0 < B) (hd : ∀ i, 0 ≤ d i) :
    (∃ r ∈ rates H d B, R < r) ↔
    ∃ i : I, R < H i ∧ R * d i < B * H i := by
  constructor
  · rw [strictWitness H d R B hR hB]
    rintro ⟨i, x, hx, budget, beat⟩
    have hH : 0 < H i := by
      by_contra! h
      exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos hx.1 h)) (hR.trans_lt beat)
    refine ⟨i, beat.trans_le (mul_le_of_le_one_left hH.le hx.2), ?_⟩
    linarith only [mul_le_mul_of_nonneg_right beat.le (hd i),
      mul_lt_mul_of_pos_right budget hH]
  · rintro ⟨i, hi, good⟩
    rcases le_or_gt (d i) B with h | h
    · exact ⟨1 * H i, ⟨i, 1, ⟨zero_le_one, le_rfl⟩, by simpa using h, rfl⟩, by simpa using hi⟩
    · have hp := hB.trans h
      refine ⟨B / d i * H i, ⟨i, B / d i, ⟨div_nonneg hB.le hp.le,
        (div_le_one hp).mpr h.le⟩, (div_mul_cancel₀ B hp.ne').le, rfl⟩, ?_⟩
      rw [div_mul_eq_mul_div]
      exact (lt_div_iff₀ hp).mpr good

-- For a positive constant hazard, one maximizing input and one fraction suffice.
theorem constantHazard (d₀ B : ℝ) (hd : 0 < d₀) (hB : 0 ≤ B)
    (hH : ∀ i, 0 ≤ H i) (best : I) (maximal : ∀ i, H i ≤ H best) :
    IsGreatest (rates H (fun _ => d₀) B) (min 1 (B / d₀) * H best) := by
  have hmin := le_min (zero_le_one' ℝ) (div_nonneg hB hd.le)
  constructor
  · exact ⟨best, min 1 (B / d₀), ⟨hmin, min_le_left _ _⟩,
      (le_div_iff₀ hd).mp (min_le_right _ _), rfl⟩
  · rintro _ ⟨i, x, hx, budget, rfl⟩
    have h := le_min hx.2 ((le_div_iff₀ hd).mpr budget)
    exact mul_le_mul h (maximal i) (hH i) hmin

end Budget442

#print axioms Budget442.dual
#print axioms Budget442.upper
#print axioms Budget442.equality
#print axioms Budget442.shrink
#print axioms Budget442.strictWitness
#print axioms Budget442.ratioTest
#print axioms Budget442.constantHazard
