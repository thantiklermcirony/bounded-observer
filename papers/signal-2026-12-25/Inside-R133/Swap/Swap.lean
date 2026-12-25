import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Swap
noncomputable section

theorem localTotal (B x y : ℝ) :
    y + (B-x) = B+(y-x) := by ring

theorem balance (B x y : ℝ) :
    (y + (B-x)) + (x + (B-y)) = 2*B := by ring

theorem ordering (m : ℝ → ℝ) (inc : StrictMono m) (A u v : ℝ) :
    m (A+u) < m (A+v) ↔ u < v := by
  rw [inc.lt_iff_lt, add_lt_add_iff_left]

theorem signFromCounts (x y a b e : ℝ) (hx : a ≤ x+e) (hy : y-e ≤ b)
    (sep : b+2*e < a) : y < x := by linarith

theorem centralChange (l c r : ℝ) :
    (l-c)+(r-c)=2*((l+r)/2-c) := by ring

theorem discrimination (s : ℝ) :
    (1-(1-4/7*s)^2)-s = s*(7-16*s)/49 := by ring

theorem phaseEdge (s : ℝ) (hp : 0<s) (hu : s<7/16) :
    s < 1-(1-4/7*s)^2 := by
  have t := mul_pos hp (show 0 < 7-16*s by linarith)
  linarith [discrimination s]

theorem phaseSixth :
    (1-(1-4/7*(1/4:ℝ))^2)-1/4 = 3/196 := by norm_num

theorem contrast (m2 m1 c p1 p2 : ℝ) :
    (7*m1 - 2*m2 - 5*c) - (2*p2 + 5*c - 7*p1) =
      14*((m1+p1)/2 - ((m2+p2)/7 + 5*c/7)) := by ring

theorem cancellation (A L g z : ℝ) :
    (7*(A-L+g+z) - 2*(A-2*L+4*g) -5*A) -
      (2*(A+2*L+4*g)+5*A-7*(A+L+g+z)) = 14*z-2*g := by ring

theorem chargeFlip (g : ℝ) (hg : 0<g) :
    14*0-2*g < 0 ∧ 0 < 14*(g/5)-2*g := by constructor <;> linarith

theorem squareParity (i : ℤ) :
    i^2 % 4 = i % 2 := by
  have r : i = 2*(i/2) ∨ i=2*(i/2)+1 := by omega
  rcases r with r|r
  · have a : i^2=4*(i/2)^2 := by
      conv_lhs => rw [r]
      ring
    omega
  · have b : i^2=4*((i/2)^2+i/2)+1 := by
      conv_lhs => rw [r]
      ring
    omega

theorem leastWidth (q o m : ℤ) (neg : q < 0) (flip : 0 < 5*q+o)
    (balance : q % 2=0) (res : q % 4=o % 4) (limit : o ≤ 2*m) :
    7 ≤ m := by omega

theorem saving (g : ℝ) :
    ((g+g/5) - 8*g/7) = 2*g/35 := by ring

theorem limitMean (L H : ℝ) (l : 0 ≤ L) (sep : 10*L < H) :
    (8/9)*L < (8/81)*H := by linarith

theorem fourthContrast (a b c d e : ℝ) :
    (a+3*c-4*b) - (4*d-3*c-e) = a-4*b+6*c-4*d+e := by ring

theorem blindSignal (g z : ℝ) :
    ((g+z)+(g+z)-2*0) - (0+4*g-2*(g+z)) = 4*z := by ring

end
end Swap

#print axioms Swap.localTotal
#print axioms Swap.balance
#print axioms Swap.ordering
#print axioms Swap.signFromCounts
#print axioms Swap.centralChange
#print axioms Swap.discrimination
#print axioms Swap.phaseEdge
#print axioms Swap.phaseSixth
#print axioms Swap.contrast
#print axioms Swap.cancellation
#print axioms Swap.chargeFlip
#print axioms Swap.squareParity
#print axioms Swap.leastWidth
#print axioms Swap.saving
#print axioms Swap.limitMean
#print axioms Swap.fourthContrast
#print axioms Swap.blindSignal
