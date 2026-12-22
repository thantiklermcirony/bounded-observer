import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
A scalar energy test for the ramp starting at Q = 0.02.
The ramp shape, transport to its foot and bounds on the expansion are inputs.
A forward traversal uses position as coordinate. Reversal loss uses time.
-/

open Set MeasureTheory

namespace Barrier

noncomputable def foot : ℝ := 0.02
noncomputable def width : ℝ := 0.000001
noncomputable def crest : ℝ := 0.28 ^ 2 / 2

theorem crest_value : crest = 0.0392 := by norm_num [crest]

/-- Bound any integrable density over a partial or full ramp. -/
theorem ramp_integral {g : ℝ → ℝ} {q c : ℝ} (hq : foot ≤ q) (he : q ≤ foot + width)
    (hc : 0 ≤ c) (ig : IntervalIntegrable g volume foot q)
    (bound : ∀ u ∈ Icc foot q, g u ≤ c) :
    (∫ u in foot..q, g u) ≤ width * c := by
  have h := intervalIntegral.integral_mono_on hq ig intervalIntegrable_const bound
  rw [intervalIntegral.integral_const, smul_eq_mul] at h
  exact h.trans (mul_le_mul_of_nonneg_right (by linarith) hc)

/-- Upper bounds on forward work and loss in the position coordinate. -/
theorem ramp_budgets {f H p : ℝ → ℝ} {q : ℝ} (hq : foot ≤ q) (he : q ≤ foot + width)
    (iF : IntervalIntegrable f volume foot q)
    (iL : IntervalIntegrable (fun u => 3 * H u * p u) volume foot q)
    (hf : ∀ u ∈ Icc foot q, f u ≤ 7.5)
    (hH : ∀ u ∈ Icc foot q, H u ≤ 5)
    (hp : ∀ u ∈ Icc foot q, 0 ≤ p u ∧ p u ≤ 0.3) :
    (∫ u in foot..q, f u) ≤ 0.0000075 ∧
    (∫ u in foot..q, 3 * H u * p u) ≤ 0.0000045 := by
  constructor
  · exact (ramp_integral hq he (by norm_num) iF hf).trans (by norm_num [width])
  · refine (ramp_integral (c := 3 * 5 * 0.3) hq he (by norm_num) iL ?_).trans
      (by norm_num [width])
    intro u hu
    exact mul_le_mul (by linarith [hH u hu]) (hp u hu).2 (hp u hu).1 (by norm_num)

/-- Lower loss over the first 0.006 of a reversed run. -/
theorem reversal_loss {H p : ℝ → ℝ} {s : ℝ}
    (iL : IntervalIntegrable (fun u => 3 * H u * p u ^ 2) volume s (s + 0.006))
    (hH : ∀ u ∈ Icc s (s + 0.006), 3.5 ≤ H u)
    (hp : ∀ u ∈ Icc s (s + 0.006), p u ≤ -0.21) :
    0.0027783 ≤ ∫ u in s..s + 0.006, 3 * H u * p u ^ 2 := by
  have h : (∫ _ in s..s + 0.006, (3 * 3.5 * 0.21 ^ 2 : ℝ)) ≤
      ∫ u in s..s + 0.006, 3 * H u * p u ^ 2 := by
    apply intervalIntegral.integral_mono_on (by linarith) intervalIntegrable_const iL
    intro u hu
    have hsq : (0.21 : ℝ) ^ 2 ≤ p u ^ 2 := by
      nlinarith [hp u hu]
    exact mul_le_mul (by linarith [hH u hu]) hsq (by norm_num) (by linarith [hH u hu])
  rw [intervalIntegral.integral_const, smul_eq_mul] at h
  exact le_trans (by norm_num) h

/-- A crest state would need to pay both potential and nonnegative kinetic energy. -/
theorem excludes_crest {v work loss : ℝ} (short : v ^ 2 / 2 + work - loss < crest) :
    ¬ ∃ u : ℝ, crest + u ^ 2 / 2 ≤ v ^ 2 / 2 + work - loss := by
  rintro ⟨u, hu⟩
  linarith [sq_nonneg u]

/-- The slow case includes every incoming speed through 0.275. -/
theorem slow_reject {v work loss : ℝ} (hv : |v| ≤ 0.275)
    (hw : work ≤ 0.0000075) (hl : 0 ≤ loss) :
    ¬ ∃ u : ℝ, crest + u ^ 2 / 2 ≤ v ^ 2 / 2 + work - loss := by
  apply excludes_crest
  rw [crest_value]
  linarith [sq_le_sq' (abs_le.mp hv).1 (abs_le.mp hv).2]

/-- Throughout the ramp the fast branch cannot turn, and the speed estimate
strictly improves the 0.3 assumption used for its loss bound. -/
theorem fast_speed {v u V work loss : ℝ} (hv : 0.286 ≤ v ∧ v ≤ 0.288)
    (hV : 0 ≤ V ∧ V ≤ crest) (hw : 0 ≤ work ∧ work ≤ 0.0000075)
    (hl : 0 ≤ loss ∧ loss ≤ 0.0000045)
    (balance : V + u ^ 2 / 2 = v ^ 2 / 2 + work - loss) :
    0.058 < |u| ∧ |u| < 0.3 := by
  rw [crest_value] at hV
  have low : (0.286 : ℝ) ^ 2 ≤ v ^ 2 := sq_le_sq' (by linarith [hv.1]) hv.1
  have high : v ^ 2 ≤ (0.288 : ℝ) ^ 2 := sq_le_sq' (by linarith [hv.1]) hv.2
  constructor
  · have h : (0.058 : ℝ) ^ 2 < u ^ 2 := by linarith [hV.2, hw.1, hl.2]
    simpa only [abs_of_pos (by norm_num : (0 : ℝ) < 0.058)] using sq_lt_sq.mp h
  · have h : u ^ 2 < (0.3 : ℝ) ^ 2 := by linarith [hV.1, hw.2, hl.1]
    simpa only [abs_of_pos (by norm_num : (0 : ℝ) < 0.3)] using sq_lt_sq.mp h

/-- If the fast-speed lower bound persists until the first hit, continuity
prevents a reversal and the crest must be reached within 0.000018 time units. -/
theorem fast_crossing {Q p : ℝ → ℝ} {s t : ℝ} (dt : t - s = 0.000018)
    (hQ : ∀ u ∈ Icc s t, HasDerivAt Q (p u) u) (cp : ContinuousOn p (Icc s t))
    (start : Q s = foot) (forward : 0 < p s)
    (stay : (∀ u ∈ Icc s t, Q u < foot + width) → ∀ u ∈ Icc s t, 0.058 < |p u|) :
    ∃ u ∈ Icc s t, Q u = foot + width := by
  have st : s ≤ t := by linarith
  have cQ : ContinuousOn Q (Icc s t) := fun u hu => (hQ u hu).continuousAt.continuousWithinAt
  by_contra miss
  have below : ∀ u ∈ Icc s t, Q u < foot + width := by
    intro u hu
    have sub := Icc_subset_Icc (le_refl s) hu.2
    by_contra! h
    obtain ⟨v, hv, eq⟩ := intermediate_value_Icc hu.1 (cQ.mono sub)
      (show foot + width ∈ Icc (Q s) (Q u) from ⟨by rw [start]; norm_num [width], h⟩)
    exact miss ⟨v, sub hv, eq⟩
  have pos : ∀ u ∈ Icc s t, 0.058 ≤ p u := by
    intro u hu
    have sub := Icc_subset_Icc (le_refl s) hu.2
    have h : 0 < p u := by
      by_contra! h
      obtain ⟨v, hv, eq⟩ := intermediate_value_Icc' hu.1 (cp.mono sub)
        (show (0 : ℝ) ∈ Icc (p u) (p s) from ⟨h, forward.le⟩)
      have low := stay below v (sub hv)
      rw [eq, abs_zero] at low
      norm_num at low
    simpa only [abs_of_pos h] using (stay below u hu).le
  rw [← uIcc_of_le st] at hQ cp
  have iP : IntervalIntegrable p volume s t := cp.intervalIntegrable
  have h := intervalIntegral.integral_mono_on st intervalIntegrable_const iP pos
  rw [intervalIntegral.integral_const, smul_eq_mul, dt,
    intervalIntegral.integral_eq_sub_of_hasDerivAt hQ iP, start] at h
  have ht := below t ⟨st, le_rfl⟩
  unfold width at ht
  linarith

/-- Reversal preserves initial kinetic energy. The subsequent loss rules out
a return to the crest, even with the full net work allowance. -/
theorem reversed_reject {v work loss : ℝ} (hv : 0.286 ≤ v ∧ v ≤ 0.288)
    (hw : work ≤ 0.0000075) (hl : 0.0027783 ≤ loss) :
    (-v) ^ 2 / 2 + work - loss < crest - 0.00049 ∧
    ¬ ∃ u : ℝ, crest + u ^ 2 / 2 ≤ (-v) ^ 2 / 2 + work - loss := by
  have high : v ^ 2 ≤ (0.288 : ℝ) ^ 2 := sq_le_sq' (by linarith [hv.1]) hv.2
  have h : (-v) ^ 2 / 2 + work - loss < crest - 0.00049 := by
    rw [crest_value, neg_sq]
    linarith
  exact ⟨h, excludes_crest (by linarith)⟩

end Barrier

#print axioms Barrier.crest_value
#print axioms Barrier.ramp_integral
#print axioms Barrier.ramp_budgets
#print axioms Barrier.reversal_loss
#print axioms Barrier.excludes_crest
#print axioms Barrier.slow_reject
#print axioms Barrier.fast_speed
#print axioms Barrier.fast_crossing
#print axioms Barrier.reversed_reject
