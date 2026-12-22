import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Readout
-- k is a meter effect trace. b, l, a count the marked slots in a high or low row.
-- z is the slot value. g is the fraction marked by the answer effect.
theorem top {g z : ℝ} (hz : z ≤ 3) (hg : 0 ≤ g) : g*z ≤ 3*g := by
  nlinarith
theorem scarcity {g z : ℝ} (hg : 0 ≤ g) (hk : g ≤ 1) :
    g*z ≤ 2*g+max (z-2) 0 := by
  rcases le_total z 2 with h | h
  · nlinarith [le_max_right (z-2) 0]
  · nlinarith [le_max_left (z-2) 0]
theorem low {g z : ℝ} (hg : 0 ≤ g) (hk : g ≤ 1) :
    g*z ≤ g + max (z-1) 0 := by
  rcases le_total z 1 with h | h
  · nlinarith [le_max_right (z-1) 0]
  · nlinarith [le_max_left (z-1) 0]
theorem high {g z : ℝ} (hg : 0 ≤ g) (hz : z ≤ 3) :
    g*z ≤ 1+3*g-z+max (z-1) 0 := by
  nlinarith [le_max_left (z-1) 0]

theorem upper {r k F : ℝ}
    (normal : k = 1)
    (total : F ≤ 14*r)
    (largest : F ≤ 8*(3*k))
    (few : F ≤ 8*(2*k)+2*r)
    (rows : F ≤ 32+4*(3*k)-10*r+4*k+6*r)
    (flat : r=8 → F ≤ 14)
    (cases : r=1 ∨ r=2 ∨ r=3 ∨ r=4 ∨ r=5 ∨ r=6 ∨ r=7 ∨ r=8) :
    F ≤ if r=1 then 14 else if r=2 then 20 else if r=3 then 22
       else if r=7 then 20 else if r=8 then 14 else 24 := by
  rcases cases with e|e|e|e|e|e|e|e <;> subst r <;> norm_num at * <;> linarith

theorem cap {x y z : ℝ} (highRows : x ≤ 6) (mediumRows : y ≤ 6)
    (lowRows : z ≤ 8) (optimal : x+y+z=20) :
    x=6 ∧ y=6 ∧ z=8 := by constructor <;> [linarith; constructor <;> linarith]

theorem entropyGap {topMass K g G : ℝ} (head : 1 ≤ K * topMass)
    (hk : 0 ≤ K) (hg : 0 ≤ g) (deficit : topMass*g ≤ G) :
    g ≤ K*G := by
  nlinarith [mul_le_mul_of_nonneg_left deficit hk, mul_le_mul_of_nonneg_right head hg]

theorem firstReversal :
    (71:ℚ)/128 < 73/128 ∧
    45/128 + 7/128*((20:ℚ)/28 - 1/2) = 93/256 ∧
    (93:ℚ)/256 - 23/64 = 1/256 := by norm_num

end Readout

#print axioms Readout.top
#print axioms Readout.scarcity
#print axioms Readout.low
#print axioms Readout.high
#print axioms Readout.upper
#print axioms Readout.cap
#print axioms Readout.entropyGap
#print axioms Readout.firstReversal
