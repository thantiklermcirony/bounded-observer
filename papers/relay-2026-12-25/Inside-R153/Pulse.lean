import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Pulse

/-- Use the pulse coordinates, with the full changes both normalized to one. -/
def test (a b y z : ℝ) : Prop :=
  y*b*(a+z-1) = a*z*(y+b-1)

theorem fourChords (a b y z m u v w : ℝ)
    (ma : a*u=m*y) (mb : z*v=m*b) (mid : (a+z-1)*w=m*(y+b-1))
    (nm : m ≠ 0) (na : a ≠ 0) (nz : z ≠ 0) (sep : a+z-1 ≠ 0) :
    u*v=m*w ↔ test a b y z := by
  have eq : (a*z*(a+z-1))*(u*v-m*w) =
      m^2*(y*b*(a+z-1)-a*z*(y+b-1)) := by
    linear_combination z*(a+z-1)*v*ma + m*y*(a+z-1)*mb - a*z*m*mid
  unfold test
  rw [← sub_eq_zero,← sub_eq_zero (a := y*b*(a+z-1))]
  constructor
  · intro h
    rw [h,mul_zero] at eq
    exact (mul_eq_zero.mp eq.symm).resolve_left (pow_ne_zero 2 nm)
  · intro h
    rw [h,mul_zero] at eq
    exact (mul_eq_zero.mp eq).resolve_left (mul_ne_zero (mul_ne_zero na nz) sep)

theorem equalInputs (t y z : ℝ) (pos : t ≠ 0) (small : t ≠ 1) :
    test t t y z ↔ y=z := by
  unfold test
  constructor
  · intro h
    have e : t*(t-1)*(y-z)=0 := by linear_combination h
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left
      (mul_ne_zero pos (sub_ne_zero.mpr small)))
  · intro h
    rw [h]
    ring

theorem unequalInputs (a b y z : ℝ) :
    test a b y z ↔ y*(1-a)*b*(1-z)=z*(1-b)*a*(1-y) := by
  unfold test
  constructor <;> intro h <;> linear_combination -h

theorem response (k a b y z : ℝ)
    (f : (1-a)*y=k*a*(1-y)) (r : (1-b)*z=k*b*(1-z)) :
    test a b y z := by
  rw [unequalInputs]
  linear_combination b*(1-z)*f-a*(1-y)*r

theorem strictGain (t k y : ℝ) (lo : 0<t) (hi : t<1) (gain : 1<k)
    (resp : (1-t)*y=k*t*(1-y)) : t<y := by
  by_contra! e
  have z := mul_pos (mul_pos (sub_pos.mpr gain) lo) (sub_pos.mpr (lt_of_le_of_lt e hi))
  linarith

theorem finiteFailure (t y z : ℝ) (ht : t=3/4) (e : y=207/256) (f : z=4/5) :
    208*(y*(z+t-1))=207*(z*(y+t-1)) ∧ ¬test t t y z := by
  rw [ht,e,f]
  unfold test
  constructor <;> norm_num

theorem binError (u z d x : ℝ) (pos : 0<u)
    (domination : x*u ≤ d*(2*z)) :
    x ≤ (2*d*z)/u := by
  rw [le_div_iff₀ pos]
  linarith

end Pulse
#print axioms Pulse.fourChords
#print axioms Pulse.equalInputs
#print axioms Pulse.unequalInputs
#print axioms Pulse.response
#print axioms Pulse.strictGain
#print axioms Pulse.finiteFailure
#print axioms Pulse.binError
