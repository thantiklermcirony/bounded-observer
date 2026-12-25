import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Receipt
noncomputable section

def mix (w a b : ℝ) := (1-w)*a+w*b
def gain (w a b c : ℝ) := min c (mix w a b) - mix w (min c a) (min c b)

theorem sandwich (w a b : ℝ) (hw : 0 ≤ w) (hu : w ≤ 1) (hab : a ≤ b) :
    a ≤ mix w a b ∧ mix w a b ≤ b := by
  unfold mix
  constructor
  · nlinarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hab)]

theorem lowCost (w a b c : ℝ) (hw : 0 ≤ w) (hu : w ≤ 1)
    (hab : a ≤ b) (h : c ≤ a) : gain w a b c = 0 := by
  have h1 := h.trans (sandwich w a b hw hu hab).1
  unfold gain
  rw [min_eq_left h1,min_eq_left h,min_eq_left (h.trans hab)]
  unfold mix
  ring

theorem highCost (w a b c : ℝ) (hw : 0 ≤ w) (hu : w ≤ 1)
    (hab : a ≤ b) (h : b ≤ c) : gain w a b c = 0 := by
  have h1 := (sandwich w a b hw hu hab).2.trans h
  unfold gain
  rw [min_eq_right h1,min_eq_right (hab.trans h),min_eq_right h]
  exact sub_self _

theorem middle (w a b c : ℝ) (ha : a ≤ c) (hb : c ≤ b) :
    gain w a b c = min ((1-w)*(c-a)) (w*(b-c)) := by
  unfold gain
  rw [min_eq_right ha,min_eq_left hb]
  unfold mix
  rcases le_total c ((1-w)*a+w*b) with h|h
  · rw [min_eq_left h,min_eq_left (by linarith : (1-w)*(c-a) ≤ w*(b-c))]
    ring
  · rw [min_eq_right h,min_eq_right (by linarith : w*(b-c) ≤ (1-w)*(c-a))]
    ring

theorem helps (w a b c : ℝ) (hw : 0 < w) (hu : w < 1) (hab : a ≤ b) :
    0 < gain w a b c ↔ a < c ∧ c < b := by
  constructor
  · intro h
    constructor
    · by_contra! hc
      rw [lowCost w a b c hw.le hu.le hab hc] at h
      exact lt_irrefl _ h
    · by_contra! hc
      rw [highCost w a b c hw.le hu.le hab hc] at h
      exact lt_irrefl _ h
  · rintro ⟨ha,hb⟩
    rw [middle w a b c ha.le hb.le]
    exact lt_min (mul_pos (sub_pos.mpr hu) (sub_pos.mpr ha))
      (mul_pos hw (sub_pos.mpr hb))

theorem ceiling (w a b c : ℝ) (ha : a ≤ c) (hb : c ≤ b)
    (hw : 0 ≤ w) (hu : w ≤ 1) :
    gain w a b c ≤ w*(1-w)*(b-a) := by
  rw [middle w a b c ha hb]
  rcases le_total c (mix w a b) with h|h
  · apply le_trans (min_le_left _ _)
    unfold mix at h
    linarith [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hu)]
  · apply le_trans (min_le_right _ _)
    unfold mix at h
    linarith [mul_le_mul_of_nonneg_left h hw]

theorem peak (w a b : ℝ) (hw : 0 ≤ w) (hu : w ≤ 1) (hab : a ≤ b) :
    gain w a b (mix w a b) = w*(1-w)*(b-a) := by
  obtain ⟨h1,h2⟩ := sandwich w a b hw hu hab
  rw [middle w a b _ h1 h2]
  unfold mix
  rw [min_eq_left (by apply le_of_eq; ring : (1-w)*((1-w)*a+w*b-a) ≤ w*(b-((1-w)*a+w*b)))]
  ring

end
end Receipt

#print axioms Receipt.sandwich
#print axioms Receipt.lowCost
#print axioms Receipt.highCost
#print axioms Receipt.middle
#print axioms Receipt.helps
#print axioms Receipt.ceiling
#print axioms Receipt.peak
