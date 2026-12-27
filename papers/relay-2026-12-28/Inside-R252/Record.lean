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
namespace Record252
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

open Finset

theorem ratios (u v a g h : ℝ)
    (symm : g*(v-a*u) = h*(u-a*v)) (hp : 0<h) (pos : 0<v-a*u) :
    g/h=(u-a*v)/(v-a*u) := by
  rw [div_eq_div_iff hp.ne' pos.ne']
  linarith

theorem state_overlap (P Q F G : ℝ)
    (p : 0<P) (q : 0<Q) (z : 0≤G)
    (x : F=P*Q*(1+G)^2) :
    Real.sqrt (F/(P*Q)) - 1=G := by
  have h : 0 < P*Q := by positivity
  rw [x,mul_div_cancel_left₀ _ h.ne',Real.sqrt_sq (by linarith)]
  ring

theorem population (P Q g B C : ℝ) (q : 0<Q)
    (source : P*(1+g^2*C)=1) (port : Q=P*g^2*B^2) :
    (1-P-Q)/Q=(C-B^2)/B^2 := by
  have b : B ≠ 0 := by intro h; rw [h] at port; nlinarith
  rw [div_eq_div_iff q.ne' (pow_ne_zero 2 b)]
  rw [port]
  linear_combination -B^2*source

theorem variance {ι : Type} (s : Finset ι) (w r : ι → ℝ) (m : ℝ)
    (norm : ∑ i ∈ s, w i = 1) (avg : ∑ i ∈ s, w i * r i = m) :
    ∑ i ∈ s, w i * (r i-m)^2 = (∑ i ∈ s, w i * (r i)^2) - m^2 := by
  have h : ∑ i ∈ s, w i * (r i-m)^2 = ∑ i ∈ s, (w i*(r i)^2 - 2*m*(w i*r i)+m^2*w i) := by
    apply sum_congr rfl
    intro i _
    ring
  rw [h,sum_add_distrib,sum_sub_distrib,← mul_sum,← mul_sum,avg,norm]
  ring

theorem one_line {ι : Type} (s : Finset ι) (w r : ι → ℝ) (m : ℝ)
    (pos : ∀ i ∈ s, 0 < w i)
    (test : ∑ i ∈ s, w i * (r i-m)^2 = 0) :
    ∀ i ∈ s, r i = m := by
  have h : ∀ i ∈ s, 0 ≤ w i * (r i-m)^2 :=
    fun i hi => mul_nonneg (pos i hi).le (sq_nonneg _)
  intro i hi
  have e := (sum_eq_zero_iff_of_nonneg h).mp test i hi
  have g := (mul_eq_zero.mp e).resolve_left (pos i hi).ne'
  nlinarith

theorem tail_fraction {ι : Type} (s t : Finset ι) (sub : t ⊆ s)
    (w r : ι → ℝ) (pos : ∀ i ∈ s, 0≤w i) (u : ℝ) (hu : 0<u)
    (distance : ∀ i ∈ t, u ≤ (r i-1)^2) :
    (∑ i ∈ t, w i) ≤ (∑ i ∈ s, w i*(r i-1)^2)/u := by
  rw [le_div_iff₀ hu,sum_mul]
  apply le_trans _ (sum_le_sum_of_subset_of_nonneg sub
    (fun i hi _ => mul_nonneg (pos i hi) (sq_nonneg (r i-1))))
  exact sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (distance i hi) (pos i (sub hi)))

theorem exterior (z u : ℝ) (hz : -1<z) (hu : 0<u)
    (out : u ≤ |z|) :
    u/(1+u) ≤ |1/(1+z)-1| := by
  have p : 0 < 1+z := by linarith
  rw [show 1/(1+z)-1 = -z/(1+z) by field_simp; ring,abs_div,abs_neg,abs_of_pos p]
  rw [div_le_div_iff₀ (by positivity) p]
  nlinarith [le_abs_self z]

theorem line_pair (p q : ℝ) (hp : 0<p) (hq : 0<q) :
    ((1/p^2+1/q^2)/2)/((1/p+1/q)/2)^2-1=((p-q)/(p+q))^2 := by
  have t : 0<p+q := by positivity
  field_simp
  ring

theorem unknown_scale (x y a : ℝ) (hx : 0<x) (hy : 0<y) (ha : 0<a) :
    (a*x-a*y)/(a*x+a*y)=(x-y)/(x+y) := by
  rw [div_eq_div_iff (by positivity) (by positivity)]
  ring

theorem corrected_pair (s m a b z : ℝ) (hs : 0<s) (hm : 0 < m)
    (hb : 0≤b) (rel : z*(1-b)=(s/(m+s))*(1+b)) :
    a/(1-z*(1-b)/(1+b))=a*(m+s)/m := by
  have h : 0 < m+s := by positivity
  have k : 1+b ≠ 0 := by positivity
  rw [rel,mul_div_cancel_right₀ _ k,show 1-s/(m+s)=m/(m+s) by field_simp; ring]
  field_simp

theorem orthogonal_missing {ι : Type} [Fintype ι] (K : Matrix ι ι ℝ)
    (u x : ι → ℝ) (t : ℝ) (h : ∑ i, u i * x i = 0) :
    (K + t • Matrix.vecMulVec u u).mulVec x = K.mulVec x := by
  rw [Matrix.add_mulVec,Matrix.smul_mulVec,Matrix.vecMulVec_mulVec]
  have hz : u ⬝ᵥ x = 0 := h
  simp [hz]

theorem gap_shift (a b g s : ℝ) (h : a = (g/(b+s))) (hp : 0<b) (hs : 0<s) :
    b*a=g-s*a := by
  rw [h]
  have hq : b+s≠0 := by positivity
  field_simp
  ring

theorem missing_overlap (s t f h a : ℝ)
    (ne : t ≠ s) (symm : t*(f-a) = s*(h-a)) :
    a = (t*f-s*h)/(t-s) := by
  rw [eq_div_iff (sub_ne_zero.mpr ne)]
  linarith

theorem connected_dials (s t c f h : ℝ) (pos : 0 < c) :
    (c*t*f-c*s*h)/(c*t-c*s)=(t*f-s*h)/(t-s) := by
  rw [← mul_sub,show c*t*f-c*s*h=c*(t*f-s*h) by ring]
  exact mul_div_mul_left _ _ pos.ne'

theorem ordered_response (s t l : ℝ)
    (hs : 0<s) (ht : s<t) (hl : 0<l) :
    s/(l+s)<t/(l+t) := by
  have h : 0<t := by linarith
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith

theorem cut_change (s t f h c : ℝ) (ne : t ≠ s) (ne' : t ≠ c*s) :
    (t*f-c*s*h)/(t-c*s) - (t*f-s*h)/(t-s) =
      (c-1)*s*t*(f-h)/((t-c*s)*(t-s)) := by
  have a := sub_ne_zero.mpr ne
  have b := sub_ne_zero.mpr ne'
  field_simp
  ring

theorem symmetric_middle (a det : ℝ) (pos : 0<a) (psd : 0≤det)
    (quartic : det*(a-2)^2*(2*a-1)^2*1822500 =
      -7*(a-1)^2*(394*a^2+723*a+394)) :
    a=1 := by
  by_contra ne
  have nz := sub_ne_zero.mpr ne
  have h : 0 < (a-1)^2 := sq_pos_of_ne_zero nz
  have k : 0 < 7*(a-1)^2*(394*a^2+723*a+394) := by positivity
  have z : 0 ≤ det*(a-2)^2*(2*a-1)^2*1822500 := by positivity
  linarith

end

#print axioms ratios
#print axioms state_overlap
#print axioms population
#print axioms variance
#print axioms one_line
#print axioms tail_fraction
#print axioms exterior
#print axioms line_pair
#print axioms unknown_scale
#print axioms corrected_pair
#print axioms orthogonal_missing
#print axioms gap_shift
#print axioms missing_overlap
#print axioms connected_dials
#print axioms ordered_response
#print axioms cut_change
#print axioms symmetric_middle
end Record252
