import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Finite inequalities after the matrix integral is reduced to a partition.
Inputs to these statements are separated explicitly from the written proof. -/
namespace Places
open Finset
theorem pairCount {ι : Type*} [Fintype ι] [DecidableEq ι] (n : ι → ℝ)
    (one : ∀ i, 1 ≤ n i) (q : ℝ) (mass : ∑ i, n i = q) :
    q * ((Fintype.card ι : ℝ)-1) ≤ ∑ i, n i * (q-n i) := by
  have per (i : ι) : (Fintype.card ι : ℝ)-1 ≤ q-n i := by
    have a : ∑ _j : ι, (1 : ℝ) ≤ ∑ j, (if j = i then 1 else n j) := by
      apply sum_le_sum
      intro j _
      split
      · exact le_rfl
      · exact one j
    have b : ∑ j, (if j = i then 1 else n j) = q + (1-n i) := by
      calc
        _ = ∑ j, (n j + if j = i then 1-n i else 0) := by
          apply sum_congr rfl
          intro j _
          split
          · subst j
            linarith
          · linarith
        _ = _ := by simp [sum_add_distrib,mass]
    rw [b] at a
    simp only [sum_const,card_univ,nsmul_eq_mul,mul_one] at a
    linarith
  calc
    _ = ∑ i, n i * ((Fintype.card ι : ℝ)-1) := by rw [← sum_mul, mass]
    _ ≤ _ := sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (per i) (by linarith [one i]))

/-- Strict loss of every nontrivial partition with a sufficiently
unfavorable pair budget. k here is the group count minus one. -/
theorem collapse (F q k t d : ℝ) (hd : 0 ≤ d) (hk : 0 < k)
    (qt : q*k ≤ t) (loss : F ≤ k - d*t) (big : 1 < q*d) : F < 0 := by
  have a := mul_le_mul_of_nonneg_left qt hd
  have b := mul_lt_mul_of_pos_right big hk
  linarith

theorem fourth (F q k t : ℝ) (large : 4 ≤ q) (hk : 0 < k)
    (qt : q*k ≤ t) (loss : F ≤ k - 11/40*t) : F < 0 := by
  exact collapse F q k t (11/40) (by norm_num) hk qt loss (by linarith)

theorem third (K F : ℝ) (test : -(7/25) ≤ K) (candidate : 2 + 6*K ≤ F) :
    8/25 ≤ F := by linarith

/-- M is the mass of a small cell with at least two groups. -/
theorem cell (M k t d : ℝ) (hd : 0 ≤ d) (hk : 0 < k)
    (count : M*k ≤ t) (maximal : d*t ≤ k) : M*d ≤ 1 := by
  have a := mul_le_mul_of_nonneg_left count hd
  apply le_of_mul_le_mul_right _ hk
  linarith

theorem split (n a : ℝ) (hn : 1 < n) (ha : 1 ≤ 8*a) :
    0 < (n-1)*(1-n*(1/2-4*a)) := by
  have h := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ n by linarith)
    (show 1/2-4*a ≤ 0 by linarith)
  exact mul_pos (by linarith) (by linarith)

theorem intermediate (a x : ℝ) (ha : 0 ≤ a) (hx : 0 ≤ x) (hy : 4*x ≤ 1) :
    max (a-x) 0 ≤ (1-4*x)*a + (4*x)*max (a-1/4) 0 := by
  have u := mul_le_mul_of_nonneg_left (le_max_left (a-1/4) (0:ℝ))
    (show 0 ≤ 4*x by linarith)
  have v := mul_nonneg (show 0 ≤ 1-4*x by linarith) ha
  have w := mul_nonneg (show 0 ≤ 4*x by linarith) (le_max_right (a-1/4) 0)
  apply max_le <;> linarith
end Places

#print axioms Places.collapse
#print axioms Places.fourth
#print axioms Places.third
#print axioms Places.cell
#print axioms Places.split
#print axioms Places.intermediate

#print axioms Places.pairCount
