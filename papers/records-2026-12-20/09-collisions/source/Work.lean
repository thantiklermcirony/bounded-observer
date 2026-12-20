import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

import Mathlib.Tactic.LinearCombination
namespace Streamed

/-- The changes in total price are independent of drift for equal
total momentum. uP and uQ stand for the pairings in an arbitrary frame. -/
theorem price (a b uP uQ : ℝ) (h : uP=uQ) :
    (a-uP)-(b-uQ)=a-b := by linarith

theorem swap (a b p q : ℝ) (he : b<a) (hp : q<p) :
    0 < (p*a+q*b)-(q*a+p*b) := by
  nlinarith [mul_pos (sub_pos.mpr he) (sub_pos.mpr hp)]

theorem conditional (a b p q : ℝ) (h : p+q≠0) :
    ((p*a+q*b)-(q*a+p*b))/(p+q)=(a-b)*((p-q)/(p+q)) := by
  field_simp
  ring

theorem streamed (β e v τ : ℝ) :
    (β-τ*v)*e=β*e-τ*(e*v) := by ring

theorem equal_price (β E J K τ : ℝ)
    (h : β*E-τ*J=β*E-τ*K) (hτ : τ ≠ 0) : J=K := by
  apply sub_eq_zero.mp
  exact (mul_eq_zero.mp (show τ*(J-K)=0 from by linarith)).resolve_left hτ

theorem single_anchor (β H A P F x y : ℝ)
    (record : F=β*H-A) (opposite : x+y=2*β*(H-P))
    (a : F=x) (b : F=y) : A=β*P := by linarith

theorem anchor_error (β H A P F x y e : ℝ)
    (record : F=β*H-A) (opposite : x+y=2*β*(H-P))
    (a : |F-x| ≤ e) (b : |F-y| ≤ e) :
    |A-β*P| ≤ e := by
  obtain ⟨a1,a2⟩ := abs_le.mp a
  obtain ⟨b1,b2⟩ := abs_le.mp b
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem counter (y : ℝ) (h : 0 ≤ y) (k : y ≤ 1) :
    0 < 1+1/16*(12*y-45*y^2+35*y^3) := by
  nlinarith [mul_nonneg h (sq_nonneg (y-9/14))]

theorem mismatch :
    (1+(1/16:ℝ)/8)*(1+3*(1/16:ℝ)/8) ≠ 1 := by norm_num

theorem crowd (x y a : ℝ) :
    a*x^2+(1-a)*y^2-(a*x+(1-a)*y)^2=a*(1-a)*(x-y)^2 := by ring

theorem hidden (a b : ℝ) (h : a^2+b^2=1) :
    6*a^2+4*b^2=6-2*b^2 ∧
    1-(a^2-b^2)^2=4*a^2*b^2 ∧
    (1+(a^2-b^2))/2=1-b^2 := by
  constructor
  · linarith
  constructor
  · linear_combination -(a^2+b^2+1)*h
  · linarith

#print axioms price
#print axioms swap
#print axioms conditional
#print axioms streamed
#print axioms equal_price
#print axioms single_anchor
#print axioms anchor_error
#print axioms counter
#print axioms mismatch
#print axioms crowd
#print axioms hidden
end Streamed
