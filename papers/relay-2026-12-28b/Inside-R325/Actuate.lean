import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Actuate325
open Finset
open scoped RealInnerProductSpace
noncomputable section

theorem time_ratio (q r a : ℝ) (hq : q ≠ 0) (hr : r=4*q*(1-a*q)) :
    (1-r/(4*q))/q=a := by
  rw [hr]
  field_simp
  ring

theorem bias_curvature (g d l : ℝ) :
    (1+(d+l)^2/(4*g^2)) + (1+(d-l)^2/(4*g^2)) - 2*(1+d^2/(4*g^2)) =
      l^2/(2*g^2) := by ring

theorem detuning (g d l : ℝ) (hg : g ≠ 0) (hl : l ≠ 0) :
    l * ((1+(d+l)^2/(4*g^2)) - (1+(d-l)^2/(4*g^2))) /
    (2*((1+(d+l)^2/(4*g^2)) + (1+(d-l)^2/(4*g^2)) - 2*(1+d^2/(4*g^2)))) = d := by
  rw [bias_curvature]
  field_simp
  ring

theorem load_ratio (p q c m : ℝ) (hq : q ≠ 0) (hc : c ≠ 0)
    (h : c*p = c*m*q) : p/q=m := by
  rw [div_eq_iff hq]
  apply mul_left_cancel₀ hc
  rw [h,mul_assoc]

variable {ι : Type} [Fintype ι]

theorem one_word (v : ι → ℝ) (h : ∀ i, 0 ≤ v i) :
    ∑ i, (v i)^2 ≤ (∑ i, v i)^2 := by
  rw [sq, sum_mul]
  refine sum_le_sum fun i _ => ?_
  rw [sq]
  exact mul_le_mul_of_nonneg_left (single_le_sum (fun j _ => h j) (mem_univ i)) (h i)

theorem marked_return {κ : Type} [Fintype κ] (v : ι → κ → ℝ)
    (h : ∀ i j, 0 ≤ v i j) (c : ℝ) (hc : 0 < c) (hn : 0 < (Fintype.card ι:ℝ))
    (uniform : ∀ i, ∑ j, v i j = c / Fintype.card ι) :
    (∑ i, ∑ j, (v i j)^2) / c ≤ c / Fintype.card ι := by
  apply (div_le_iff₀ hc).mpr
  calc
    _ ≤ ∑ _i : ι, (c / (Fintype.card ι:ℝ))^2 :=
      sum_le_sum fun i _ => (one_word (v i) (h i)).trans (le_of_eq (by rw [uniform i]))
    _ = _ := by
      rw [sum_const,card_univ,nsmul_eq_mul]
      field_simp

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem residual_norm (x z : E) (hx : ‖x‖ = 1) (hz : ‖z‖ = 1) :
    ‖x - ⟪x,z⟫ • z‖^2 = 1 - ⟪x,z⟫^2 := by
  rw [norm_sub_sq_real, norm_smul, hx, hz, real_inner_smul_right, Real.norm_eq_abs,
    mul_one, sq_abs]
  ring

theorem residual_inner (x y z : E) (hz : ‖z‖ = 1) :
    ⟪x-⟪x,z⟫ • z, y-⟪y,z⟫ • z⟫ = ⟪x,y⟫-⟪x,z⟫*⟪y,z⟫ := by
  simp only [inner_sub_left,inner_sub_right,real_inner_smul_left,real_inner_smul_right,
    real_inner_self_eq_norm_sq,hz]
  rw [real_inner_comm z y]
  ring

theorem angle_constraint (x y z : E) (hx : ‖x‖=1) (hy : ‖y‖=1) (hz : ‖z‖=1) :
    (⟪x,y⟫ - ⟪x,z⟫*⟪y,z⟫)^2 ≤ (1-⟪x,z⟫^2)*(1-⟪y,z⟫^2) := by
  rw [← residual_inner x y z hz, ← residual_norm x z hx hz, ← residual_norm y z hy hz,
      ← mul_pow]
  apply sq_le_sq.mpr
  rw [abs_of_nonneg (mul_nonneg (norm_nonneg _) (norm_nonneg _))]
  exact abs_real_inner_le_norm _ _

theorem guessing_witness (x y z : E) (hx : ‖x‖=1) (hy : ‖y‖=1) (hz : ‖z‖=1)
    (a b μ : ℝ) (ha : ⟪x,z⟫ = a) (hb : ⟪y,z⟫ = b) (hc : ⟪x,y⟫^2 ≤ μ) :
    (max 0 (a*b - Real.sqrt ((1-a^2)*(1-b^2))))^2 ≤ μ := by
  have he := angle_constraint x y z hx hy hz
  rw [ha,hb] at he
  have hn := le_trans (sq_nonneg _) he
  have hl : a*b - ⟪x,y⟫ ≤ Real.sqrt ((1-a^2)*(1-b^2)) := by
    have hq := Real.sq_sqrt hn
    nlinarith [Real.sqrt_nonneg ((1-a^2)*(1-b^2))]
  have hup : max 0 (a*b - Real.sqrt ((1-a^2)*(1-b^2))) ≤ |⟪x,y⟫| :=
    max_le (abs_nonneg _) ((by linarith : a*b - Real.sqrt ((1-a^2)*(1-b^2)) ≤ ⟪x,y⟫).trans
      (le_abs_self _))
  have hi := pow_le_pow_left₀ (le_max_left _ _) hup 2
  rw [sq_abs] at hi
  exact hi.trans hc

end

#print axioms time_ratio
#print axioms bias_curvature
#print axioms detuning
#print axioms load_ratio
#print axioms one_word
#print axioms marked_return
#print axioms residual_norm
#print axioms residual_inner
#print axioms angle_constraint
#print axioms guessing_witness

end Actuate325
