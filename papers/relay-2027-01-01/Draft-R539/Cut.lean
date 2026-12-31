import InsideKernel.Law
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Inside539.Cut

open InsideKernel.Reconstruction Matrix
variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}

noncomputable def col (Q : QuantumWeb M n) (x : M) :
    EuclideanSpace ℂ (Fin n × Fin n) :=
  WithLp.toLp 2 fun t => Q.act x t.1 t.2

theorem dot (W : M → ℂ) (Q : QuantumWeb M n)
    (t : ∀ x, W x = (Q.act x).trace) (x y : M) :
    inner ℂ (col Q x) (col Q y) = W (y * star x) := by
  rw [t,map_mul,Q.echo,EuclideanSpace.inner_eq_star_dotProduct]
  simp [col,dotProduct,Fintype.sum_prod_type,trace,Matrix.mul_apply]

theorem self (W : M → ℂ) (Q : QuantumWeb M n)
    (t : ∀ x, W x = (Q.act x).trace) (x : M) :
    (W (x * star x)).re = ‖col Q x‖^2 := by
  rw [← dot W Q t x x,inner_self_eq_norm_sq_to_K]
  simp [pow_two]

theorem signed (W : M → ℂ) (law : Law W) (a b c d : M)
    (row : (W (a * star a)).re + (W (b * star b)).re = 1)
    (column : (W (c * star c)).re + (W (d * star d)).re = 1) :
    ‖W (c * star a) - W (d * star b)‖ ≤ 1 := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  have rep := fun j => (t j).symm
  rw [self W Q rep, self W Q rep] at row column
  rw [← dot W Q rep, ← dot W Q rep]
  apply le_trans (norm_sub_le _ _)
  have first := norm_inner_le_norm (𝕜 := ℂ) (col Q a) (col Q c)
  have second := norm_inner_le_norm (𝕜 := ℂ) (col Q b) (col Q d)
  nlinarith only [first, second, row, column,
    sq_nonneg (‖col Q a‖ - ‖col Q c‖), sq_nonneg (‖col Q b‖ - ‖col Q d‖)]

theorem cancelled (x z : ℂ) (unchanged : z*x=x) (separates : z ≠ 1) : x=0 := by
  exact (mul_eq_zero.mp (show (z-1) * x = 0 by
    rw [sub_mul,one_mul,unchanged,sub_self])).resolve_left (sub_ne_zero.mpr separates)

open Finset

theorem largeMinor {I : Type*} [Fintype I] [DecidableEq I]
    (a : I → I → ℂ) (eps : ℝ) (small : ∀ i j, i ≠ j → ‖a i j‖ ≤ eps)
    (large : ∀ i, (↑(Fintype.card I - 1) : ℝ) * eps < ‖a i i‖)
    (v : I → ℂ) (kernel : ∀ i, ∑ j, a i j * v j = 0) : ∀ i, v i = 0 := by
  intro k
  by_contra hk
  obtain ⟨i,_,best⟩ := exists_max_image univ (fun i => ‖v i‖) ⟨k,mem_univ k⟩
  have pos : 0 < ‖v i‖ := lt_of_lt_of_le (norm_pos_iff.mpr hk) (best k (mem_univ k))
  have bound : ‖∑ j ∈ univ.erase i, a i j * v j‖ ≤
      (↑(Fintype.card I - 1) : ℝ) * eps * ‖v i‖ := by
    calc
      _ ≤ ∑ j ∈ univ.erase i, ‖a i j * v j‖ := norm_sum_le _ _
      _ ≤ ∑ _j ∈ univ.erase i, eps * ‖v i‖ := by
        apply sum_le_sum
        intro j hj
        rw [norm_mul]
        exact (mul_le_mul_of_nonneg_left (best j (mem_univ j)) (norm_nonneg _)).trans
          (mul_le_mul_of_nonneg_right (small i j (mem_erase.mp hj).1.symm) pos.le)
      _ = _ := by rw [sum_const, nsmul_eq_mul, card_erase_of_mem (mem_univ i), card_univ, mul_assoc]
  have h := kernel i
  rw [← add_sum_erase _ _ (mem_univ i)] at h
  have eq := eq_neg_of_add_eq_zero_right h
  rw [eq,norm_neg,norm_mul] at bound
  exact (not_lt_of_ge bound) (mul_lt_mul_of_pos_right (large i) pos)

theorem visibleLimit {I : Type*} (support : Finset I) (strong : Finset I)
    (inc : strong ⊆ support) (v : I → ℝ) (b : ℝ) (total : ∀ i ∈ support, v i ≤ 1)
    (weak : ∀ i ∈ support, i ∉ strong → v i ≤ b) :
    ∑ i ∈ support, v i ≤ (strong.card : ℝ) + ((support.card-strong.card : ℕ) : ℝ)*b := by
  classical
  rw [← sum_sdiff inc, add_comm (strong.card : ℝ)]
  apply add_le_add
  · have cap := sum_le_sum (s := support \ strong) (f := v) (g := fun _ => b)
      (fun i hi => weak i (mem_sdiff.mp hi).1 (mem_sdiff.mp hi).2)
    simpa [card_sdiff_of_subset inc] using cap
  · have cap := sum_le_sum (s := strong) (f := v) (g := fun _ => (1:ℝ))
      (fun i hi => total i (inc hi))
    simpa using cap

end Inside539.Cut

#print axioms Inside539.Cut.dot
#print axioms Inside539.Cut.self
#print axioms Inside539.Cut.signed
#print axioms Inside539.Cut.cancelled
#print axioms Inside539.Cut.largeMinor
#print axioms Inside539.Cut.visibleLimit
