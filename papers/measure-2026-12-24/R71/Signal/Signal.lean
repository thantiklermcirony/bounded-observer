import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace RingRecord

theorem kinetic (a b : ℝ) : (a^2+2*(b/2)^2-(a+b)^2)/2= -a*b-b^2/4 := by ring

theorem reduction (V h l : ℝ) (hV : 0<V) (hl : 0<l) :
    -(-V*l)*(-(l*V/4+h/l))/V+(-V*l)^2/(4*V)+h=0 := by
  field_simp
  ring

theorem expansion (l e : ℝ) (hl : 0<l) :
    -1/4+(1/2+e)/l^2-(1/4+e)=(1/2+e)*(1/l^2-1) := by
  field_simp
  ring

theorem positivePair (f g : ℝ) (hf : |f|≤1) (hg : 0≤g) :
    g≤g*(2+f) ∧ g≤g*(2-f) := by
  rw [abs_le] at hf
  constructor <;> nlinarith

theorem response (z : ℝ) (h : 0≤z) (k : z≤1) :
    0≤16*z^2*(1-z)^2 ∧ 16*z^2*(1-z)^2≤1 := by
  have h₁ : 0≤4*z*(1-z) := by nlinarith
  have h₂ : 4*z*(1-z)≤1 := by nlinarith [sq_nonneg (2*z-1)]
  have h₃ : (4*z*(1-z))^2≤1 := by nlinarith
  constructor
  · positivity
  · linear_combination h₃

theorem velocityCharge (p v v' w h d f : ℝ)
    (h₁ : v'= -w) :
    (p-v)*(-(1+d)*(w+h+f)-v') + h*((1+d)*p-v)
    = v*h*d - d*w*(p-v)-(1+d)*f*(p-v) := by
  rw [h₁]
  ring

theorem modulated (p v w h d f y c D : ℝ) :
    (p-v)*(-(1+d)*(w+h+f)+w) + h*(1+d)*p - c*v*y +
       2*D + 4*y*((1+d)*p-v)
    = 2*D+v*(h-c*y)+v*d*h-d*w*(p-v)+4*(1+d)*(p-v)*y+
      4*v*d*y-(1+d)*(p-v)*f := by ring

theorem cross (a y d : ℝ) (hd : 0≤d) :
    |a*y|≤(a^2/2+d+2*y^2)/2 := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (a-2*y),sq_nonneg (a+2*y)]

theorem sqrtRate (r w k : ℝ) (hr : 0<r)
    (h : 2*r*w≤24*r^2+k*r) : w≤12*r+k/2 := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith

theorem relayError (δ e p : ℝ) (hp : 0≤p) (h : p≤δ+e) :
    p^2≤(δ+e)^2 := by nlinarith

theorem inverseVelocity (v a b : ℝ) (hv : 0<v) (h : a*v = -b) :
    -(a/v^3)=b/v^4 := by
  field_simp
  linarith

theorem forwardOrder (x y b c w : ℝ)
    (hx : 0<x) (h : x<y) (hb : 0<b) (hc : b≤c) (hw : 0<w) :
    b*w*x^3<c*w*y^3 := by
  have hy : 0<y := by linarith
  have h₁ : x^3<y^3 := by
    have ht : 0 < (y-x)*(y^2+x*y+x^2) :=
      mul_pos (by linarith) (by positivity)
    nlinarith
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_left h₁ (by positivity : 0<b*w))
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hc hw.le) (by positivity))

theorem twoWidths (r u v : ℝ) :
    r*u/2-r/2*v=r/2*(u-v) := by ring

theorem chooseBand (obs truth a b err : ℝ) (h : |obs-truth|≤err)
    (h1 : truth≤a) (h2 : a+2*err<b) :
    2*obs<a+b := by
  rw [abs_le] at h
  linarith

theorem finalRisk (a b r : ℝ) (ha : a≤344/10000000) (hb : b≤374/10000000)
    (hp : 0≤r) (hr : r≤a+b) : r^2 < 52/10000000000 := by
  have h : r≤718/10000000 := by linarith
  nlinarith

end RingRecord

#print axioms RingRecord.kinetic
#print axioms RingRecord.reduction
#print axioms RingRecord.expansion
#print axioms RingRecord.positivePair
#print axioms RingRecord.response
#print axioms RingRecord.velocityCharge
#print axioms RingRecord.modulated
#print axioms RingRecord.cross
#print axioms RingRecord.sqrtRate
#print axioms RingRecord.relayError
#print axioms RingRecord.inverseVelocity
#print axioms RingRecord.forwardOrder
#print axioms RingRecord.twoWidths
#print axioms RingRecord.chooseBand
#print axioms RingRecord.finalRisk
