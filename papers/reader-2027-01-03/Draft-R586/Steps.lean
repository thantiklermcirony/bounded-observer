import Mathlib

namespace Steps
open Finset

theorem echo {ι : Type*} (s : Finset ι) (x : ι → ℝ) (d : ℕ) :
    (∑ i ∈ s, ((-1:ℝ)^d*x i)*(x i)) =
    (-1:ℝ)^d * ∑ i ∈ s, (x i)^2 := by
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  ring

theorem survives {ι : Type*} (s : Finset ι) (x : ι → ℝ) (i : ι)
    (hi : i ∈ s) (h : x i ≠ 0) : 0 < ∑ j ∈ s, (x j)^2 := by
  have e := single_le_sum (f := fun j => (x j)^2) (fun j _ => sq_nonneg (x j)) hi
  exact lt_of_lt_of_le (sq_pos_of_ne_zero h) e

theorem odd_overlap (u : ℝ) :
    1/3*((1-u)/2)+2/3*(1-(1-u)/2) = (1 - (-1/3)*u)/2 := by ring

theorem masks (a b : ℝ) :
    (-(a+b)/2 + 3*(a+b/3)/2 = a) ∧
    (3*(a+b)/2 - 3*(a+b/3)/2 = b) := by
  constructor <;> ring

theorem detect (v u x : ℝ) (h : v = u + x) (hx : 0 < x) :
    u < v := by linarith

theorem missing {ι : Type*} (s : Finset ι) (v : ι → ℝ) (h : ∀ i ∈ s, 0 ≤ v i)
    (cancel : ∑ j ∈ s, v j = 0) (i : ι) (hi : i ∈ s) : v i = 0 := by
  exact le_antisymm ((single_le_sum h hi).trans (le_of_eq cancel)) (h i hi)

theorem leakage {ι : Type*} (s : Finset ι) (w m : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hm : ∀ i ∈ s, 1 ≤ m i) :
    ∑ i ∈ s, w i ≤ (∑ i ∈ s, 2*m i*w i)/2 := by
  rw [sum_div]
  apply sum_le_sum
  intro i hi
  nlinarith [mul_nonneg (sub_nonneg.mpr (hm i hi)) (hw i hi)]

theorem hidden_count :
    (1+10+30+40+25+6:ℕ) = 112 ∧ (1+2+1:ℕ) = 4 := by norm_num

theorem separating (a b x y : ℝ) (hs : a^2+b^2=5/4)
    (hu : a*x+b*y=0) (hv : b*x-a*y=0) : x=0 ∧ y=0 := by
  constructor
  · linear_combination (4*a/5)*hu + (4*b/5)*hv - (4*x/5)*hs
  · linear_combination (4*b/5)*hu - (4*a/5)*hv - (4*y/5)*hs

end Steps
#print axioms Steps.echo
#print axioms Steps.survives
#print axioms Steps.odd_overlap
#print axioms Steps.masks
#print axioms Steps.detect
#print axioms Steps.missing
#print axioms Steps.leakage
#print axioms Steps.hidden_count
#print axioms Steps.separating
