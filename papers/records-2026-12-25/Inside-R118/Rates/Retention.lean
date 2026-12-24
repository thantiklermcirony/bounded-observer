import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Finite sector amplitudes for simultaneous decision and return.
   x i = sqrt (w i * p i), y i = sqrt (v i). The algebra allows signed entries.
   The physical reduction to such vectors is a separate written argument. -/
namespace Retention
open Finset
variable {ι : Type} [Fintype ι]

noncomputable def overlap (x y : ι → ℝ) : ℝ := ∑ i, x i * y i

theorem deficit (x y : ι → ℝ) (hy : ∑ i, y i ^ 2 = 1) :
    (∑ i, x i ^ 2) - overlap x y ^ 2 =
      ∑ i, (x i - overlap x y * y i) ^ 2 := by
  let J := overlap x y
  calc
    _ = (∑ i, x i ^ 2) - 2 * J * (∑ i, x i * y i) + J ^ 2 * (∑ i, y i ^ 2) := by
      rw [hy]
      dsimp [J, overlap]
      ring
    _ = _ := by
      rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      dsimp [J]
      ring

theorem nonnegative (x y : ι → ℝ) (hy : ∑ i, y i ^ 2 = 1) :
    0 ≤ (∑ i, x i ^ 2) - overlap x y ^ 2 := by
  rw [deficit x y hy]
  exact sum_nonneg fun _ _ => sq_nonneg _

theorem equality_iff (x y : ι → ℝ) (hy : ∑ i, y i ^ 2 = 1) :
    (∑ i, x i ^ 2) - overlap x y ^ 2 = 0 ↔ ∀ i, x i = overlap x y * y i := by
  rw [deficit x y hy, sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)]
  constructor
  · intro h i
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp (h i (mem_univ i)))
  · intro h i _
    rw [sub_eq_zero.mpr (h i)]
    simp

theorem strict_witness (x y f : ι → ℝ) (hy : ∑ i, y i ^ 2 = 1)
    (hfy : ∑ i, f i * y i ^ 2 = 0) (hfx : ∑ i, f i * x i ^ 2 ≠ 0) :
    0 < (∑ i, x i ^ 2) - overlap x y ^ 2 := by
  refine lt_of_le_of_ne (nonnegative x y hy) ?_
  intro he
  have h := (equality_iff x y hy).mp he.symm
  apply hfx
  calc
    _ = overlap x y ^ 2 * (∑ i, f i * y i ^ 2) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro i _
      rw [h i]
      ring
    _ = 0 := by rw [hfy, mul_zero]

theorem quantitative (x y f : ι → ℝ) (hy : ∑ i, y i ^ 2 = 1)
    (hfy : ∑ i, f i * y i ^ 2 = 0) (hf : ∀ i, |f i| ≤ 1) :
    |∑ i, f i * x i ^ 2| ^ 2 ≤
      4 * (∑ i, x i ^ 2) * ((∑ i, x i ^ 2) - overlap x y ^ 2) := by
  let J := overlap x y
  let u (i : ι) := f i * (x i + J * y i)
  let v (i : ι) := x i - J * y i
  have hv : (∑ i, v i ^ 2) = (∑ i, x i ^ 2) - J ^ 2 := (deficit x y hy).symm
  have hu : (∑ i, u i ^ 2) ≤ 4 * (∑ i, x i ^ 2) := by
    calc
      _ ≤ ∑ i, (x i + J * y i) ^ 2 := by
        apply sum_le_sum
        intro i _
        have h : (f i) ^ 2 ≤ 1 := by
          have ha := abs_le.mp (hf i)
          nlinarith [ha.1, ha.2]
        dsimp [u]
        rw [mul_pow]
        exact (mul_le_mul_of_nonneg_right h (sq_nonneg _)).trans_eq (one_mul _)
      _ = 4 * (∑ i, x i ^ 2) - 3 * (∑ i, v i ^ 2) := by
        rw [hv]
        have h : (∑ i, (x i + J * y i) ^ 2) =
            (∑ i, x i ^ 2) + 2 * J * (∑ i, x i * y i) + J ^ 2 * (∑ i, y i ^ 2) := by
          rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib]
          apply sum_congr rfl
          intro i _
          ring
        rw [h, hy]
        dsimp [J, overlap]
        ring
      _ ≤ _ := sub_le_self _ (mul_nonneg (by norm_num) (sum_nonneg fun _ _ => sq_nonneg _))
  have huv : (∑ i, f i * x i ^ 2) = ∑ i, u i * v i := by
    calc
      _ = (∑ i, f i * x i ^ 2) - J ^ 2 * (∑ i, f i * y i ^ 2) := by
        rw [hfy, mul_zero, sub_zero]
      _ = _ := by
        rw [mul_sum, ← sum_sub_distrib]
        apply sum_congr rfl
        intro i _
        dsimp [u, v]
        ring
  rw [sq_abs, huv, ← hv]
  exact (sum_mul_sq_le_sq_mul_sq univ u v).trans
    (mul_le_mul_of_nonneg_right hu (sum_nonneg fun _ _ => sq_nonneg _))

end Retention

#print axioms Retention.deficit
#print axioms Retention.nonnegative
#print axioms Retention.equality_iff
#print axioms Retention.strict_witness
#print axioms Retention.quantitative
