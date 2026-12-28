import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R338. Two samples of a normalized trace.

After phase alignment the first sample has coordinates (a,0).
The second sample averages the squares of the same unit phases.
All entries receive equal weight, including repeated eigenvalues.
-/

namespace Return338
noncomputable section
open Finset Real

variable {ι : Type*} [Fintype ι]

def avg (f : ι → ℝ) : ℝ := (∑ i, f i) / (Fintype.card ι : ℝ)
def z (x y : ι → ℝ) : ℝ := avg (fun i => x i ^ 2 - y i ^ 2)
def w (x y : ι → ℝ) : ℝ := avg (fun i => 2 * x i * y i)
def magnitude (x y : ι → ℝ) : ℝ := √((z x y)^2 + (w x y)^2)

variable {x y : ι → ℝ}

theorem real_le (x y : ι → ℝ) : z x y ≤ magnitude x y := by
  calc
    _ ≤ |z x y| := le_abs_self _
    _ = √((z x y)^2) := (Real.sqrt_sq_eq_abs _).symm
    _ ≤ _ := Real.sqrt_le_sqrt (le_add_of_nonneg_right (sq_nonneg _))

theorem imag_zero (hy : ∑ i, y i = 0) (hx : ∀ i, x i = avg x) : w x y = 0 := by
  unfold w avg
  simp only [hx, ← Finset.mul_sum, hy, mul_zero, zero_div]

variable [Nonempty ι]

theorem variance (hc : ∀ i, x i ^ 2 + y i ^ 2 = 1) :
    z x y - (2*(avg x)^2 - 1) = 2 * avg (fun i => (x i - avg x)^2) := by
  have hk : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have he (i : ι) : x i ^ 2 - y i ^ 2 =
      2*(x i - avg x)^2 + (4*avg x)*x i - (2*(avg x)^2 + 1) := by
    linarith [hc i]
  unfold z
  rw [avg]
  simp only [he, sum_sub_distrib, sum_add_distrib, ← Finset.mul_sum, sum_const,
    card_univ, nsmul_eq_mul]
  conv_rhs => rhs; rw [avg]
  generalize (∑ i, (x i - avg x)^2) = v
  unfold avg
  field_simp
  ring

theorem real_bound (hc : ∀ i, x i ^ 2 + y i ^ 2 = 1) :
    2*(avg x)^2 - 1 ≤ z x y := by
  rw [← sub_nonneg, variance hc]
  exact mul_nonneg (by norm_num) (div_nonneg
    (sum_nonneg fun _ _ => sq_nonneg _) (by positivity))

theorem bound (hc : ∀ i, x i ^ 2 + y i ^ 2 = 1) :
    2*(avg x)^2 - 1 ≤ magnitude x y := (real_bound hc).trans (real_le x y)

theorem real_equality (hc : ∀ i, x i ^ 2 + y i ^ 2 = 1) :
    z x y = 2*(avg x)^2 - 1 ↔ ∀ i, x i = avg x := by
  have hk : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  rw [← sub_eq_zero, variance hc]
  have av (f : ι → ℝ) : 2 * avg f = 0 ↔ ∑ i, f i = 0 := by
    simp [avg, div_eq_zero_iff, hk.ne']
  rw [av, sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg _)]
  simp [sub_eq_zero]

theorem equality (hc : ∀ i, x i ^ 2 + y i ^ 2 = 1)
    (hy : ∑ i, y i = 0) (ha : 1/2 ≤ (avg x)^2) :
    magnitude x y = 2*(avg x)^2 - 1 ↔ ∀ i, x i = avg x := by
  constructor
  · intro he
    exact (real_equality hc).mp (le_antisymm ((real_le x y).trans he.le) (real_bound hc))
  · intro hx
    rw [magnitude, imag_zero hy hx, zero_pow (by decide : 2 ≠ 0), add_zero,
      Real.sqrt_sq_eq_abs, (real_equality hc).mpr hx, abs_of_nonneg (by linarith)]

omit [Nonempty ι] in
theorem balance (hc : ∀ i, x i ^ 2 + y i ^ 2 = 1)
    (hy : ∑ i, y i = 0) (hx : ∀ i, x i = avg x) (ha : |avg x| < 1) :
    (univ.filter (fun i => 0 < y i)).card = (univ.filter (fun i => y i < 0)).card := by
  let r := √(1 - (avg x)^2)
  have hr : 0 < r := by
    apply Real.sqrt_pos.mpr
    have h := pow_lt_pow_left₀ ha (abs_nonneg _) (by decide : 2 ≠ 0)
    rw [sq_abs, one_pow] at h
    exact sub_pos.mpr h
  have habs (i : ι) : |y i| = r := by
    have hs : y i ^ 2 = 1 - (avg x)^2 := by
      have hi := hc i
      rw [hx i] at hi
      linarith
    rw [← Real.sqrt_sq_eq_abs, hs]
  have hv (i : ι) : y i = (if 0 < y i then r else 0) - (if y i < 0 then r else 0) := by
    rcases lt_trichotomy (y i) 0 with hn | he | hp
    · rw [ite_eq_right hn.not_gt, ite_eq_left hn, zero_sub]
      have hi := habs i
      rw [abs_of_neg hn] at hi
      linarith
    · simp [he]
    · rw [ite_eq_left hp, ite_eq_right hp.not_gt, sub_zero, ← habs i, abs_of_pos hp]
  have hs := Finset.sum_congr (s₁ := univ) rfl (fun i _ => hv i)
  rw [hy, sum_sub_distrib, ← sum_filter, ← sum_filter, sum_const, sum_const,
      nsmul_eq_mul, nsmul_eq_mul] at hs
  have he := mul_right_cancel₀ hr.ne' (sub_eq_zero.mp hs.symm)
  exact_mod_cast he

theorem equality_counts (hc : ∀ i, x i ^ 2 + y i ^ 2 = 1)
    (hy : ∑ i, y i = 0) (ha : 1/2 ≤ (avg x)^2) (hu : |avg x| < 1)
    (he : magnitude x y = 2*(avg x)^2 - 1) :
    (univ.filter (fun i => 0 < y i)).card = (univ.filter (fun i => y i < 0)).card :=
  balance hc hy ((equality hc hy ha).mp he) hu

end

#print axioms real_le
#print axioms imag_zero
#print axioms variance
#print axioms real_bound
#print axioms bound
#print axioms real_equality
#print axioms equality
#print axioms balance
#print axioms equality_counts

end Return338
