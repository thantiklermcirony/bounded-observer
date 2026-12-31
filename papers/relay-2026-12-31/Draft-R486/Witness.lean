import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Witness486

variable {I : Type} [Fintype I]

theorem agreement (p x : I → ℝ) (pos : ∀ i, 0 ≤ p i)
    (lo : ∀ i, 0 ≤ x i) (hi : ∀ i, x i ≤ 1)
    (z : ∑ i, p i * (2 * x i * (1-x i)) = 0) :
    ∀ i, 0 < p i → x i = 0 ∨ x i = 1 := by
  have h := (Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (pos i) (mul_nonneg (mul_nonneg (by norm_num) (lo i))
      (sub_nonneg.mpr (hi i))))).mp z
  intro i hp
  have f := (mul_eq_zero.mp (h i (Finset.mem_univ i))).resolve_left hp.ne'
  rcases mul_eq_zero.mp f with a|a
  · exact Or.inl ((mul_eq_zero.mp a).resolve_left (by norm_num))
  · exact Or.inr (sub_eq_zero.mp a).symm

theorem tangent (c s : ℝ) (t q : I → ℝ)
    (bound : ∀ i, c+s*t i ≤ q i)
    (unique : ∀ i, c+s*t i = q i → t i = 0)
    (ht : 0 ≤ ∑ i, s*t i)
    (hq : ∑ i, q i = ∑ _ : I, c) :
    ∀ i, t i = 0 := by
  have h : ∀ i, 0 ≤ q i - (c+s*t i) := fun i => sub_nonneg.mpr (bound i)
  have z : ∑ i, (q i - (c+s*t i)) = 0 := by
    apply le_antisymm
    · rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,hq]
      linarith
    · exact Finset.sum_nonneg (fun i _ => h i)
  have r := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => h i)).mp z
  exact fun i => unique i (sub_eq_zero.mp (r i (Finset.mem_univ i))).symm

theorem sphere (a b x y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (one : a*a+b*b = 1) (proj : x*x+y*y ≤ 1)
    (l : a ≤ x) (r : b ≤ y) : x = a ∧ y = b := by
  have pos : 0 ≤ (x-a)*a := mul_nonneg (sub_nonneg.mpr l) ha
  have oth : 0 ≤ (y-b)*b := mul_nonneg (sub_nonneg.mpr r) hb
  constructor
  · apply sub_eq_zero.mp
    nlinarith [sq_nonneg (y-b),sq_nonneg (x-a)]
  · apply sub_eq_zero.mp
    nlinarith [sq_nonneg (y-b),sq_nonneg (x-a)]

theorem four (x y z w a b c d p : ℝ)
    (ha : a*a=x*(1-x)) (hb : b*b=y*(1-y)) (hc : c*c=z*(1-z))
    (hd : d*d=w*(1-w))
    (path : p ≤ x+y+z+w+2*(a*b+a*c+a*d+b*c+b*d+c*d)) :
    p ≤ (x*x+y*y+z*z+w*w) + 4*(x*(1-x)+y*(1-y)+z*(1-z)+w*(1-w)) := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (a-c),sq_nonneg (a-d),
    sq_nonneg (b-c),sq_nonneg (b-d),sq_nonneg (c-d)]

theorem factor (y b d : ℝ) (h : y ≤ 4*b+8*d) :
    (y*(13/12)+(1-y))/3 + 2*(b*(5/6)+d*(2/3)+(1-b-d))/3 ≤ 1 := by
  linarith

theorem inverse (p : ℝ) :
    1/3*(12/13 : ℝ) + 2/3*(p*(6/5)+(1-p)) = 1-1/39+(2/15)*p := by
  ring

end Witness486

#print axioms Witness486.agreement
#print axioms Witness486.tangent
#print axioms Witness486.sphere
#print axioms Witness486.four
#print axioms Witness486.factor
#print axioms Witness486.inverse
