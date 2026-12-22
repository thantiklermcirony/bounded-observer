import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

namespace AreaDetector

/- Scalar obligations for the reduced Einstein solution. -/
theorem fluxFactor (a b : ℝ) :
    ((a^2+b^2)/2)^2-(a*b)^2 = ((a^2-b^2)/2)^2 := by ring

theorem transverseLimit (t : ℝ) (ht : 1 ≤ t) (he : t ≤ 5) :
    2*t/(6+t) ≤ 10/11 := by
  apply (div_le_iff₀ (by linarith : 0 < 6+t)).mpr
  linarith

theorem timeCorrection (p q h : ℝ) :
    ((p-h*q)^2-p^2)/2 = -((-h^2)*q^2+2*h*q*p)/2 := by ring

theorem spaceCorrection (p q h x : ℝ) :
    (p-h*q)*x-p*x= -h*(2*q*x)/2 := by ring

theorem constraintPropagation (p q x y h z : ℝ) :
    (y+h^2*q-h*p)*x+(p-h*q)*z =
    (p-h*q)*(z-h*x)+x*y := by ring

theorem affineLift (w a x y f : ℝ) :
    (w*y+a*f*x)^2/2 = w^2*y^2/2+x*(a^2*f^2*x/2+w*a*f*y) := by ring

theorem response (u g : ℝ) (hu : 0 ≤ u) :
    g*(1-7/(7+u))=g*u/(7+u) := by
  have h : 7+u ≠ 0 := by linarith
  field_simp
  ring

theorem recordMomentum (v p u : ℝ) (hu : 0 ≤ u) :
    (p-(7+u)/7*(p-v/(7+u)))/2=(v-u*p)/14 := by
  have h : 7+u ≠ 0 := by linarith
  field_simp
  ring

theorem signalLower (u : ℝ) (hu : 79/20 ≤ u) :
    1154/100 < 32*u/(7+u) := by
  apply (lt_div_iff₀ (by linarith : 0 < 7+u)).mpr
  linarith

theorem varianceBound (g v : ℝ) (hg : g^2 ≤ 41/100)
    (hv : v ≤ (17/2+137/60)/(314/100)+5/8) :
    1+(1+g^2)/2*v < 3862/1000 := by
  have h1 : 0 ≤ (1+g^2)/2 := by nlinarith [sq_nonneg g]
  linarith [mul_le_mul_of_nonneg_left hv h1]

theorem noiseMargin (x v : ℝ) (hx : 1154/100 < x) (hv : v < 3862/1000) :
    (586/100)^2*v < x^2 := by
  nlinarith [sq_nonneg (x-1154/100)]

theorem readCost (r : ℝ) (hr : r^2 ≤ 41/100) :
    (1+r^2)/16*(15/2) < 661/1000 := by linarith

/- Direct transfer in the positive kinetic class. -/
theorem bilinearPolar (u v a b c : ℝ) :
    (a*u+b*v)*(a*u-b*v) + c*(u+v)*(u-v) =
    a^2*u^2-b^2*v^2+c*(u^2-v^2) := by ring

theorem orderCone (d v : ℝ) (hu : d+v ≤ 1) (hl : -1 ≤ d-v) :
    v ≤ 1 ∧ d ≤ 1-v ∧ -d ≤ 1-v := by
  constructor
  · linarith
  · constructor <;> linarith

theorem shearDet (s : ℝ) : (1+s^2)*1-(-s)^2=1 := by ring

theorem shearCone (s x y : ℝ) :
    (1+s^2)*x^2-2*s*x*y+y^2 + (2*s*x^2-2*x*y)=(y-(s+1)*x)^2 ∧
    (1+s^2)*x^2-2*s*x*y+y^2 - (2*s*x^2-2*x*y)=(y-(s-1)*x)^2 := by
  constructor <;> ring

theorem hyperboloid (p q r : ℝ) :
    (p+q)*(p-q)-r^2=p^2-q^2-r^2 := by ring

theorem directionBound (x y m d : ℝ) (hm : 0 ≤ m) (hd : 0 ≤ d)
    (h : y ≤ (m+d)*x-m*d) :
    4*m*d*y ≤ (m+d)^2*x^2 := by
  have h1 : 0 ≤ 4*m*d := by
    exact mul_nonneg (by linarith) hd
  linarith [mul_le_mul_of_nonneg_left h h1,sq_nonneg ((m+d)*x-2*m*d)]

theorem affineBounds (T a : ℝ) (hp : 2*T*a ≤ 1+(T-1)*a)
    (hn : -2*T*a ≤ 1+(T-1)*a) :
    (T+1)*a ≤ 1 ∧ -1 ≤ (3*T-1)*a := by
  constructor <;> linarith

theorem loopCost (l A p : ℝ) (hp : 0 < p) (ha : p ≤ A)
    (h : 4*p*A+A^2 ≤ l^2) : 5*p^2 ≤ l^2 := by
  nlinarith [mul_le_mul_of_nonneg_left ha hp.le,sq_nonneg (A-p)]

theorem loopDisk (p c s : ℝ) (hyp : c^2-s^2=1) :
    (2*p*s)^2=4*p*(2*p*(c-1))+(2*p*(c-1))^2 := by
  linear_combination -4*p^2*hyp

theorem rightAngleCircle (p s : ℝ) (h : (3/2:ℝ)^2-s^2=1) :
    (2*p*s)^2=5*p^2 := by
  linear_combination -4*p^2*h

theorem flatShortfall (p : ℝ) (hp : 0 < p) : (2*p)^2 < 5*p^2 := by
  nlinarith [mul_pos hp hp]

theorem twistedSpectrum (w a p : ℝ)
    (h : (w-a)*(w+2*p-a) ≥ 0) :
    a*(2*p-a) ≤ w^2+2*(p-a)*w := by linarith

theorem returnLower (s a p : ℝ) (hp : p/2 ≤ a) (ha : a ≤ p)
    (he : a*(2*p-a) ≤ s^2/4) : 3*p^2 ≤ s^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr ha),
    sq_nonneg (a-p/2)]

/- Signal and resource scalings in Dilation. -/
theorem initialConstraint (d t u : ℝ) (hd : d^2=3-t^2-u^2) :
    (3+d^2+t^2+u^2)/2=3 := by linarith

theorem energyDuration (l x m h : ℝ) :
    (l*x^2*m/2)*l/h=(x*l)^2*m/(2*h) := by ring

theorem helstromFloor (q x : ℝ) (hx : x^2=1-q) :
    q/4 ≤ (1-x)/2 := by nlinarith [sq_nonneg (1-x)]

theorem coneCap (r d : ℝ) (hr : 0 ≤ r) (hb : r ≤ 8) :
    64*(r^2-d^2) ≤ r^2*(64-d^2) := by
  have h : r^2 ≤ 64 := by nlinarith
  linarith [mul_le_mul_of_nonneg_right h (sq_nonneg d)]

end AreaDetector

#print axioms AreaDetector.fluxFactor
#print axioms AreaDetector.transverseLimit
#print axioms AreaDetector.timeCorrection
#print axioms AreaDetector.spaceCorrection
#print axioms AreaDetector.constraintPropagation
#print axioms AreaDetector.affineLift
#print axioms AreaDetector.response
#print axioms AreaDetector.recordMomentum
#print axioms AreaDetector.signalLower
#print axioms AreaDetector.varianceBound
#print axioms AreaDetector.noiseMargin
#print axioms AreaDetector.readCost
#print axioms AreaDetector.bilinearPolar
#print axioms AreaDetector.orderCone
#print axioms AreaDetector.shearDet
#print axioms AreaDetector.shearCone
#print axioms AreaDetector.hyperboloid
#print axioms AreaDetector.directionBound
#print axioms AreaDetector.affineBounds
#print axioms AreaDetector.loopCost
#print axioms AreaDetector.loopDisk
#print axioms AreaDetector.rightAngleCircle
#print axioms AreaDetector.flatShortfall
#print axioms AreaDetector.twistedSpectrum
#print axioms AreaDetector.returnLower
#print axioms AreaDetector.initialConstraint
#print axioms AreaDetector.energyDuration
#print axioms AreaDetector.helstromFloor
#print axioms AreaDetector.coneCap
