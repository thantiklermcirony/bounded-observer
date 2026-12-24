import Mathlib

namespace BO99.Capacity
open Finset
noncomputable section

variable {ι : Type*} [Fintype ι]

theorem cut (p a b : ι → ℝ) (m : ℝ)
    (norm : ∑ i, p i = 1) (mass : ∀ i, m ≤ p i)
    (upper : ∀ i, a i ≤ 1) (lower : ∀ i, 0 ≤ b i) :
    m * (∑ i, (1 - a i + b i)) ≤ 1 - ∑ i, p i * (a i - b i) := by
  rw [Finset.mul_sum]
  conv_rhs => lhs; rw [← norm]
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  have hi : 0 ≤ 1 - a i + b i := add_nonneg (sub_nonneg.mpr (upper i)) (lower i)
  exact (mul_le_mul_of_nonneg_right (mass i) hi).trans_eq (by ring)

theorem odd_limit (p a b : ι → ℝ) (m : ℝ) (k : ℕ)
    (odd : Odd (Fintype.card ι)) (nonneg : 0 ≤ m)
    (norm : ∑ i, p i = 1) (mass : ∀ i, m ≤ p i)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hb : ∀ i, 0 ≤ b i ∧ b i ≤ 1)
    (rank : ∑ i, (a i + b i) = 2*(k : ℝ)) :
    ∑ i, p i * (a i - b i) ≤ 1 - m := by
  obtain ⟨l,hl⟩ := odd
  have card : (Fintype.card ι : ℝ) = 2*(l:ℝ)+1 := by exact_mod_cast hl
  rw [sum_add_distrib] at rank
  by_cases hk : k ≤ l
  · have s := cut p a b m norm mass (fun i => (ha i).2) (fun i => (hb i).1)
    have p0 : 0 ≤ ∑ i, b i := sum_nonneg fun i _ => (hb i).1
    have sz : 1 ≤ ∑ i, (1 - a i + b i) := by
      rw [sum_add_distrib,sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul,mul_one]
      linarith [show (k:ℝ) ≤ l by exact_mod_cast hk]
    linarith [mul_le_mul_of_nonneg_left sz nonneg]
  · have s := cut p a b m norm mass (fun i => (ha i).2) (fun i => (hb i).1)
    have hkg : l + 1 ≤ k := Nat.lt_of_not_ge hk
    have p0 : ∑ i, a i ≤ Fintype.card ι := by
      simpa using sum_le_sum (s:=univ) (fun i _ => (ha i).2)
    have sz : 1 ≤ ∑ i, (1 - a i + b i) := by
      rw [sum_add_distrib,sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul,mul_one]
      linarith [show (l:ℝ)+1 ≤ k by exact_mod_cast hkg]
    linarith [mul_le_mul_of_nonneg_left sz nonneg]

theorem lost_mass (a b : ι → ℝ) (p : ι → ℝ)
    (norm : ∑ i, p i = 1) (j : ι) [DecidableEq ι]
    (other : ∀ i, i ≠ j → a i = 1 ∧ b i = 0)
    (overlap : a j = b j) : ∑ i, p i * (a i - b i) = 1 - p j := by
  rw [← norm,← add_sum_erase _ _ (mem_univ j),← add_sum_erase _ p (mem_univ j)]
  rw [overlap,sub_self,mul_zero,zero_add,add_sub_cancel_left]
  refine sum_congr rfl fun i hi => ?_
  obtain ⟨ha,hb⟩ := other i (ne_of_mem_erase hi)
  rw [ha,hb,sub_zero,mul_one]

#print axioms cut
#print axioms odd_limit
#print axioms lost_mass
end
end BO99.Capacity
