import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.PosDef

namespace Inside524.Returns

open InsideKernel.Reconstruction Matrix Finset
open scoped ComplexOrder

variable {M A : Type*} [Monoid M] [StarMul M] [Fintype A]

def calibrated (W : M → ℂ) (k : A → M) : Prop :=
  (∑ a, ∑ b, W (k a * star (k a) * (k b * star (k b)))) -
    (∑ a, W (k a * star (k a))) -
    (∑ a, W (k a * star (k a))) + W 1 = 0

set_option maxHeartbeats 1200000

theorem extend (W : M → ℂ) (law : Law W) (k : A → M)
    (h : calibrated W k) (g : M) :
    (∑ a, W (g * k a * star (g * k a))) = W (g * star g) := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  let S := ∑ a, Q.act (k a) * (Q.act (k a))ᴴ
  have self : Sᴴ = S := by
    simp only [S,conjTranspose_sum,conjTranspose_mul,conjTranspose_conjTranspose]
  have complete : S = 1 := by
    apply sub_eq_zero.mp
    apply trace_mul_conjTranspose_self_eq_zero_iff.mp
    rw [conjTranspose_sub,self,conjTranspose_one,sub_mul,mul_sub,one_mul,mul_one,
      trace_sub,trace_sub,trace_sub,sub_sub_eq_add_sub,add_sub_right_comm]
    unfold calibrated at h
    simp only [← t,map_mul,map_one,Q.echo] at h
    have sq : S*S = ∑ a, ∑ b, (Q.act (k a) * (Q.act (k a))ᴴ) *
        (Q.act (k b) * (Q.act (k b))ᴴ) := by
      unfold S
      rw [Finset.sum_mul]
      simp only [Finset.mul_sum]
    rw [sq]
    simp only [S,trace_sum]
    exact h
  have H := congrArg (fun X => (Q.act g * X * (Q.act g)ᴴ).trace) complete
  simp only [S,Finset.mul_sum,Finset.sum_mul,trace_sum,mul_one,Matrix.mul_assoc] at H
  simp only [← t,map_mul,Q.echo,conjTranspose_mul,Matrix.mul_assoc]
  exact H

theorem positive (W : M → ℂ) (law : Law W) (x : M) :
    0 ≤ W (x * star x) := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  rw [← t,map_mul,Q.echo]
  exact (posSemidef_self_mul_conjTranspose _).trace_nonneg

noncomputable def weight (W : M → ℂ) (k : A → M) (r : M) : ℕ → M → ℂ
  | 0,g => W (g * r * star (g * r))
  | t+1,g => ∑ a, weight W k r t (g * k a)

theorem bound (W : M → ℂ) (law : Law W) (k : A → M)
    (h : calibrated W k) (r : Bool → M) (launch : calibrated W r)
    (T : ℕ) (g : M) : weight W k (r true) T g ≤ W (g * star g) := by
  induction T generalizing g with
  | zero =>
    rw [weight,← extend W law r launch g,Fintype.sum_bool]
    exact le_add_of_nonneg_right (positive W law _)
  | succ t ih =>
    rw [weight,← extend W law k h g]
    exact sum_le_sum (fun a _ => ih (g * k a))

theorem fromLaw (W : M → ℂ) (law : Law W) (k : A → M)
    (h : calibrated W k) (r : Bool → M) (launch : calibrated W r)
    (T : ℕ) : weight W k (r true) T 1 ≤ W 1 := by
  simpa using bound W law k h r launch T 1

end Inside524.Returns

#print axioms Inside524.Returns.extend
#print axioms Inside524.Returns.positive
#print axioms Inside524.Returns.bound
#print axioms Inside524.Returns.fromLaw
