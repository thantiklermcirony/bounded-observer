import InsideKernel.Law

open InsideKernel.Reconstruction
open scoped ComplexOrder

namespace Pair411

variable {M : Type*} [Monoid M] [StarMul M]

theorem diagonal {W : M → ℂ} (two : LawOfTwo W) (g : M) :
    0 ≤ 2 * (W (star g * g)^2 - W ((star g * g) * (star g * g))) := by
  have h := two 2 ![1, Equiv.swap 0 1] ![![g, g], ![g, g]] ![1, -1]
  have s2 : (Equiv.swap (0 : Fin 2) 1) * (Equiv.swap (0 : Fin 2) 1) = 1 :=
    Equiv.swap_mul_self _ _
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one,
    inv_one, mul_one, one_mul, Equiv.swap_inv, s2, side_one, side_swap, Fin.prod_univ_two,
    Equiv.Perm.one_apply, Equiv.swap_apply_left, Equiv.swap_apply_right,
    RCLike.star_def, map_neg, map_one] at h
  convert h using 1
  ring

theorem reversalBudget {ι : Type*} [Fintype ι] (A : ι → ι → ℂ) (d : ℝ)
    (reverse : ∀ i, ∑ j, ((A i j).re * (A j i).re + (A i j).im * (A j i).im) = 1)
    (budget : ∑ i, ∑ j, ((A i j).re^2 + (A i j).im^2) ≤ d^2) :
    (Fintype.card ι : ℝ) ≤ d^2 := by
  let b := fun i j => (A i j).re^2 + (A i j).im^2
  have h : ∑ i, ∑ j, (2 * ((A i j).re * (A j i).re + (A i j).im * (A j i).im)) ≤
      ∑ i, ∑ j, (b i j + b j i) := by
    refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
    dsimp [b]
    linarith [sq_nonneg ((A i j).re - (A j i).re), sq_nonneg ((A i j).im - (A j i).im)]
  simp only [← Finset.mul_sum, reverse, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    mul_one, Finset.sum_add_distrib] at h
  rw [Finset.sum_comm (f := fun i j => b j i)] at h
  change ∑ i, ∑ j, b i j ≤ d^2 at budget
  linarith

theorem signWitness (a k rest : ℝ) (ha : 0 < a) (h : a < k) (hp : 0 < rest) :
    (1 - k / a) * rest < 0 := by
  exact mul_neg_of_neg_of_pos (sub_neg.mpr ((one_lt_div ha).mpr h)) hp

theorem halfCount (N : ℕ) :
    N ≤ 2 * ((N + 1) / 2) ∧ (0 < N → 2 * (((N + 1) / 2) - 1) < N) := by
  omega

end Pair411

#print axioms Pair411.diagonal
#print axioms Pair411.reversalBudget
#print axioms Pair411.signWitness
#print axioms Pair411.halfCount
