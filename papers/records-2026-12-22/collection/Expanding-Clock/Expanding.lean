import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NoncommRing

namespace Expanding

/- Kinematics and response. -/
theorem rootConstraint (a g H P : ℝ) (hg : g ≠ 0)
    (hp : -g*P^2+12*a*H=0) : P^2=12*a*H/g := by
  rw [eq_div_iff hg]
  linarith

theorem clockDerivative (k h c w : ℝ) (h1 : k^2=c*h) (h2 : 2*k*w=c) :
    k*(2*h*w-k)=0 := by
  linear_combination h*h2 - h1

theorem fieldSpread (R B : ℝ) :
    R^2/3 ≤ B^2/12+3*(R/3)^2 := by nlinarith [sq_nonneg B]

theorem singleAxis (b c m : ℝ) :
    2*m^2*c^2 ≤ 2*m^2*(b^2+c^2) := by
  nlinarith [sq_nonneg (m*b)]

theorem shortDet (h : ℝ) :
    (-3*h^2/4)*(-h^3/12+h^4/16)-(-h^3/12)*(-3*h^2/4+h^3/2) =
    -h^6/192 := by ring

theorem controlRows (a b c d p q : ℝ) (h : a*d-b*c ≠ 0) :
    let x:=(-p*d-q*c)/(a*d-b*c)
    let y:=(p*b+q*a)/(a*d-b*c)
    x*a+y*c = -p ∧ x*b+y*d = q := by
  dsimp
  constructor <;> rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div, div_eq_iff h] <;> ring

theorem phaseLoop (x y u v a b : ℝ) :
    (x*v-u*y)+(u*b-a*v)+(a*y-x*b)=(x-a)*(v-b)-(u-a)*(y-b) := by ring

/- Relative operators and their commutation obstruction. -/
theorem relative {R : Type} [Monoid R] (v w i : R) (h : i*v=1)
    (he : v*(v*w)=(v*w)*v) : v*w=w*v := by
  have k := congrArg (fun t => i*t) he
  simpa only [← mul_assoc, h, one_mul] using k

theorem invertCommutator {R : Type} [Monoid R] (x y z : R)
    (hy : y*z=1) (hz : z*y=1) (hc : z*x=x*z) : x*y=y*x := by
  calc
    x*y = (y*z)*x*y := by rw [hy, one_mul]
    _ = y*(z*x)*y := by rw [mul_assoc y z x]
    _ = y*(x*z)*y := by rw [hc]
    _ = y*x := by rw [← mul_assoc y x z, mul_assoc (y*x) z y, hz, mul_one]

theorem eliminateFirst {R : Type} [Ring R] (x y b c : R) :
    x*y+b*c-x*c-b*y=(x-b)*(y-c) := by noncomm_ring

theorem residualSign (x : ℝ) (h : ∀ t : ℝ, 0 ≤ t*x+x*t) : x=0 := by
  linarith [h (-1),h 1]

theorem fourthOrder (a b c d w : ℝ) :
    -(a-b)*((c-d)*w/3)+(c-d)*((a-b)*w/4) =
    -(a-b)*(c-d)*w/12 := by ring

theorem obstruction (a b c d w : ℝ)
    (h1 : a<b) (h2 : c<d) (hw : 0<w) :
    -(a-b)*(c-d)*w/12 < 0 := by
  have hp:=mul_pos (mul_pos (sub_pos.mpr h1) (sub_pos.mpr h2)) hw
  linarith

theorem smallerRootGap (a b c d t : ℝ) (h : a+b<c+d)
    (u : 0<a+b) (v : 0<t) (ha : (a-b)*(a+b)=t)
    (hc : (c-d)*(c+d)=t) : c-d<a-b := by
  have hp : 0<c-d := pos_of_mul_pos_left (hc.symm ▸ v) (by linarith)
  apply lt_of_mul_lt_mul_right _ u.le
  nlinarith [mul_pos hp (sub_pos.mpr h)]

theorem entanglementWitness (a b : ℝ) (ha : 5/8 ≤ a)
    (hb : 3/4-(3/4)^3/6 ≤ b) : (1-4*a*b)/18 < -38/1000 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

/- Finite readout, error budgets and calibration. -/
theorem squareDuty (x y q : ℝ) :
    (x+q*y)^2-x^2=q*(2*x*y+q*y^2) := by ring

theorem persistentEffect {R : Type} [Ring R] (x y : R)
    (h : x*y=y*x) (k : x*x+y*y=1) :
    y*x+(-x)*y=0 ∧ y*y+(-x)*(-x)=1 := by
  constructor
  · rw [neg_mul,h,add_neg_cancel]
  · rw [neg_mul_neg,add_comm,k]

theorem branchAction {R : Type} [Ring R] (p : R) (hp : p*p=p) :
    (1-(p+p))*(1-(p+p))=1 := by
  simp only [sub_mul,mul_sub,one_mul,mul_one,add_mul,mul_add,hp]
  noncomm_ring

theorem pressureCost (u v L x : ℝ) (he : u ≤ x) (hp : x ≤ 3*v*L^2/4) :
    4*u ≤ 3*v*L^2 := by linarith

theorem tenLevels (p q : ℝ) (hp : 8138828111/10^10 ≤ p)
    (hq : q ≤ 8067618847/10^10) : 712/100000 < p-q := by linarith

theorem errorNorm (e : ℝ) (he : 0 ≤ e) (hu : e ≤ 18/10^9) :
    2*e+e^2 ≤ 37/10^9 := by nlinarith

theorem storedSeparation (q a b : ℝ) (hq : q ≤ -46333293/10^10)
    (ha : (1-q)/2-35/10^5 ≤ a) (hb : b ≤ 1/2+35/10^5) :
    8/10000 ≤ a-50115/100000 ∧ 8/10000 ≤ 50115/100000-b := by
  constructor <;> linarith

theorem noBend (a b u : ℝ) :
    (a+4*b*u)-3*(a+2*b*u)+2*(a+b*u)=0 := by ring

theorem cubicBend (s C : ℝ) :
    C*(4*s)^3/6-3*(C*(2*s)^3/6)+2*(C*s^3/6)=7*C*s^3 := by ring

theorem extrapolate (a b c C s : ℝ)
    (h : 3*(b-C*(2*s)^3/6) ≤ (c-C*(4*s)^3/6)+2*(a-C*s^3/6)) :
    7*C*s^3 ≤ c-3*b+2*a := by linarith

theorem DyadicAverage (u v w : ℝ) (h : w-3*v+2*u=0) :
    w-v=2*(v-u) := by linarith

end Expanding

#print axioms Expanding.rootConstraint
#print axioms Expanding.clockDerivative
#print axioms Expanding.fieldSpread
#print axioms Expanding.singleAxis
#print axioms Expanding.shortDet
#print axioms Expanding.controlRows
#print axioms Expanding.phaseLoop
#print axioms Expanding.relative
#print axioms Expanding.invertCommutator
#print axioms Expanding.eliminateFirst
#print axioms Expanding.residualSign
#print axioms Expanding.fourthOrder
#print axioms Expanding.obstruction
#print axioms Expanding.smallerRootGap
#print axioms Expanding.entanglementWitness
#print axioms Expanding.squareDuty
#print axioms Expanding.persistentEffect
#print axioms Expanding.branchAction
#print axioms Expanding.pressureCost
#print axioms Expanding.tenLevels
#print axioms Expanding.errorNorm
#print axioms Expanding.storedSeparation
#print axioms Expanding.noBend
#print axioms Expanding.cubicBend
#print axioms Expanding.extrapolate
#print axioms Expanding.DyadicAverage
