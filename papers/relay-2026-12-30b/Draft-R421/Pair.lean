import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pair421

theorem sharedSetting (p q : ℝ) :
    p*q + (1-p)*(1-q) - p*(1-q) - (1-p)*q = (2*p-1)*(2*q-1) := by
  ring

theorem gramResidual (A B C a : ℝ) :
    A*(B-2*a*C+a^2*A) = A*B-C^2+(C-a*A)^2 := by ring

theorem fitLine (A B C : ℝ) (h : 0 < A) :
    B-2*(C/A)*C+(C/A)^2*A = 0 ↔ A*B=C^2 := by
  have ha : A≠0 := ne_of_gt h
  field_simp
  constructor <;> intro t <;> linarith

theorem delayFactor (c s u v l r : ℝ) (h : l*c=r*s) :
    l*(c*u-s*v)-r*(s*u+c*v) = -(l*s+r*c)*v := by
  linear_combination u*h

theorem varianceCap (a b m q : ℝ) :
    q - (a+b)*m + a*b ≤ 0 ↔ q - m^2 ≤ (m-a)*(b-m) := by
  constructor <;> intro h <;> nlinarith

theorem twoAtoms (a b m : ℝ) (h : a < b) :
    ((b-m)*a^2+(m-a)*b^2)/(b-a) - m^2 = (m-a)*(b-m) := by
  have hd : b-a ≠ 0 := ne_of_gt (sub_pos.mpr h)
  field_simp
  ring

theorem twoUseGap (A B C : ℝ) :
    A - A*(1-B) + C*(-C) = A*B-C^2 := by ring

theorem fixedWaitGap (x : ℝ) (h : 9 < x) : 9/20 < x/(2*(1+x)) := by
  have d : 0 < 2*(1+x) := by linarith
  rw [lt_div_iff₀ d]
  linarith

end Pair421

#print axioms Pair421.sharedSetting
#print axioms Pair421.gramResidual
#print axioms Pair421.fitLine
#print axioms Pair421.delayFactor
#print axioms Pair421.varianceCap
#print axioms Pair421.twoAtoms
#print axioms Pair421.twoUseGap
#print axioms Pair421.fixedWaitGap
