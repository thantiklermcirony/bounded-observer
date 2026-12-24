import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Device
noncomputable section

-- Columns have nonnegative amplitudes. S is the cross overlap and V the retained one.
theorem norm (x y z w : ℝ) (a : x^2+y^2=1) (b : z^2+w^2=1) :
    (x*z+y*w)^2 + (x*w-y*z)^2 = 1 := by
  linear_combination (z^2+w^2)*a + b

theorem auxiliary (x y z w : ℝ) (a : x^2+y^2=1) (b : z^2+w^2=1) :
    2*((x+w)/2)^2-1 ≤ x*w-y*z := by
  nlinarith only [a,b,sq_nonneg (y-z)]

theorem limit (x y z w : ℝ) (a : x^2+y^2=1) (b : z^2+w^2=1) :
    (x*z+y*w)^2 ≤ 3/4 ∨ ((x+w)/2)^2 ≤ 3/4 := by
  rcases le_or_gt (((x+w)/2)^2) (3/4) with h|h
  · exact Or.inr h
  have e : 1/2 < x*w-y*z := by linarith only [h, auxiliary x y z w a b]
  left
  nlinarith only [norm x y z w a b, e, sq_nonneg (x*w-y*z-1/2)]

theorem coherence (q c x y z w : ℝ) (a : x^2+y^2=1) (b : z^2+w^2=1)
    (one : 2*q^2 ≤ c^2*(x*z+y*w)^2) (two : 2*q^2 ≤ c^2*((x+w)/2)^2) :
    8*q^2 ≤ 3*c^2 := by
  rcases limit x y z w a b with h|h
  · linarith only [one,mul_le_mul_of_nonneg_left h (sq_nonneg c)]
  · linarith only [two,mul_le_mul_of_nonneg_left h (sq_nonneg c)]

theorem partner (q c g : ℝ) (bound : 8*q^2 ≤ 3*c^2)
    (ladder : 4*c^2 ≤ g^2) : 32*q^2 ≤ 3*g^2 := by linarith

theorem balance (p t : ℝ) (h : t^2 ≤ p*(1-p)) : 4*t^2 ≤ 1 := by
  nlinarith [sq_nonneg (2*p-1)]

theorem overlap (u v c : ℝ) (h : c^2 ≤ u*v) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    2*c ≤ (u+v)/2+c := by
  by_contra! bad
  nlinarith [sq_nonneg (u-v), mul_nonneg (sub_nonneg.mpr bad.le)
    (show 0 ≤ c+(u+v)/2 by linarith)]

theorem highScore (q c F : ℝ) (lo : 3/10 ≤ q) (h : 8*q^2 ≤ 3*c^2)
    (hc : 0 ≤ c) (w : 2*c ≤ F) : 24/25 ≤ F^2 := by
  nlinarith [sq_nonneg (q-3/10),mul_nonneg (sub_nonneg.mpr w)
    (show 0 ≤ F+2*c by linarith)]

theorem noSeparableQubit (q g : ℝ) (lo : 3/10 ≤ q)
    (bound : 32*q^2 ≤ 3*g^2) (h : 4*g^2 ≤ 1) : False := by
  nlinarith [sq_nonneg (q-3/10)]

end
end Device

#print axioms Device.norm
#print axioms Device.auxiliary
#print axioms Device.limit
#print axioms Device.coherence
#print axioms Device.partner
#print axioms Device.balance
#print axioms Device.overlap
#print axioms Device.highScore
#print axioms Device.noSeparableQubit
