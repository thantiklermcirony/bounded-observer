import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Count434

theorem conversion (u a b : ℝ) :
    ((2+u)*a+u*b)^2 ≤ ((2+u)^2+u^2)*(a^2+b^2) := by
  linarith only [sq_nonneg ((2+u)*b-u*a)]

theorem swapBound (r p x a b u : ℝ)
    (hr : 0 ≤ r) (h : r*(a^2+b^2) ≤ 16*p)
    (hs : x^2 ≤ 2*((2+u)*a+u*b)^2) :
    r*x^2 ≤ 32*((2+u)^2+u^2)*p := by
  calc
    _ ≤ r*(2*((2+u)*a+u*b)^2) := mul_le_mul_of_nonneg_left hs hr
    _ ≤ r*(2*(((2+u)^2+u^2)*(a^2+b^2))) :=
      mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left (conversion u a b) (by linarith)) hr
    _ = 2*((2+u)^2+u^2)*(r*(a^2+b^2)) := by ring
    _ ≤ 2*((2+u)^2+u^2)*(16*p) :=
      mul_le_mul_of_nonneg_left h
        (mul_nonneg (by linarith) (add_nonneg (sq_nonneg _) (sq_nonneg _)))
    _ = _ := by ring

theorem trial (red green both a k d : ℝ)
    (hx : 0 ≤ both) (ha : a ≤ 1) (hk : 0 ≤ k)
    (hb : k*green ≤ red+d) :
    (1-red-green+both)+(red-both)*a+(green-both)*(1+(1-a)*k) +
    both*a*(1+(1-a)*k) ≤ 1+(1-a)*d := by
  linarith only [mul_nonneg (mul_nonneg (sq_nonneg (1-a)) hk) hx,
    mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr ha)]

theorem margins (p r p₀ r₀ x y k : ℝ) (hk : 0 ≤ k)
    (h : k*r₀ ≤ p₀) (hr : r ≤ r₀+y) (hp : p₀ ≤ p+x) :
    k*r ≤ p+(x+k*y) := by
  linarith [mul_le_mul_of_nonneg_left hr hk]

open Finset

theorem treeStep {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (parent : ι → ℝ) (child : ι → κ → ℝ)
    (h : ∀ i ∈ s, ∑ j ∈ t, child i j ≤ parent i)
    (h₀ : ∑ i ∈ s, parent i ≤ 1) :
    ∑ i ∈ s, ∑ j ∈ t, child i j ≤ 1 :=
  le_trans (sum_le_sum h) h₀

theorem crossed {ι : Type*} (s : Finset ι) (money risk : ι → ℝ)
    (α : ℝ) (ha : 0 ≤ α)
    (h : ∀ i ∈ s, risk i ≤ α * money i)
    (hb : ∑ i ∈ s, money i ≤ 1) : ∑ i ∈ s, risk i ≤ α := by
  calc
    _ ≤ ∑ i ∈ s, α * money i := sum_le_sum h
    _ = α * ∑ i ∈ s, money i := (mul_sum _ _ _).symm
    _ ≤ α*1 := mul_le_mul_of_nonneg_left hb ha
    _ = _ := mul_one _

end Count434

#print axioms Count434.conversion
#print axioms Count434.swapBound
#print axioms Count434.trial
#print axioms Count434.margins
#print axioms Count434.treeStep
#print axioms Count434.crossed
