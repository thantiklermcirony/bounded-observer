import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.LinearAlgebra.Matrix.Notation

namespace Inside534.Reverse
open scoped RealInnerProductSpace
open Finset

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

variable {I : Type*} [Fintype I]

theorem quadratic (a b c : ℝ) (hb : 0 < b)
    (p : 0 ≤ b^2*c - 2*b*a + b*a) : a ≤ b*c := by
  by_contra! t
  nlinarith [mul_lt_mul_of_pos_left t hb]

theorem returnBound (x : I → V) (K : I → V → V) (c : ℝ) (hc : 0 < c)
    (adj : ∀ i u v, ⟪K i u, v⟫ = ⟪u, K i v⟫)
    (reference : ∀ u, ∑ i, ‖K i u‖ ^ 2 ≤ c * ‖u‖ ^ 2) :
    ‖∑ i, K i (x i)‖ ^ 2 ≤ c * ∑ i, ‖x i‖ ^ 2 := by
  let y := ∑ i, K i (x i)
  have step (i : I) : 0 ≤ c^2 * ‖x i‖^2 - 2*c*⟪K i (x i),y⟫ + ‖K i y‖^2 := by
    have h := sq_nonneg ‖c • x i - K i y‖
    rw [← real_inner_self_eq_norm_sq,inner_sub_left,inner_sub_right,inner_sub_right,
      real_inner_smul_left,real_inner_smul_right,real_inner_smul_left,real_inner_smul_right,
      real_inner_self_eq_norm_sq,real_inner_self_eq_norm_sq,real_inner_comm (x i) (K i y)] at h
    rw [adj]
    linarith
  have s := sum_nonneg (s := univ) (fun i _ => step i)
  rw [sum_add_distrib,sum_sub_distrib,← mul_sum,← mul_sum,← sum_inner] at s
  have sy : ⟪∑ i, K i (x i), y⟫ = ‖y‖^2 := real_inner_self_eq_norm_sq y
  rw [sy] at s
  exact quadratic _ _ _ hc (by linarith [reference y])

theorem filterNorm (P : V → V) (x : V) (b : ℝ)
    (h : ‖P x‖^2 ≤ ⟪x, P x⟫) :
    ‖b • x + (1-b) • P x‖^2 ≤ b^2*‖x‖^2 + (1-b^2)*⟪x,P x⟫ := by
  rw [← real_inner_self_eq_norm_sq,inner_add_left,inner_add_right,inner_add_right,
    real_inner_smul_left,real_inner_smul_left,real_inner_smul_left,real_inner_smul_left,
    real_inner_smul_right,real_inner_smul_right,real_inner_smul_right,real_inner_smul_right,
    real_inner_self_eq_norm_sq,real_inner_self_eq_norm_sq,real_inner_comm x (P x)]
  linarith [mul_le_mul_of_nonneg_left h (sq_nonneg (1-b))]

theorem filtered (P : I → V → V) (b a : ℝ) (hb : b^2 ≤ 1)
    (safe : ∀ i x, ‖P i x‖^2 ≤ ⟪x, P i x⟫)
    (game : ∀ x, ∑ i, ⟪x, P i x⟫ ≤ a * ‖x‖^2) (x : V) :
    ∑ i, ‖b • x + (1-b) • P i x‖^2 ≤
      ((Fintype.card I : ℝ)*b^2+(1-b^2)*a)*‖x‖^2 := by
  refine le_trans (sum_le_sum (s := univ) (fun i _ => filterNorm (P i) x b (safe i x))) ?_
  rw [sum_add_distrib,sum_const,card_univ,nsmul_eq_mul,← mul_sum]
  linarith [mul_le_mul_of_nonneg_left (game x) (sub_nonneg.mpr hb)]

theorem filteredReturn (P : I → V → V) (b a : ℝ) (hb : b^2 ≤ 1)
    (adj : ∀ i u v, ⟪P i u, v⟫ = ⟪u, P i v⟫)
    (safe : ∀ i x, ‖P i x‖^2 ≤ ⟪x, P i x⟫)
    (game : ∀ x, ∑ i, ⟪x, P i x⟫ ≤ a * ‖x‖^2)
    (hc : 0 < (Fintype.card I : ℝ)*b^2+(1-b^2)*a)
    (x : I → V) :
    ‖∑ i, (b • x i + (1-b) • P i (x i))‖^2 ≤
      ((Fintype.card I : ℝ)*b^2+(1-b^2)*a) * ∑ i, ‖x i‖^2 := by
  apply returnBound x (fun i u => b • u + (1-b) • P i u) _ hc
  · intro i u v
    simp only [inner_add_left,inner_add_right,real_inner_smul_left,real_inner_smul_right,adj]
  · exact filtered P b a hb safe game

theorem oneBit (P : Fin 8 → V → V)
    (adj : ∀ i u v, ⟪P i u, v⟫ = ⟪u, P i v⟫)
    (safe : ∀ i x, ‖P i x‖^2 ≤ ⟪x, P i x⟫)
    (game : ∀ x, ∑ i, ⟪x, P i x⟫ ≤ 6 * ‖x‖^2)
    (x : Fin 8 → V) (mass : ∑ i, ‖x i‖^2 = 1) :
    ‖∑ i, ((3/4:ℝ) • x i + (1-3/4:ℝ) • P i (x i))‖^2 / 8 ≤ 57/64 := by
  have h := filteredReturn P (3/4) 6 (by norm_num) adj safe game (by norm_num) x
  rw [mass] at h
  norm_num at h
  linarith

theorem enhancement :
    (3/4+(1-3/4)*(29/36:ℝ))^2 - 57/64 = 301/20736 := by norm_num

theorem compress (U A : V → V) (h : ∀ x y, ⟪U x,y⟫ = ⟪x,A y⟫)
    (c : ∀ x, ‖A x‖^2 ≤ ‖x‖^2)
    (P : V → V) (stable : ∀ x, ‖P x‖^2 ≤ ⟪x,P x⟫)
    (x : V) : ‖A (P (U x))‖^2 ≤ ⟪x,A (P (U x))⟫ := by
  rw [← h]
  exact le_trans (c _) (stable _)

theorem reciprocal (U A : V → V) (h : ∀ x y, ⟪U x,y⟫ = ⟪x,A y⟫)
    (P : V → V) (symm : ∀ x y, ⟪P x,y⟫ = ⟪x,P y⟫)
    (x y : V) : ⟪A (P (U x)),y⟫ = ⟪x,A (P (U y))⟫ := by
  rw [real_inner_comm y,← h,real_inner_comm (P (U x)),symm,h]

end Inside534.Reverse

#print axioms Inside534.Reverse.quadratic
#print axioms Inside534.Reverse.returnBound
#print axioms Inside534.Reverse.filterNorm
#print axioms Inside534.Reverse.filtered
#print axioms Inside534.Reverse.filteredReturn
#print axioms Inside534.Reverse.oneBit
#print axioms Inside534.Reverse.enhancement
#print axioms Inside534.Reverse.compress
#print axioms Inside534.Reverse.reciprocal
