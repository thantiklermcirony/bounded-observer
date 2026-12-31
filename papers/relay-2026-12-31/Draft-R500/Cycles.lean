import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Cycles500

theorem length (expected tau B : ℝ) (h : expected*B ≤ tau+2*B)
    (hb : 0 < B) (ht : 2*tau ≤ B) : expected ≤ 5/2 := by
  apply le_of_mul_le_mul_right _ hb
  linarith

theorem reward (a z m : ℝ) (ha : 0 ≤ a) (hz : 0 ≤ z)
    (hm : 0 ≤ m) (h : a^2 ≤ z^2*m^2) : a^2 ≤ z*(a*m) := by
  have h1 : a ≤ z*m := by
    by_contra! bad
    nlinarith [mul_nonneg hz hm, sq_nonneg (a-z*m), mul_pos (sub_pos.mpr bad) (add_pos_of_pos_of_nonneg (lt_of_le_of_lt (mul_nonneg hz hm) bad) (mul_nonneg hz hm))]
  nlinarith [mul_le_mul_of_nonneg_left h1 ha]

theorem starts (n l e k : ℝ) (he : e ≤ 5/2) (hk : 0 ≤ k)
    (hl : l ≤ k*e) (hn : n ≤ 3*l) : 2*n/15 ≤ k := by
  nlinarith [mul_le_mul_of_nonneg_left he hk]

theorem constant (x v w : ℝ) 
    (hv : v ≤ 3*x) (hw : w ≤ 27*x) : (v+w)/60 ≤ x/2 := by
  linarith

theorem coefficient (x : ℝ) (hx : 0 ≤ x) (hy : x^2=2) :
    1 ≤ 27*(2*x/75) := by
  nlinarith

end Cycles500

#print axioms Cycles500.length
#print axioms Cycles500.reward
#print axioms Cycles500.starts
#print axioms Cycles500.constant
#print axioms Cycles500.coefficient
