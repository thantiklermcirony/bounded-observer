import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace Inside538.Certificate

theorem rowBalance {I : Type*} [Fintype I] (A : I → I → ℝ) (h y : I → ℝ)
    (fixed : ∀ i, ∑ j, A i j * h j = h i) :
    (∑ i, ∑ j, A i j * h i * h j * (y i)^2) = ∑ i, (h i * y i)^2 := by
  apply sum_congr rfl
  intro i _
  calc
    _ = ∑ j, (A i j * h j) * (h i * (y i)^2) := by
      apply sum_congr rfl
      intro j _
      ring
    _ = _ := by rw [← sum_mul, fixed i]; ring

theorem squareIdentity {I : Type*} [Fintype I] (A : I → I → ℝ) (h y : I → ℝ)
    (symm : ∀ i j, A i j = A j i)
    (fixed : ∀ i, ∑ j, A i j * h j = h i) :
    (∑ i, ∑ j, A i j * h i * h j * (y i - y j)^2) =
      2 * ((∑ i, (h i * y i)^2) - ∑ i, ∑ j, A i j * (h i * y i) * (h j * y j)) := by
  have left := rowBalance A h y fixed
  have right : (∑ i, ∑ j, A i j * h i * h j * (y j)^2) = ∑ i, (h i * y i)^2 := by
    rw [sum_comm]
    refine Eq.trans ?_ left
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    rw [symm j i]
    ring
  calc
    _ = ∑ i, ∑ j, (A i j * h i * h j * (y i)^2 + A i j * h i * h j * (y j)^2 -
        2 * (A i j * (h i * y i) * (h j * y j))) := by
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro j _
      ring
    _ = _ := by
      simp only [sum_sub_distrib, sum_add_distrib]
      rw [left, right, ← two_mul, mul_sub]
      simp only [mul_sum]

theorem quadraticBound {I : Type*} [Fintype I] (A : I → I → ℝ) (h x : I → ℝ)
    (symm : ∀ i j, A i j = A j i) (pos : ∀ i j, 0 ≤ A i j) (hp : ∀ i, 0 < h i)
    (fixed : ∀ i, ∑ j, A i j * h j = h i) :
    (∑ i, ∑ j, A i j * x i * x j) ≤ ∑ i, (x i)^2 := by
  let y := fun i => x i / h i
  have hy : ∀ i, h i * y i = x i := fun i => mul_div_cancel₀ (x i) (hp i).ne'
  have sq := squareIdentity A h y symm fixed
  have hn : 0 ≤ ∑ i, ∑ j, A i j * h i * h j * (y i - y j)^2 :=
    sum_nonneg fun i _ => sum_nonneg fun j _ =>
      mul_nonneg (mul_nonneg (mul_nonneg (pos i j) (hp i).le) (hp j).le) (sq_nonneg _)
  simp_rw [hy] at sq
  linarith only [sq, hn]

theorem minimaxBound {I K : Type*} [Fintype I] [Fintype K]
    (A : I → I → ℝ) (h x : I → ℝ) (w : K → ℝ) (f : K → (I → ℝ) → ℝ) (t : ℝ)
    (symm : ∀ i j, A i j = A j i) (pos : ∀ i j, 0 ≤ A i j) (hp : ∀ i, 0 < h i)
    (fixed : ∀ i, ∑ j, A i j * h j = h i) (wp : ∀ k, 0 ≤ w k)
    (form : ∀ v, (∑ k, w k * f k v) = ∑ i, ∑ j, A i j * v i * v j)
    (active : ∀ k, f k h = 1) (z : 0 < ∑ i, (h i)^2)
    (unit : ∑ i, (x i)^2 = 1) (lower : ∀ k, t ≤ f k x) :
    t ≤ 1 / (∑ i, (h i)^2) := by
  have weights : (∑ k, w k) = ∑ i, (h i)^2 := by
    calc
      _ = ∑ k, w k * f k h := by simp only [active, mul_one]
      _ = _ := form h
      _ = ∑ i, (h i)^2 := by
        apply sum_congr rfl
        intro i _
        calc
          _ = ∑ j, A i j * h j * h i := by
            apply sum_congr rfl
            intro j _
            ring
          _ = _ := by rw [← sum_mul, fixed i, sq]
  rw [le_div_iff₀ z, mul_comm, ← weights, sum_mul]
  calc
    _ ≤ ∑ k, w k * f k x := sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (lower k) (wp k)
    _ = _ := form x
    _ ≤ ∑ i, (x i)^2 := quadraticBound A h x symm pos hp fixed
    _ = 1 := unit

end Inside538.Certificate

#print axioms Inside538.Certificate.rowBalance
#print axioms Inside538.Certificate.squareIdentity
#print axioms Inside538.Certificate.quadraticBound
#print axioms Inside538.Certificate.minimaxBound
