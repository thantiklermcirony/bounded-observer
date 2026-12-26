import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Recover

theorem pair {x F B : ℝ} (f : 0 < F) (b : 0 < B)
    (even : F*(1-x) = B*(1+x)) :
    (F-B)/(F+B) = x := by
  rw [div_eq_iff (by linarith : F+B ≠ 0)]
  linarith

theorem interval {x a b A B : ℝ} (a0 : 0 < a) (b0 : 0 < b)
    (ax : a ≤ A) (bx : b ≤ B) (lo : a*(1-x) ≤ B*(1+x))
    (hi : b*(1+x) ≤ A*(1-x)) :
    (a-B)/(a+B) ≤ x ∧ x ≤ (A-b)/(A+b) := by
  rw [div_le_iff₀ (by linarith : 0 < a+B),le_div_iff₀ (by linarith : 0 < A+b)]
  constructor <;> linarith

theorem slope {d r y z : ℝ} (pos : y = d+r) (neg : z = d-r) :
    (y+z)/2 = d ∧ (y-z)/2 = r := by constructor <;> linarith

theorem inverseLaw {q m p w r : ℝ} (hq : 0 < q) (hp : 0 < p) (hr : 0 < r)
    (energy : w^2 = m^2+q*p^2) (velocity : r*w = q*p) :
    1/r^2 = 1/q + (m^2/q^2)*(1/p^2) := by
  field_simp
  have eq := congrArg (fun z : ℝ => z^2) velocity
  change (r*w)^2 = (q*p)^2 at eq
  rw [mul_pow,mul_pow,energy] at eq
  linarith

theorem separate {a b x y z w : ℝ} (diff : x ≠ y) (one : z = a+b*x)
    (two : w = a+b*y) : (z-w)/(x-y) = b ∧ (x*w-y*z)/(x-y) = a := by
  rw [one,two,div_eq_iff (sub_ne_zero.mpr diff),div_eq_iff (sub_ne_zero.mpr diff)]
  constructor <;> ring

theorem parameters {a b q m : ℝ} (hq : 0 < q) (one : a = 1/q) (two : b = m^2/q^2) :
    1/a = q ∧ b/a^2 = m^2 := by
  subst a
  subst b
  constructor <;> field_simp

theorem offdiag {a b c x : ℝ} (e : 2*c = a+b+2*x) :
    c-(a+b)/2 = x := by linarith

end Recover

#print axioms Recover.pair
#print axioms Recover.interval
#print axioms Recover.slope
#print axioms Recover.inverseLaw
#print axioms Recover.separate
#print axioms Recover.parameters
#print axioms Recover.offdiag
