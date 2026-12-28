import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R339. A joint click and the variance of squared centered energies.

All sums over pairs are ordered with multiplicity. Normalized pair
averages divide by the square of the number of indices. The finite
identity is independent of any proposed measurement implementation.
-/

namespace Clicks339
noncomputable section
open Finset Real

variable {ι : Type*} [Fintype ι]

def mean (f : ι → ℝ) : ℝ := (∑ i, f i) / (Fintype.card ι : ℝ)
def centered (E : ι → ℝ) (i : ι) : ℝ := E i - mean E
def radius (E : ι → ℝ) (i : ι) : ℝ := (centered E i)^2
def scatter (f : ι → ℝ) : ℝ := ∑ i, (f i - mean f)^2
def variance (f : ι → ℝ) : ℝ := scatter f / (Fintype.card ι : ℝ)
def pairMean (p : ι → ι → ℝ) : ℝ :=
  (∑ i, ∑ j, p i j) / (Fintype.card ι : ℝ)^2

def product (E : ι → ℝ) (i j : ι) : ℝ :=
  ((centered E i - centered E j) * (centered E i + centered E j))^2

theorem factor (E : ι → ℝ) (i j : ι) :
    product E i j = (radius E i - radius E j)^2 := by
  unfold product radius
  ring

theorem sine_identity (t x y : ℝ) :
    sin (t*(x-y))^2 * sin (t*(x+y))^2 = (cos (2*t*x) - cos (2*t*y))^2 / 4 := by
  rw [Real.cos_sub_cos, show (2*t*x + 2*t*y)/2 = t*(x+y) by ring,
      show (2*t*x - 2*t*y)/2 = t*(x-y) by ring]
  ring

variable [Nonempty ι]

theorem centered_sum (f : ι → ℝ) : ∑ i, centered f i = 0 := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  simp only [centered, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul,
    mean, mul_div_cancel₀ _ hn.ne', sub_self]

theorem pair_identity (f : ι → ℝ) :
    (∑ i, ∑ j, (f i - f j)^2) = 2 * (Fintype.card ι : ℝ) * scatter f := by
  have he (i j : ι) : (f i - f j)^2 =
      (centered f i)^2 + (centered f j)^2 - (2 * centered f i) * centered f j := by
    unfold centered
    ring
  simp only [he, sum_sub_distrib, sum_add_distrib, ← Finset.mul_sum, centered_sum,
    mul_zero, sub_zero, sum_const, card_univ, nsmul_eq_mul]
  unfold centered scatter
  ring

theorem product_sum (E : ι → ℝ) :
    (∑ i, ∑ j, product E i j) =
      2 * (Fintype.card ι : ℝ) * ∑ i, (centered E i ^ 2 - mean (radius E))^2 := by
  simp only [factor]
  exact pair_identity (radius E)

omit [Nonempty ι] in
theorem scatter_zero (f : ι → ℝ) :
    scatter f = 0 ↔ ∀ i, f i = mean f := by
  rw [scatter, sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg _)]
  simp [sub_eq_zero]

theorem product_zero (E : ι → ℝ) :
    (∑ i, ∑ j, product E i j) = 0 ↔ ∀ i, (centered E i)^2 = mean (radius E) := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  simp only [factor]
  rw [pair_identity, mul_eq_zero, or_iff_right (by positivity), scatter_zero]
  rfl

theorem product_mean (E : ι → ℝ) : pairMean (product E) = 2 * variance (radius E) := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  simp only [pairMean, factor, pair_identity, variance]
  field_simp

theorem stability (E : ι → ℝ) {click : ι → ι → ℝ} {L U : ℝ}
    (hl : ∀ i j, L * product E i j ≤ click i j)
    (hu : ∀ i j, click i j ≤ U * product E i j) :
    2 * L * variance (radius E) ≤ pairMean click ∧
      pairMean click ≤ 2 * U * variance (radius E) := by
  have eq (c : ℝ) : 2 * c * variance (radius E) = pairMean (fun i j => c * product E i j) := by
    rw [mul_comm 2 c, mul_assoc, ← product_mean]
    simp only [pairMean, ← Finset.mul_sum, mul_div_assoc]
  rw [eq, eq U]
  exact ⟨div_le_div_of_nonneg_right
    (sum_le_sum fun i _ => sum_le_sum fun j _ => hl i j) (sq_nonneg _),
    div_le_div_of_nonneg_right
    (sum_le_sum fun i _ => sum_le_sum fun j _ => hu i j) (sq_nonneg _)⟩

def click (E : ι → ℝ) (t : ℝ) (i j : ι) : ℝ :=
  sin (t * (centered E i - centered E j))^2 * sin (t * (centered E i + centered E j))^2

theorem click_mean (E : ι → ℝ) (t : ℝ) :
    pairMean (click E t) = variance (fun i => cos (2*t*centered E i)) / 2 := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  unfold pairMean
  simp only [click, sine_identity, div_eq_mul_inv, ← Finset.sum_mul]
  rw [pair_identity (fun i => cos (2*t*centered E i)), variance]
  field_simp
  ring

theorem variance_zero (f : ι → ℝ) :
    variance f = 0 ↔ ∀ i j, f i = f j := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  rw [variance, div_eq_zero_iff, or_iff_left hn.ne', scatter_zero]
  constructor
  · exact fun h i j => (h i).trans (h j).symm
  · intro h i
    unfold mean
    have hs : ∑ j, f j = ∑ _j : ι, f i := sum_congr rfl fun j _ => h j i
    rw [hs, sum_const, card_univ, nsmul_eq_mul, mul_div_cancel_left₀ _ hn.ne']

/-- On the first monotonic arc of cosine the click test distinguishes
all unequal squared centered energies. -/
theorem no_alias (E : ι → ℝ) {t : ℝ} (ht : 0 < t)
    (ha : ∀ i, |2*t*centered E i| ≤ Real.pi) :
    pairMean (click E t) = 0 ↔ ∀ i j, radius E i = radius E j := by
  rw [click_mean, div_eq_zero_iff, or_iff_left (by norm_num : (2 : ℝ) ≠ 0), variance_zero]
  have hcos (i : ι) : cos |2*t*centered E i| = cos (2*t*centered E i) := Real.cos_abs _
  constructor
  · intro h i j
    have he : |2*t*centered E i| = |2*t*centered E j| :=
      Real.strictAntiOn_cos.injOn ⟨abs_nonneg _, ha i⟩ ⟨abs_nonneg _, ha j⟩
        ((hcos i).trans ((h i j).trans (hcos j).symm))
    have hs := congrArg (fun x : ℝ => x^2) he
    simp only [sq_abs, mul_pow] at hs
    exact mul_left_cancel₀ (by positivity : (2 : ℝ)^2 * t^2 ≠ 0) hs
  · intro h i j
    rw [← hcos i, ← hcos j, abs_mul, abs_mul (2*t) (centered E j)]
    have he : |centered E i| = |centered E j| := by
      rw [← Real.sqrt_sq_eq_abs, ← Real.sqrt_sq_eq_abs (centered E j)]
      exact congrArg Real.sqrt (h i j)
    rw [he]

end

#print axioms factor
#print axioms sine_identity
#print axioms centered_sum
#print axioms pair_identity
#print axioms product_sum
#print axioms scatter_zero
#print axioms product_zero
#print axioms product_mean
#print axioms stability
#print axioms click_mean
#print axioms variance_zero
#print axioms no_alias

end Clicks339
