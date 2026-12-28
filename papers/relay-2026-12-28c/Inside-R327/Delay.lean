import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Delay327
noncomputable section
open Finset Real

variable {ι : Type} [Fintype ι]

theorem per_weight (x c D : ℝ) (hx : 0<x) (hc : 0<c) (hd : 0<D) :
    x*Real.log c + x - c/D ≤ x*Real.log (D*x) := by
  have h := Real.log_le_sub_one_of_pos (show 0 < c/(D*x) by positivity)
  rw [Real.log_div hc.ne' (by positivity)] at h
  have w := mul_le_mul_of_nonneg_left h hx.le
  have e : x*(c/(D*x)-1)=c/D-x := by field_simp
  rw [e] at w
  linarith

theorem entropy_budget (x c : ι → ℝ) (D : ℝ) (hd : 0<D)
    (hx : ∀ i, 0<x i) (hc : ∀ i, 0<c i)
    (h : ∑ i, x i = 1) (hs : ∑ i, c i ≤ D) :
    ∑ i, x i*Real.log (c i) ≤ ∑ i, x i*Real.log (D*x i) := by
  have a := sum_le_sum (s:=univ) fun i _ => per_weight (x i) (c i) D (hx i) (hc i) hd
  simp only [sum_sub_distrib, sum_add_distrib, div_eq_mul_inv, ← sum_mul, h] at a
  have w := mul_le_mul_of_nonneg_right hs (inv_nonneg.mpr hd.le)
  rw [mul_inv_cancel₀ hd.ne'] at w
  linarith

theorem purity_budget (x a : ι → ℝ) (D : ℝ) (hd : 0<D)
    (h : ∑ i, (a i)^2 ≤ D) :
    (∑ i, a i*x i)^2 ≤ D * ∑ i, (x i)^2 := by
  let b := ∑ i, a i*x i
  have q : 0 ≤ ∑ i, (D*x i-b*a i)^2 :=
    sum_nonneg fun i _ => sq_nonneg _
  have hp (i : ι) : (D*x i-b*a i)^2 =
      D^2*(x i)^2 - (2*D*b)*(a i*x i) + b^2*(a i)^2 := by ring
  simp only [hp,sum_add_distrib,sum_sub_distrib,← mul_sum] at q
  apply le_of_mul_le_mul_left _ hd
  have a1 := mul_le_mul_of_nonneg_left h (sq_nonneg b)
  unfold b at *
  nlinarith

theorem union_control (p F : ℝ) (hp : 0 ≤ p) (hf : 0 ≤ F)
    (h : p ≤ 2 * Real.sqrt p * Real.sqrt F) : p ≤ 4*F := by
  have he := Real.sq_sqrt hp
  have he' := Real.sq_sqrt hf
  nlinarith [sq_nonneg (Real.sqrt p - 2 * Real.sqrt F)]

theorem late_control (p f F : ℝ) (h : Real.sqrt f ≤ Real.sqrt p + Real.sqrt F)
    (hp : 0 ≤ p) : (max 0 (Real.sqrt f - Real.sqrt F))^2 ≤ p := by
  have a : max 0 (Real.sqrt f - Real.sqrt F) ≤ Real.sqrt p :=
    max_le (Real.sqrt_nonneg p) (by linarith)
  exact (pow_le_pow_left₀ (le_max_left _ _) a 2).trans_eq (Real.sq_sqrt hp)

theorem total_cost (n r h D : ℕ) (h1 : h ≤ r) (h2 : r+(n-1)*h ≤ D)
    (hn : 1 ≤ n) : n*h+(r-h) ≤ D := by
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hn
  subst n
  rw [Nat.add_sub_cancel_left] at h2
  rw [add_mul,one_mul]
  omega

end

#print axioms per_weight
#print axioms entropy_budget
#print axioms purity_budget
#print axioms union_control
#print axioms late_control
#print axioms total_cost

end Delay327
