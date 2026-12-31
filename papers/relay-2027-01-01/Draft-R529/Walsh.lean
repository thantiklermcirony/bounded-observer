import Mathlib.Analysis.SpecialFunctions.Log.Basic

import Witness

namespace Inside529.Walsh

open Finset
variable {I : Type} [Fintype I]

theorem swap (chi : I → I → ℝ) (a b : I → ℝ) (i : I) :
    (∑ j, chi i j*a j)*(∑ k, chi i k*b k) =
      ∑ j, ∑ k, chi i j*chi i k*(a j*b k) := by
  rw [sum_mul]
  apply sum_congr rfl
  intro j _
  rw [mul_sum]
  apply sum_congr rfl
  intro k _
  ring

variable [DecidableEq I]

theorem transform (chi : I → I → ℝ) (a b : I → ℝ) (N : ℝ)
    (orth : ∀ j k, ∑ i, chi i j*chi i k=if j=k then N else 0) :
    (∑ i, (∑ j, chi i j*a j)*(∑ k, chi i k*b k))=N*(∑ i, a i*b i) := by
  simp_rw [swap]
  rw [sum_comm,mul_sum]
  apply sum_congr rfl
  intro j _
  rw [sum_comm]
  simp_rw [← sum_mul,orth]
  simp

theorem energy (chi : I → I → ℝ) (c f : I → ℝ) (N Q : ℝ)
    (orth : ∀ j k, ∑ i, chi i j*chi i k=if j=k then N else 0)
    (expand : ∀ i, f i=∑ j, chi i j*c j)
    (scale : ∑ i, (f i)^2=N*Q) (size : 0 < N) :
    ∑ j, (c j)^2=Q := by
  apply mul_left_cancel₀ size.ne'
  simp_rw [sq]
  rw [← transform chi c c N orth,← scale]
  simp_rw [expand,sq]

theorem product (chi : I → I → ℝ) (f g : I → ℝ) (N : ℝ) (z : I)
    (orth : ∀ j k, ∑ i, chi i j*chi i k=if j=k then N else 0)
    (add : I → I → I) (law : ∀ i j k, chi i (add j k)=chi i j*chi i k) :
    (∑ i, chi i z*((∑ j, chi i j*f j)*(∑ k, chi i k*g k))) =
    N*(∑ j, ∑ k, if z=add j k then f j*g k else 0) := by
  simp_rw [swap,← law,mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  rw [sum_comm]
  apply sum_congr rfl
  intro k _
  simp_rw [← mul_assoc _ _ (f j*g k),← sum_mul,orth]
  simp

theorem convolution (chi : I → I → ℝ) (T : I → I → I → ℝ)
    (N : ℝ) (add : I → I → I)
    (orth : ∀ j k, ∑ i, chi i j*chi i k=if j=k then N else 0)
    (law : ∀ i j k, chi i (add j k)=chi i j*chi i k) (z : I) :
    (∑ i, chi i z*(∑ j, ∑ k, ∑ l, chi i j*chi i k*chi i l*T j k l)) =
    N*(∑ j, ∑ k, ∑ l, if z=add (add j k) l then T j k l else 0) := by
  simp_rw [← law,mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  rw [sum_comm]
  apply sum_congr rfl
  intro k _
  rw [sum_comm]
  apply sum_congr rfl
  intro l _
  simp_rw [← mul_assoc _ _ (T j k l),← sum_mul,orth]
  simp

theorem witness (chi : I → I → ℝ) (a b c f : I → ℝ) (z : I) (N Q d : ℝ)
    (orth : ∀ j k, ∑ i, chi i j*chi i k=if j=k then N else 0)
    (neutral : ∀ j, chi z j=1)
    (expand : ∀ i, f i=∑ j, chi i j*(a j*(b j*c j)))
    (scale : ∑ i, (f i)^2=N*Q) (size : 0 < N)
    (nn : ∀ i, 0 ≤ b i*c i) (mass : ∑ i, b i*c i ≤ 1)
    (dim : ∑ i, a i^2 ≤ d) :
    (f z)^4 ≤ d*Q := by
  have m := expand z
  simp_rw [neutral,one_mul] at m
  have h := energy chi _ f N Q orth expand scale size
  exact Inside529.Witness.dimension a b c d _ Q nn mass dim m.symm h

theorem floor (b v U d q : ℝ) (hv : 0 ≤ v) (hv' : v ≤ b) (hd : 0 ≤ d)
    (h : b^4 ≤ d*q) (hq : q ≤ U) (pos : 0 < U) :
    v^4/U ≤ d := by
  apply (div_le_iff₀ pos).mpr
  exact (pow_le_pow_left₀ hv hv' 4).trans (h.trans (mul_le_mul_of_nonneg_left hq hd))

end Inside529.Walsh

#print axioms Inside529.Walsh.swap
#print axioms Inside529.Walsh.transform
#print axioms Inside529.Walsh.energy
#print axioms Inside529.Walsh.product
#print axioms Inside529.Walsh.convolution
#print axioms Inside529.Walsh.witness
#print axioms Inside529.Walsh.floor
