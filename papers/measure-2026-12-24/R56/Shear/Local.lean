import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Scalar algebra for a localized curvature test. Y and Z denote the squared
L² norms of Δφ and ∇φ. B is the integral of h Δφ, S the squared shear
norm, I the Ricci integral against ∇φ, and q a residual. The input
inequalities and the constant-curvature data are geometric hypotheses.
-/
namespace LocalCurvature

variable {Y Z B S I q d K : ℝ}

/-- Only positivity of S is needed for this sign implication. -/
theorem negative (hs : 0 < S) (ht : 4*B^2 ≤ S*(2*Y/3-I))
    (h : Y*S < 6*B^2) : I < 0 := by
  by_contra! hi
  linarith [mul_nonneg hs.le hi]

/-- The smallest possible amplitude over residuals bounded by d. -/
theorem amplitude (hq : |q| ≤ d) :
    max (2*|B|-d) 0 ≤ |2*B+q| := by
  have h := abs_add_le (2*B+q) (-q)
  rw [add_neg_cancel_right, abs_neg, abs_mul, abs_of_pos zero_lt_two] at h
  exact max_le (by linarith) (abs_nonneg _)

theorem attained (B d : ℝ) (hd : 0 ≤ d) :
    ∃ q : ℝ, |q| ≤ d ∧ |2*B+q| = max (2*|B|-d) 0 := by
  by_cases h : 2*|B| ≤ d
  · refine ⟨-(2*B), ?_, ?_⟩
    · rwa [abs_neg, abs_mul, abs_of_pos zero_lt_two]
    · rw [add_neg_cancel, abs_zero, max_eq_right (sub_nonpos.mpr h)]
  rw [max_eq_left (sub_nonneg.mpr (le_of_not_ge h))]
  rcases le_total 0 B with hp | hn
  · rw [abs_of_nonneg hp] at h ⊢
    exact ⟨-d, by rw [abs_neg, abs_of_nonneg hd],
      by rw [abs_of_nonneg (by linarith : 0 ≤ 2*B + -d), sub_eq_add_neg]⟩
  · rw [abs_of_nonpos hn] at h ⊢
    exact ⟨d, by rw [abs_of_nonneg hd],
      by rw [abs_of_nonpos (by linarith : 2*B+d ≤ 0)]; ring⟩

/-- Quantitative upper bound with no need to assume d is small. -/
theorem upper_bound (hs : 0 < S) (hq : |q| ≤ d)
    (ht : (2*B+q)^2 ≤ S*(2*Y/3-I)) :
    I ≤ 2*Y/3 - (max (2*|B|-d) 0)^2/S := by
  have hsq := pow_le_pow_left₀ (le_max_right (2*|B|-d) 0) (amplitude (B := B) hq) 2
  rw [sq_abs] at hsq
  rw [le_sub_comm, div_le_iff₀ hs]
  exact (hsq.trans ht).trans_eq (mul_comm _ _)

theorem robust_negative (hs : 0 < S) (hq : |q| ≤ d)
    (ht : (2*B+q)^2 ≤ S*(2*Y/3-I))
    (hm : d < 2*|B|) (h : 2*S*Y < 3*(2*|B|-d)^2) : I < 0 := by
  have u := upper_bound hs hq ht
  rw [max_eq_left (sub_nonneg.mpr hm.le)] at u
  apply lt_of_le_of_lt u
  rw [sub_neg, lt_div_iff₀ hs]
  linarith

/-- Saturation when Ric = 2K g and the scalar profile supplies B and S. -/
theorem constant_saturation (hb : B = (Y-3*K*Z)/3) (hs : S = 2*(Y-3*K*Z)/3) :
    4*B^2 = S*(2*Y/3-2*K*Z) := by
  rw [hb, hs]
  ring

theorem constant_ratio (hy : 0 < Y) (hs : 0 < S)
    (hb : B = (Y-3*K*Z)/3) (hS : S = 2*(Y-3*K*Z)/3) :
    6*B^2/(Y*S) = 1-3*K*Z/Y := by
  have sat := constant_saturation hb hS
  field_simp
  linarith

/-- For this family, the exact strict threshold is equivalent to K < 0. -/
theorem constant_threshold (hy : 0 < Y) (hz : 0 < Z) (hs : 0 < S)
    (hb : B = (Y-3*K*Z)/3) (hS : S = 2*(Y-3*K*Z)/3) :
    Y*S < 6*B^2 ↔ K < 0 := by
  rw [← one_lt_div (mul_pos hy hs), constant_ratio hy hs hb hS]
  constructor
  · intro h
    by_contra! hn
    have : 0 ≤ 3*K*Z/Y := div_nonneg
      (mul_nonneg (mul_nonneg (by norm_num) hn) hz.le) hy.le
    linarith
  · intro h
    have : 3*K*Z/Y < 0 := div_neg_of_neg_of_pos
      (mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (by norm_num) h) hz) hy
    linarith

#print axioms negative
#print axioms amplitude
#print axioms attained
#print axioms upper_bound
#print axioms robust_negative
#print axioms constant_saturation
#print axioms constant_ratio
#print axioms constant_threshold
end LocalCurvature
