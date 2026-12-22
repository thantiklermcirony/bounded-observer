import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

namespace MaterialSignal

/- Scalar obligations in Einstein, Future and Memory. -/
theorem launchConstraint (d u : ℝ) (e : d^2=2-u^2) :
    (3+1+d^2+u^2)/2=3 ∧ 6*(1/5:ℝ)^2=2*(1/25)*3 := by
  constructor
  · linarith
  · norm_num

theorem dominantFlux (a b : ℝ) : a*b ≤ (a^2+b^2)/2 := by
  nlinarith [sq_nonneg (a-b)]

theorem simultaneousFlip (a b c : ℝ) : c*(-a- -b)^2=c*(a-b)^2 := by ring

theorem blindSign (q : ℝ) : (q+(1-q))/2=1/2 := by ring

theorem damping (E d c r : ℝ) (he : 0 ≤ E) (hr : r ≤ c/2)
    (hd : d ≤ -c*E+r*E) : d ≤ -(c/2)*E := by
  linarith [mul_le_mul_of_nonneg_right hr he]

theorem meanFree (a m : ℝ) :
    (a-m)^2+2*m*(a-m)+m^2=a^2 := by ring

theorem switchPositive (w a2 x : ℝ) (hw : 18/1000 < w) (ha : a2 ≤ 4)
    (hx : x ≤ 1) (hz : 0 ≤ x) : 2/1000 < w-2*(1/500)*a2*x := by
  linarith [mul_le_mul_of_nonneg_right ha hz]

theorem totalCharge (a b j : ℝ) : (a-j)+(b+j)=a+b := by ring

theorem storedFloor (i : ℝ) (hi : 3/22528000 < i) :
    5/100000000000 < (18/10)*(88/100)*i/4096 := by linarith

theorem tailSign (e l c : ℝ) (hl : 0 < l) (hc : 5/100000000000 < c)
    (he : -(25/1000000000000)*l ≤ e) : 25/1000000000000*l < l*c+e := by
  linarith [mul_lt_mul_of_pos_left hc hl]

theorem copyEnergy (a b s : ℝ) (h : a^2=b^2+s^2) : a^2-b^2=s^2 := by linarith

/- Variance of a correlated average. Local noise decays, shared noise persists. -/
theorem commonVariance (n u v : ℝ) (hn : n ≠ 0) :
    (n*(u+v)+n*(n-1)*u)/n^2=u+v/n := by
  field_simp
  ring

theorem floorVariance (n u v : ℝ) (hn : 0 < n) (hv : 0 < v) :
    u < u+v/n := by linarith [div_pos hv hn]

theorem weakGate (a b : ℝ) (ha : a ≤ 13277/1433600000000)
    (hb : 24/1000 ≤ b) : (41/100)*a < (17/100000000)*b := by linarith

/- From four null rotations, extract the quartic and quadratic coefficients.
   The positivity argument removing cross covariance is in the paper. -/
theorem quarticElimination (a b c d : ℝ)
    (p : a+b+c+d=0) (q : -a+b-c+d=0)
    (r : 2*a+4*b+8*c+16*d=0) (s : -2*a+4*b-8*c+16*d=0) :
    d=0 ∧ b=0 := by constructor <;> linarith

theorem mixedElimination (a v : ℝ) (p : a+4*v=0) (q : -a+4*v=0) :
    v=0 := by linarith

theorem boostWeight (f k : ℝ) : (f*k*k)^2=f^2*k^4 := by ring

theorem scalarTrace (a b p r : ℝ) (h : 0 < 6*a+b)
    (hp : (6*a+b)*p=6*a) (hr : (6*a+b)*r=30*b) : r=30*(1-p) := by
  apply mul_left_cancel₀ (ne_of_gt h)
  linarith

theorem axialMoments (p : ℝ) :
    6*(1/21+20*p/63)=5*(1/7+8*p/21)-3/7 := by ring

noncomputable def angD (h v y : ℝ) := v*y+(h-v)*(1-y)/2
noncomputable def angF (h v u y : ℝ) := u*y^2+(2*v-3*u)*y*(1-y)+(2*h-4*v+3*u)*(1-y)^2/8
noncomputable def weight (h v u p y : ℝ) :=
  5/2*(p*(h-2*angD h v y+angF h v u y/2)+3*(1-p)*angF h v u y)
noncomputable def pTwo (y : ℝ) := (3*y-1)/2

theorem referenceFlat (p y : ℝ) : weight 1 (1/3) (2/15) p y=1 := by
  unfold weight angD angF
  ring

theorem tilted (p y : ℝ) : weight 1 (1/10) 0 p y=1+(2*p-1)*pTwo y := by
  unfold weight angD angF pTwo
  ring

theorem crossed (p y : ℝ) :
    weight 0 (1/14) (2/49) p y=15/49*(1-2*p)*pTwo y := by
  unfold weight angD angF pTwo
  ring

theorem crossCheck (p y : ℝ) :
    49*weight 0 (1/14) (2/49) p y =
      15*(weight 1 (1/3) (2/15) p y-weight 1 (1/10) 0 p y) := by
  rw [referenceFlat, tilted, crossed]
  ring

theorem signMargin (a b d : ℝ) (ha : 0 < a) (hb : b ≤ 4*a/9)
    (hd : 4 ≤ d) : -a*d+3*b < 0 := by
  linarith [mul_le_mul_of_nonneg_left hd ha.le]

theorem signedResponse (p k : ℝ) (hk : k < 0) :
    0 < (1-2*p)*k ↔ 1/2 < p := by
  constructor
  · intro h
    by_contra h'
    have h1 : 0 ≤ 1-2*p := by linarith
    linarith [mul_nonpos_of_nonneg_of_nonpos h1 hk.le]
  · intro h
    exact mul_pos_of_neg_of_neg (by linarith) hk

theorem recoverFraction (p k a : ℝ) (hk : k ≠ 0) :
    (4*(2*p*k+a/4)-(2*p*k+a))/(6*k)=p := by
  field_simp
  ring

theorem errorBudget (p f e : ℝ) (hp : 0 ≤ p) (hp1 : p ≤ 1)
    (hf : f ≤ e) (he : 0 ≤ e) : 4*e+e+6*p*f ≤ 11*e := by
  linarith [mul_le_mul_of_nonneg_left hf hp, mul_le_mul_of_nonneg_right hp1 he]

theorem vectorImpostor (y : ℝ) :
    5*(angD 1 (1/10) y-angF 1 (1/10) 0 y)=weight 1 (1/10) 0 (1/4) y := by
  unfold weight angD angF
  ring

theorem axialDeficit (t v s : ℝ) (h : t+v+s=1) :
    t-4*v+6*s=6-5*(t+v/4)-35*v/4 := by linarith

theorem noVector (t v s : ℝ) (h : t+v+s=1)
    (h2 : t-4*v+6*s=6-5*(t+v/4)) : v=0 := by linarith

theorem nineReadings (a b : ℝ) :
    5*(a/3^2+b/3^4)-128*(a/6^2+b/6^4)+243*(a/9^2+b/9^4)=0 := by ring

noncomputable def arrival (k a b c l : ℝ) := k+a/l^2+b/l^3+c/l^4

theorem fourDistances (k a b c : ℝ) :
    (-3*arrival k a b c 3+16*arrival k a b c 4-36*arrival k a b c 6+
      48*arrival k a b c 12)/25=k := by
  unfold arrival
  ring

theorem vectorRecovered (p k t v h : ℝ) (hk : k ≠ 0)
    (hp : p=t+v/4) (hh : h=k*(5/2)*t) : 4*(p-2*h/(5*k))=v := by
  rw [hh,hp]
  field_simp
  ring

theorem axialResidual (k t v : ℝ) :
    k*(5/2)*t-(5/2)*k*(t+v/4)= -5*k*v/8 := by ring

theorem responseInjective (t v s t' v' s' : ℝ)
    (h : t+v+s=1) (h' : t'+v'+s'=1)
    (hp : t+v/4=t'+v'/4) (ha : 5/2*t=5/2*t') :
    t=t' ∧ v=v' ∧ s=s' := by
  constructor
  · linarith
  · constructor <;> linarith

end MaterialSignal

#print axioms MaterialSignal.launchConstraint
#print axioms MaterialSignal.dominantFlux
#print axioms MaterialSignal.simultaneousFlip
#print axioms MaterialSignal.blindSign
#print axioms MaterialSignal.damping
#print axioms MaterialSignal.meanFree
#print axioms MaterialSignal.switchPositive
#print axioms MaterialSignal.totalCharge
#print axioms MaterialSignal.storedFloor
#print axioms MaterialSignal.tailSign
#print axioms MaterialSignal.copyEnergy
#print axioms MaterialSignal.commonVariance
#print axioms MaterialSignal.floorVariance
#print axioms MaterialSignal.weakGate
#print axioms MaterialSignal.quarticElimination
#print axioms MaterialSignal.mixedElimination
#print axioms MaterialSignal.boostWeight
#print axioms MaterialSignal.scalarTrace
#print axioms MaterialSignal.axialMoments
#print axioms MaterialSignal.referenceFlat
#print axioms MaterialSignal.tilted
#print axioms MaterialSignal.crossed
#print axioms MaterialSignal.crossCheck
#print axioms MaterialSignal.signMargin
#print axioms MaterialSignal.signedResponse
#print axioms MaterialSignal.recoverFraction
#print axioms MaterialSignal.errorBudget
#print axioms MaterialSignal.vectorImpostor
#print axioms MaterialSignal.axialDeficit
#print axioms MaterialSignal.noVector
#print axioms MaterialSignal.nineReadings
#print axioms MaterialSignal.fourDistances
#print axioms MaterialSignal.vectorRecovered
#print axioms MaterialSignal.axialResidual
#print axioms MaterialSignal.responseInjective
