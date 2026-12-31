import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Data.Fintype.BigOperators

namespace Inside534.Factor
open Finset

def pick (n : ℤ) : ℤ := max n 0

def column (a b c d : ℤ) (x y z : Bool) : ℤ :=
  pick (a + (if x then 0 else b) + (if y then 0 else c) + (if z then 0 else d)) +
  pick ((if x then b else 0) + (if y then c else 0) + (if z then d else 0))

theorem sixteen (x y z : Bool) :
    column 18 5 5 (-18) x y z + column 5 18 (-10) (-5) x y z +
    column 5 (-10) 18 (-5) x y z + column (-18) (-5) (-5) 18 x y z ≤ 72 := by
  cases x <;> cases y <;> cases z <;> decide

theorem choose (a b : ℤ) (x y : Bool) :
    (if x then a else 0) + (if y then b else 0) ≤ pick a + pick b := by
  unfold pick
  split_ifs <;> omega

theorem step {I : Type*} [Fintype I] (w g : I → ℝ)
    (u v : ℝ) (hu : 0 ≤ u)
    (ok : ∑ i, w i ≤ v) (pos : ∀ i, 0 ≤ w i) (child : ∀ i, g i ≤ u) :
    ∑ i, w i * g i ≤ v*u := by
  calc
    _ ≤ ∑ i, w i * u := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (child i) (pos i)
    _ = (∑ i, w i)*u := (sum_mul _ _ _).symm
    _ ≤ _ := mul_le_mul_of_nonneg_right ok hu

theorem charge (s t c : ℝ) (hs : s ≤ t) (hc : 0 < c) (p : t*c ≤ 1) :
    s ≤ 1/c := (le_div_iff₀ hc).mpr ((mul_le_mul_of_nonneg_right hs hc.le).trans p)

theorem recover (p b : ℝ) (h : b ≤ p) (a : 0 ≤ b) :
    b^2 ≤ p^2 := by nlinarith

theorem noise (x y : ℝ) (e : |x-y| ≤ 1/50) (h : y ≤ 1/20) :
    x ≤ 7/100 := by
  have v := (abs_le.mp e).2
  linarith

theorem optStep (p q k g h : ℝ) (q0 : 0 ≤ q) (k0 : 0 ≤ k)
    (h1 : h ≤ 1) (chosen : k*q*g = p ∨ (g = 1 ∧ k*q ≤ p)) :
    2*p*(h-g) ≤ k*(q*h^2-q*g^2) := by
  have pos := mul_nonneg k0 q0
  have gap := mul_nonneg pos (sq_nonneg (h-g))
  rcases chosen with e|⟨e,m⟩
  · rw [← e]
    linarith
  · subst g
    linarith [mul_nonneg (sub_nonneg.mpr m) (sub_nonneg.mpr h1)]

end Inside534.Factor

#print axioms Inside534.Factor.sixteen
#print axioms Inside534.Factor.choose
#print axioms Inside534.Factor.step
#print axioms Inside534.Factor.charge
#print axioms Inside534.Factor.recover
#print axioms Inside534.Factor.noise
#print axioms Inside534.Factor.optStep
