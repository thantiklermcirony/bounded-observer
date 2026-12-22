import Mathlib

/-!
Comparing two positive-temperature matrix kernels by one returning walk.
The matrices A and B are the nonnegative weights after the same energy shift,
with inverse temperature absorbed. All comparisons are entry by entry.
-/
noncomputable section
open Matrix NormedSpace
namespace InternalClock

variable {X : Type*} [Fintype X] [DecidableEq X]
  {A B : Matrix X X ℝ}

def nn (A : Matrix X X ℝ) := ∀ i j, 0 ≤ A i j
def below (A B : Matrix X X ℝ) := ∀ i j, A i j ≤ B i j

theorem positive_power (ha : nn A) (k : ℕ) : nn (A^k) := by
  induction k with
  | zero =>
    intro i j
    simp only [pow_zero,Matrix.one_apply]
    split <;> simp
  | succ k ih =>
    intro i j
    rw [pow_succ,Matrix.mul_apply]
    exact Finset.sum_nonneg fun x _ => mul_nonneg (ih i x) (ha x j)

theorem order_power (hb : nn B) (h : below B A) (k : ℕ) : below (B^k) (A^k) := by
  have ha : nn A := fun i j => (hb i j).trans (h i j)
  induction k with
  | zero => intro i j; simp
  | succ k ih =>
    intro i j
    rw [pow_succ,pow_succ,Matrix.mul_apply,Matrix.mul_apply]
    exact Finset.sum_le_sum fun x _ =>
      mul_le_mul (ih i x) (h x j) (hb x j) (positive_power ha k i x)

theorem one_return (hb : nn B) (h : below B A) (o r : X) (k : ℕ)
    (left : 0 < (A^k) o r) (right : 0 < (A^k) r o) (gap : B r r < A r r) :
    (B^(k+1+k)) o o < (A^(k+1+k)) o o := by
  have ha : nn A := fun i j => (hb i j).trans (h i j)
  have half : (B^(k+1)) o r < (A^(k+1)) o r := by
    rw [pow_succ,pow_succ,Matrix.mul_apply,Matrix.mul_apply]
    refine Finset.sum_lt_sum (fun x _ =>
      mul_le_mul (order_power hb h k o x) (h x r) (hb x r) (positive_power ha k o x))
      ⟨r,Finset.mem_univ _,?_⟩
    exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right (order_power hb h k o r) (hb r r))
      (mul_lt_mul_of_pos_left gap left)
  rw [pow_add B (k+1) k,pow_add A (k+1) k,Matrix.mul_apply,Matrix.mul_apply]
  refine Finset.sum_lt_sum (fun x _ =>
    mul_le_mul (order_power hb h (k+1) o x) (order_power hb h k x o)
      (positive_power hb k x o) (positive_power ha (k+1) o x)) ⟨r,Finset.mem_univ _,?_⟩
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left (order_power hb h k r o)
    (positive_power hb (k+1) o r)) (mul_lt_mul_of_pos_right half right)

open scoped Matrix.Norms.Operator in
theorem at_site (A : Matrix X X ℝ) (o : X) :
    HasSum (fun k : ℕ => (k.factorial : ℝ)⁻¹ * (A^k) o o) (exp A o o) := by
  have t := Matrix.hasSum_iff.mp (expSeries_hasSum_exp (𝕂 := ℝ) A) o o
  simpa only [expSeries_apply_eq, Matrix.smul_apply, smul_eq_mul] using! t

theorem warm_contrast (hb : nn B) (h : below B A) (o r : X) (k : ℕ)
    (left : 0 < (A^k) o r) (right : 0 < (A^k) r o) (gap : B r r < A r r) :
    0 < exp A o o - exp B o o := by
  have s := at_site A o
  have t := at_site B o
  rw [sub_pos,← s.tsum_eq,← t.tsum_eq]
  apply Summable.tsum_lt_tsum (i := k+1+k) _ _ t.summable s.summable
  · intro i
    exact mul_le_mul_of_nonneg_left (order_power hb h i o o) (by positivity)
  · exact mul_lt_mul_of_pos_left (one_return hb h o r k left right gap) (by positivity)

end InternalClock

#print axioms InternalClock.positive_power
#print axioms InternalClock.order_power
#print axioms InternalClock.one_return
#print axioms InternalClock.at_site
#print axioms InternalClock.warm_contrast
