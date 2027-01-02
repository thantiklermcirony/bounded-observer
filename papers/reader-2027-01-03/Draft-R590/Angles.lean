import Mathlib
/- Leading order algebra. The geometric hypotheses and error estimates are on paper. -/
namespace EchoAngle

theorem transfer (u v slope : ℝ) (hu : u ≠ 0) (hv : v ≠ 0) :
    (v*slope*u) / (v*u) = slope := by
  field_simp

theorem flat (a b c s : ℝ) (hs : c^2 - s^2 = 1) :
    (b*c-a)^2 - (b*s)^2 = a^2+b^2-2*a*b*c ∧
    (b-a*c)^2 - (a*s)^2 = a^2+b^2-2*a*b*c := by
  constructor
  · linear_combination b^2 * hs
  · linear_combination a^2 * hs

theorem first_variation (a b c s l K H Ha Hb : ℝ) (hl : l ≠ 0)
    (h0 : l^2=a^2+b^2-2*a*b*c) (hh : 6*l*H=K*s^2*a^2*b^2)
    (h1 : l^2*Ha+(a-b*c)*H=K*s^2*a*b^2*l/3)
    (h2 : l^2*Hb+(b-a*c)*H=K*s^2*a^2*b*l/3) :
    a*Ha+b*Hb=3*H := by
  apply mul_left_cancel₀ (pow_ne_zero 2 hl)
  linear_combination a*h1 + b*h2 - 2*l*hh/3 + H*h0

theorem defect (a b s l K H Ha Hb beta gamma : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hs : s ≠ 0)
    (hh : 6*l*H=K*s^2*a^2*b^2)
    (dh : a*Ha+b*Hb=3*H)
    (h1 : b*s*beta = -l*Ha) (h2 : a*s*gamma=l*Hb) :
    gamma-beta=K*a*b*s/2 := by
  apply mul_left_cancel₀ (mul_ne_zero (mul_ne_zero ha hb) hs)
  linear_combination b*h2 - a*h1 + l*dh + hh/2

theorem scale (a b s K r : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hs : s ≠ 0) (hr : r ≠ 0) :
    4*(K*a*b*s/2)/((r*a)*(2*r*b*s))=K/r^2 := by
  field_simp
  ring

theorem complete (ric scalar g stress trace k : ℝ) (hk : k ≠ 0)
    (law : stress - trace*g/4 = k*(ric - scalar*g/4)) :
    ric - scalar*g/2 + ((trace/k + scalar)/4)*g = stress/k := by
  field_simp
  linarith

end EchoAngle
#print axioms EchoAngle.transfer
#print axioms EchoAngle.flat
#print axioms EchoAngle.first_variation
#print axioms EchoAngle.defect
#print axioms EchoAngle.scale
#print axioms EchoAngle.complete
