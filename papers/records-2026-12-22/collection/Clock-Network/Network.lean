import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

namespace Network

/- Scalar obligations for the finite-clock estimates in Clock.md. -/
theorem phaseWidth (p r c w : ℝ) (hr : 8*r ≤ p^2*(1-c)) (hc : 1-c ≤ w^2/2) :
    16*r ≤ (p*w)^2 := by
  nlinarith [mul_le_mul_of_nonneg_left hc (sq_nonneg p)]

theorem interactionFloor (y u : ℝ) : y^2-2*u*y ≥ y^2/2-2*u^2 := by
  nlinarith [sq_nonneg (y-2*u)]

theorem finiteBand (p r u : ℝ) (hp : 0 < p) (hr : 0 < r) (hu : 0 ≤ u) :
    r * (p/(p*r*1000000*(1+u)+1)) < 1/(1000000*(1+u)) := by
  rw [← mul_div_assoc, div_lt_div_iff₀ (by positivity) (by positivity)]
  linarith

theorem lossBound (loss h start residual y e : ℝ)
    (hh : h ≥ (1/15-e)/2) (he : e ≤ 1/1000000)
    (h0 : start ≤ 1/1000000) (hy : h=y^2)
    (u : ℝ) (hu : u^2 ≤ 1/1000000)
    (hi : residual ≥ -2*u*y-1/1000000)
    (conservation : loss=h+residual-start) : loss > 16/1000 := by
  nlinarith [interactionFloor y u]

theorem powerTails (a b u : ℝ) (ha : 0 ≤ u*a) (hb : 0 ≤ u*b)
    (hx : u*a ≤ 1/1000000) (hy : u*b ≤ 1/1000000) :
    (u*(a+b))^2 ≤ 1/1000000 := by
  have h : 0 ≤ u*(a+b) := by linarith
  have h' : u*(a+b) ≤ 2/1000000 := by linarith
  nlinarith [mul_nonneg h (sub_nonneg.mpr h')]

/- Shared clock, local obstruction, and two-exposure witness. -/
theorem clockEntry {F : Type} [Field F] (a b z : F)
    (h : -(a-b)^2*z=0) : (a-b)*z=0 := by
  rcases mul_eq_zero.mp h with h1|h2
  · have h3 : (a-b)^2=0 := neg_eq_zero.mp h1
    rw [sq] at h3
    rcases mul_eq_zero.mp h3 with h4|h4 <;> rw [h4, zero_mul]
  · rw [h2, mul_zero]

theorem signReflection (x : ℝ) (h : x = -x) : x=0 := by linarith

theorem commonPhase (x y a b : ℝ) : (x+a + y+b)-(x+b+y+a)=0 := by ring

theorem doubleExposure (r s : ℝ) :
    (3-2-2*r*s-2*r*s)/108=((1-4*r*s)/18)/6 := by ring

theorem successRate (q : ℝ) (h : q ≤ -52788/1000000) :
    q/6 ≤ -8798/1000000 := by linarith

/- Direct parity and tolerances. -/
theorem independentMask (x y t z : ℝ) : ((x*y-t*z)+(x*y+t*z))/2=x*y := by ring

theorem productStep (x y a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : 1-a ≤ x) (hy : 1-b ≤ y) (hx0 : 0 ≤ x) (hb1 : b ≤ 1) :
    1-(a+b) ≤ x*y := by
  have ht := mul_le_mul_of_nonneg_left hy hx0
  have hu := mul_le_mul_of_nonneg_right hx (sub_nonneg.mpr hb1)
  nlinarith [mul_nonneg ha hb]

theorem maskBudget (eta c : ℝ) (he : 4/5 < eta) (hc : 31/32 ≤ c) :
    31/40 < eta*c := by
  nlinarith [mul_nonneg (show 0 ≤ eta by linarith) (show 0 ≤ c-31/32 by linarith)]

theorem parallelAlternative (eta q e : ℝ) (he : 31/40 ≤ eta)
    (hq : q ≤ -52788/1000000) (hes : e ≤ 1/1000000) :
    510226/1000000 < 1/2-eta*q/4-e := by
  nlinarith [mul_nonneg (show 0 ≤ eta by linarith)
    (show 0 ≤ -52788/1000000-q by linarith)]

theorem parallelNull (eta q e : ℝ) (he : 0 ≤ eta) (hq : 0 ≤ q)
    (hes : e ≤ 1/1000000) : 1/2-eta*q/4+e ≤ 500001/1000000 := by
  nlinarith [mul_nonneg he hq]

/- Passive supplies, angular response, unobserved path time. -/
theorem passiveNegative (e a b : ℝ) (he : 0 < e) (h : e ≤ 1/2)
    (ha : a ≤ -2737/1000) (hb : b ≤ 710/1000) :
    2*e/33*((1-e)*a+e*b)<0 := by
  have hh : (1-e)*a+e*b<0 := by
    nlinarith [mul_le_mul_of_nonneg_left ha (show 0 ≤ 1-e by linarith),
      mul_le_mul_of_nonneg_left hb he.le]
  exact mul_neg_of_pos_of_neg (by positivity) hh

theorem totalCap (a b : ℝ) (h : a*b=0) : a=0 ∨ b=0 := mul_eq_zero.mp h

theorem gateConjugation {G : Type} [Group G] (u v : G) :
    (u*v)⁻¹*u*v=1 := by
  rw [mul_assoc, inv_mul_cancel]

theorem endpointNormalization (n : ℝ) (h : 0 < n) :
    (n-2)/(n+1)+2*(3/(2*(n+1)))=1 := by
  field_simp
  ring

theorem meanCompletion : (1 : ℝ)-25/(2*64)=103/128 := by norm_num

theorem unknownTime (w : ℝ)
    (h : 103/128-w ≤ (2*63*64^2 : ℝ)/(12*10000000)) : 4/5 < w := by linarith

theorem fairMixture (p w : ℝ) :
    (1-w)/2+w*p=1/2+w*(p-1/2) := by ring

theorem stationaryExcess (w p : ℝ) (hw : 4/5 ≤ w) (hp : 513/1000 < p) :
    5104/10000 < 1/2+w*(p-1/2) := by
  nlinarith [mul_nonneg (show 0 ≤ w-4/5 by linarith)
    (show 0 ≤ p-1/2 by linarith)]

theorem witnessThroughTime (w p : ℝ) (hw : 0 ≤ w) (hp : p ≤ 1/2) :
    1/2+w*(p-1/2) ≤ 1/2 := by
  nlinarith [mul_nonpos_of_nonneg_of_nonpos hw (sub_nonpos.mpr hp)]

theorem angularThroughTime (x y z w : ℝ) :
    5*(w*x)+128*(w*y)+243*(w*z) = w*(5*x+128*y+243*z) := by ring

/- Silence.md. Interpolation is a premise in the first two lemmas. -/
theorem spectralTail (c x e r t u v : ℝ)
    (ht : 0 ≤ t) (h0 : 0 ≤ x) (hc : c ≤ v+2*x)
    (hu : u ≤ e+2*x) (hv : v ≤ t*u+r) :
    (max (c-t*e-r) 0/(2+2*t))^2 ≤ x^2 := by
  have hb : max (c-t*e-r) 0/(2+2*t) ≤ x := by
    rw [div_le_iff₀ (by linarith : 0 < 2+2*t)]
    apply max_le
    · nlinarith [mul_le_mul_of_nonneg_left hu ht]
    · exact mul_nonneg h0 (by linarith)
  exact pow_le_pow_left₀ (by positivity) hb 2

theorem fifteenTimes (u : ℝ)
    (h : 3/5 ≤ 26102926097*u + 118317667/523908000) :
    14333/1000000000000000 < u := by linarith

theorem monicEndpoint (x : ℝ) :
    x*(x-1)*(x+1) = (x^2-1)*(2*x)/2 := by ring

theorem frequencyPower (r t : ℝ) :
    (1-5*r^2/4+5*r^3/8-r^5/32) - (1-5*t^2/4+5*t^3/8-t^5/32)
      = (t-r)*(40*(t+r)-20*(t^2+t*r+r^2)+t^4+t^3*r+t^2*r^2+t*r^3+r^4)/32 := by ring

theorem ballEdge (x : ℝ) :
    1-5*x^2/4+5*x^3/8-x^5/32=(2-x)^3*(x^2+6*x+4)/32 := by ring

theorem shiftedMean (v a b c : ℝ) (hb : b≠0) (h : a=5*b*c/2) (h' : v=1/(5*b)) :
    a*v=c/2 := by
  rw [h,h']
  field_simp

theorem truncatedCrossings (t₀ t₁ t₂ a b : ℝ)
    (h₁ : a ≤ t₁-t₀) (h₂ : b ≤ t₂-t₁) : a+b ≤ t₂-t₀ := by linarith

theorem energySubadditive (x y a b c : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h1 : c ≤ a) (h2 : c ≤ b) : (x+y)*c ≤ x*a+y*b := by
  rw [add_mul]
  exact add_le_add (mul_le_mul_of_nonneg_left h1 hx) (mul_le_mul_of_nonneg_left h2 hy)

end Network

#print axioms Network.phaseWidth
#print axioms Network.interactionFloor
#print axioms Network.finiteBand
#print axioms Network.lossBound
#print axioms Network.powerTails
#print axioms Network.clockEntry
#print axioms Network.signReflection
#print axioms Network.commonPhase
#print axioms Network.doubleExposure
#print axioms Network.successRate
#print axioms Network.independentMask
#print axioms Network.productStep
#print axioms Network.maskBudget
#print axioms Network.parallelAlternative
#print axioms Network.parallelNull
#print axioms Network.passiveNegative
#print axioms Network.totalCap
#print axioms Network.gateConjugation
#print axioms Network.endpointNormalization
#print axioms Network.meanCompletion
#print axioms Network.unknownTime
#print axioms Network.fairMixture
#print axioms Network.stationaryExcess
#print axioms Network.witnessThroughTime
#print axioms Network.angularThroughTime
#print axioms Network.spectralTail
#print axioms Network.fifteenTimes
#print axioms Network.monicEndpoint
#print axioms Network.frequencyPower
#print axioms Network.ballEdge
#print axioms Network.shiftedMean
#print axioms Network.truncatedCrossings
#print axioms Network.energySubadditive
