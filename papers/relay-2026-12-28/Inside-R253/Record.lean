import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record253
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


open Finset

theorem pin_comm {A : Type} [Ring A] (D T K : A) (h : T*K=K*T) :
    (D+T)*K-K*(D+T)=D*K-K*D := by
  rw [add_mul,mul_add,h]
  abel

theorem symmetry {A : Type} [Ring A] (D X Y : A) (h : X*Y=Y*X) :
    Y*(D*X-X*D) - (D*X-X*D)*Y =
    X*(D*Y-Y*D) - (D*Y-Y*D)*X := by
  simp only [mul_sub, sub_mul, mul_assoc]
  rw [h, show Y*(X*D) = X*(Y*D) by rw [← mul_assoc, ← mul_assoc, h]]
  abel

theorem stationary_system {ι : Type} [Fintype ι]
    (M : ι → ι → ℝ) (b x : ι → ℝ)
    (stat : ∀ i, -b i + ∑ j, M i j * x j = 0) :
    ∀ i, ∑ j, M i j * x j = b i := by
  intro i
  linarith [stat i]

theorem nonnegative_cost {ι : Type} [Fintype ι] (c v : ι → ℝ)
    (pos : ∀ i, 0 ≤ c i) :
    0 ≤ ∑ i, c i * (v i)^2 :=
  sum_nonneg (fun i _ => mul_nonneg (pos i) (sq_nonneg _))

theorem zero_cost_iff {ι : Type} [Fintype ι] (c v : ι → ℝ)
    (pos : ∀ i, 0 ≤ c i) :
    (∑ i, c i * (v i)^2 = 0) ↔ ∀ i, 0 < c i → v i = 0 := by
  constructor
  · intro h i hi
    have g : ∀ j ∈ (univ : Finset ι), 0 ≤ c j * (v j)^2 :=
      fun j _ => mul_nonneg (pos j) (sq_nonneg _)
    have a := (sum_eq_zero_iff_of_nonneg g).mp h i (mem_univ i)
    have t := (mul_eq_zero.mp a).resolve_left hi.ne'
    nlinarith
  · intro h
    apply sum_eq_zero
    intro i _
    rcases (pos i).eq_or_lt with h0|h1
    · rw [← h0, zero_mul]
    · rw [h i h1]; ring

theorem strict_weight (E F p q : ℝ) (order : E<F) (drop : q<p) :
    0 < (F-E)*(p-q) :=
  mul_pos (sub_pos.mpr order) (sub_pos.mpr drop)

theorem unique_coefficients {ι : Type} [Fintype ι]
    (M : ι → ι → ℝ) (x y : ι → ℝ)
    (strict : ∀ v : ι → ℝ, v ≠ 0 →
      0 < ∑ i, v i * (∑ j, M i j * v j))
    (same : ∀ i, ∑ j, M i j*x j = ∑ j, M i j*y j) :
    x = y := by
  by_contra h
  have t := strict (x-y) (sub_ne_zero.mpr h)
  have a : ∀ i, ∑ j, M i j*(x-y) j = 0 := by
    intro i
    simp only [Pi.sub_apply, mul_sub, sum_sub_distrib, same i, sub_self]
  simp only [a, mul_zero,sum_const_zero,lt_self_iff_false] at t

theorem equal_on_edges {ι : Type} (v w : ι → ℝ) (a b : ι)
    (different : w a ≠ w b) (edge : ∀ i j, w i ≠ w j → v i = v j) :
    ∀ i, v i = v a := by
  intro i
  by_cases h : w i = w a
  · have n : w i ≠ w b := by rwa [h]
    exact (edge i b n).trans (edge a b different).symm
  · exact edge i a h

theorem no_zero {A : Type} [AddCommGroup A] [Module ℝ A]
    (F : A →ₗ[ℝ] A) (d x : A) (g : ℝ)
    (w : A →ₗ[ℝ] ℝ) (zero : w (F d) = 0)
    (eq : x = (-g*w x) • F d) : x = 0 := by
  have t := congrArg w eq
  rw [map_smul, zero,smul_zero] at t
  rw [eq,t,mul_zero,zero_smul]

theorem error_bound (d s e b v : ℝ) (margin : e<s)
    (high : s*d ≤ b+e*(v+d)) :
    d ≤ (b+e*v)/(s-e) := by
  rw [le_div_iff₀ (sub_pos.mpr margin)]
  linarith

theorem six_sites (a b c d u v x y : ℝ)
    (row1 : a+x*b+y*c=0) (row2 : d+x*u+y*v=0)
    (ne : b*v-u*c ≠ 0) :
    x=(d*c-a*v)/(b*v-u*c) ∧ y=(a*u-d*b)/(b*v-u*c) := by
  constructor
  · rw [eq_div_iff ne]
    linear_combination v*row1 - c*row2
  · rw [eq_div_iff ne]
    linear_combination b*row2 - u*row1

end

#print axioms pin_comm
#print axioms symmetry
#print axioms stationary_system
#print axioms nonnegative_cost
#print axioms zero_cost_iff
#print axioms strict_weight
#print axioms unique_coefficients
#print axioms equal_on_edges
#print axioms no_zero
#print axioms error_bound
#print axioms six_sites
end Record253
