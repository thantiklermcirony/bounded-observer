import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum

import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.MeasureTheory.Integral.Bochner.Basic

namespace Relay
open MeasureTheory

def weight (r v s : ℝ) : ℝ := s*(1-s)*(r+v*s)
def slope (r v t : ℝ) : ℝ := r+2*(v-r)*t-3*v*t^2

theorem tangentIdentity (r v s t : ℝ) :
    weight r v t+slope r v t*(s-t)-weight r v s =
    (s-t)^2*(r-v+v*(s+2*t)) := by
  unfold weight slope
  ring

theorem tangentBound (r v s t : ℝ) (hl : -r/2 ≤ v) (hu : v ≤ r)
    (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    weight r v s ≤ weight r v t+slope r v t*(s-t) := by
  apply sub_nonneg.mp
  rw [tangentIdentity]
  apply mul_nonneg (sq_nonneg _)
  rcases le_total 0 v with h|h
  · nlinarith [mul_nonneg h (show 0 ≤ s+2*t by linarith)]
  · nlinarith [mul_nonneg_of_nonpos_of_nonpos h (show s+2*t-3 ≤ 0 by linarith)]

theorem opticalBound {ι : Type*} (I : Finset ι) (f s : ι → ℝ) (r v t D : ℝ)
    (hl : -r/2 ≤ v) (hu : v ≤ r) (ht0 : 0 ≤ t) (ht1 : t ≤ 1)
    (hf : ∀ i ∈ I, 0 ≤ f i) (hs : ∀ i ∈ I, 0 ≤ s i ∧ s i ≤ 1)
    (hm : ∑ i ∈ I, f i * (s i - t) = 0)
    (hd : D = (∑ i ∈ I, f i) * (1-t)) :
    2*(∑ i ∈ I, f i * weight r v (s i)) ≤ 2*D*t*(r+v*t) := by
  have h : (∑ i ∈ I, f i * weight r v (s i)) ≤
      ∑ i ∈ I, (f i * weight r v t+slope r v t*(f i*(s i-t))) := by
    apply Finset.sum_le_sum
    intro i hi
    have e := mul_le_mul_of_nonneg_left (tangentBound r v (s i) t hl hu
      (hs i hi).1 (hs i hi).2 ht0 ht1) (hf i hi)
    linarith
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, hm, mul_zero, add_zero,
      ← Finset.sum_mul] at h
  rw [hd]
  apply le_trans (mul_le_mul_of_nonneg_left h (by norm_num : (0:ℝ) ≤ 2))
  unfold weight
  exact le_of_eq (by ring)

theorem varianceCost (r s t : ℝ) :
    weight r 0 t + slope r 0 t*(s-t) - weight r 0 s = r*(s-t)^2 := by
  rw [tangentIdentity]
  ring

theorem endpointGap (r D B : ℝ) (hb : 0 < B) :
    (r^2-(r-D)^2-2*D*r*(1-D/B))*B=D^2*(2*r-B) := by
  field_simp
  ring

theorem thresholdIff (r D B : ℝ) (hb : 0 < B) (hd : 0 < D) :
    2*D*r*(1-D/B) ≤ r^2-(r-D)^2 ↔ B ≤ 2*r := by
  rw [← sub_nonneg, ← mul_nonneg_iff_of_pos_right hb, endpointGap r D B hb,
      mul_nonneg_iff_of_pos_left (show 0 < D^2 by positivity), sub_nonneg]

theorem survival (r l D B : ℝ) (hl : 0 < l) 
    (h : 2*l*r ≥ r-D) (hs : l*B < r-D) : B < 2*r := by
  by_contra! hc
  nlinarith [mul_le_mul_of_nonneg_left hc hl.le]

theorem thinPulse (r v t B : ℝ) :
    2*B*weight r v t=2*((1-t)*B)*t*(r+v*t) := by
  unfold weight
  ring

theorem doublet (x y a b : ℝ) :
    x*b+y*a+(-y)*a+x*(-b)=0 ∧
    x*a-y*b+(-y)*(-b)-x*a=0 := by constructor <;> ring

theorem crossSkew (x y z a b c : ℝ) :
    x*(y*c-z*b)+y*(z*a-x*c)+z*(x*b-y*a)=0 ∧
    a*(y*c-z*b)+b*(z*a-x*c)+c*(x*b-y*a)=0 := by
  constructor <;> ring

theorem rescaling (r ru rv ruv chi u v uv force : ℝ)
    (he : r*uv+ru*v+rv*u=force) :
    ruv*chi+ru*v+rv*u+r*uv=ruv*chi+force := by linarith

theorem mixedCancel (a b D m : ℝ) :
    (2*a*b-D)+(D-m^2/4)=2*a*b-m^2/4 := by ring

theorem recordScale (a b l j m : ℝ) :
    2*(a*l)*(b*j)-(2*a*b-m^2/4)*l*j=m^2*l*j/4 := by ring

theorem recordInvariant (a b l j m : ℝ) (hm : 0 < m) (hl : 0 < l) (hj : 0 < j) :
    m^2*(a*l)*(b*j)/(2*(a*l)*(b*j)-(2*a*b-m^2/4)*l*j)=4*a*b := by
  rw [recordScale]
  field_simp


theorem spaceTime (a b : ℝ) : (a+b)^2-(b-a)^2=4*a*b := by ring

theorem boost (a b x : ℝ) (hx : 0 < x) :
    (a*x+b/x)^2-(b/x-a*x)^2=4*a*b := by
  rw [spaceTime]
  field_simp

theorem gainCancel (x y r c p q s t : ℝ) (hg : p*q=s*t)
    (hp : 0 < p*q) :
    (p*x)*(q*y)/(2*(p*x)*(q*y)-(s*r)*(t*c))=x*y/(2*x*y-r*c) := by
  have h1 : (p*x)*(q*y)=p*q*(x*y) := by ring
  have h2 : 2*(p*x)*(q*y)-(s*r)*(t*c)=p*q*(2*x*y-r*c) := by
    linear_combination r*c*hg
  rw [h1,h2,mul_div_mul_left _ _ hp.ne']

theorem crossRead (x y v a d : ℝ)
    (h : v=x^2+x*y+d-2*a) :
    -x^2/4-d/8-(2*x*y-a)/8+a/8+x*(x+y)/8= -v/8 := by linarith

theorem momentGap (s t : ℝ) : s*(1-s)-t*(1-t)=(s-t)*(1-s-t) := by ring

theorem pulseBudget (x y b c e : ℝ)
    (hb : 0 ≤ b) (hc : 0 ≤ c) (he : e < 1) (ht : 0 ≤ x+y)
    (h : x ≤ b+e*y) (g : y ≤ c+e*x) :
    4*(1-e)^2*(x*y) ≤ 2*(b^2+c^2) := by
  have hs : (1-e)*(x+y) ≤ b+c := by linarith
  have hx : 0 ≤ (1-e)*(x+y) := mul_nonneg (by linarith) ht
  nlinarith [sq_nonneg ((1-e)*(x-y)),sq_nonneg (b-c),
      mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ b+c+(1-e)*(x+y) by linarith)]


/-- The measure is the positive focusing measure on the normalized affine interval.
The upper comparison of relative entropy with the weighted focusing integral is input. -/
theorem measureBound (μ : Measure ℝ) [IsFiniteMeasure μ] (r v t D S : ℝ)
    (hl : -r/2 ≤ v) (hu : v ≤ r) (ht0 : 0 ≤ t) (ht1 : t ≤ 1)
    (hs : ∀ᵐ s ∂μ, 0 ≤ s ∧ s ≤ 1)
    (hi : Integrable (fun s => s - t) μ)
    (hw : Integrable (weight r v) μ)
    (hmean : ∫ s, (s - t) ∂μ = 0)
    (hd : D = μ.real Set.univ * (1-t))
    (hS : S ≤ 2 * ∫ s, weight r v s ∂μ) :
    S ≤ 2*D*t*(r+v*t) := by
  have hmaj : ∀ᵐ s ∂μ, weight r v s ≤ weight r v t + slope r v t * (s-t) := by
    exact hs.mono fun s h => tangentBound r v s t hl hu h.1 h.2 ht0 ht1
  have hm := hi.const_mul (slope r v t)
  have hc : Integrable (fun _ : ℝ => weight r v t) μ := integrable_const _
  have H := integral_mono_ae hw (hc.add hm) hmaj
  change (∫ s, weight r v s ∂μ) ≤
    ∫ s, (weight r v t + slope r v t * (s-t)) ∂μ at H
  rw [integral_add hc hm, integral_const_mul, hmean, mul_zero, add_zero,
      integral_const, smul_eq_mul] at H
  refine hS.trans ((mul_le_mul_of_nonneg_left H (by norm_num : (0:ℝ) ≤ 2)).trans ?_)
  rw [hd]
  unfold weight
  exact le_of_eq (by ring)

theorem noOverrun (r B D S : ℝ) (hB : 0 < B) (hD : 0 < D)
    (h : B ≤ 2*r) (hS : S ≤ 2*D*r*(1-D/B)) :
    S ≤ r^2-(r-D)^2 := hS.trans ((thresholdIff r D B hB hD).mpr h)

theorem oppositeSignals (s t r a : ℝ) (h : s = -t) :
    s^2+r^2+a^2=t^2+r^2+a^2 := by rw [h]; ring

theorem relayAngle (a b c d f x : ℝ) (hx : x ≠ 0)
    (h : a*c-b*d=f*x) : a*c/x-b*d/x=f := by
  rw [← sub_div,h]
  field_simp

theorem propagatedCost (F G I J t e : ℝ)
    (he : e < 1)
    (hF : 0 ≤ F) (hG : 0 ≤ G) (hI : 0 ≤ I) (hJ : 0 ≤ J)
    (a : F ≤ I+e*G) (b : G ≤ J+e*F)
    (hE : I^2+J^2 ≤ t) : 2*(1-e)^2*(F*G) ≤ t := by
  have d := pulseBudget F G I J e hI hJ he (add_nonneg hF hG) a b
  linarith


/-- Continuous quarter comparison from measured moments and a supplied
relative-entropy versus focusing bound. The measure need not have a density. -/
theorem quarterFromMoments (μ : Measure ℝ) [IsFiniteMeasure μ]
    (r D S : ℝ) (hr : 0 < r) (hd : 0 < D)
    (hdb : D ≤ μ.real Set.univ) (hbr : μ.real Set.univ ≤ 2*r)
    (hs : ∀ᵐ s ∂μ, 0 ≤ s ∧ s ≤ 1)
    (hi : Integrable (fun s : ℝ => s) μ)
    (hm : ∫ s, s ∂μ = μ.real Set.univ - D)
    (hw : Integrable (weight r 0) μ)
    (hS : S ≤ 2 * ∫ s, weight r 0 s ∂μ) :
    S ≤ r^2-(r-D)^2 := by
  let B := μ.real Set.univ
  have hb : 0 < B := hd.trans_le hdb
  let t := 1-D/B
  have h0 : 0 ≤ t := sub_nonneg.mpr ((div_le_one hb).mpr hdb)
  have h1 : t ≤ 1 := sub_le_self _ (div_nonneg hd.le hb.le)
  have hconst : Integrable (fun _ : ℝ => t) μ := integrable_const _
  have hmean : (∫ s : ℝ, (s - t) ∂μ) = 0 := by
    rw [integral_sub hi hconst, hm, integral_const, smul_eq_mul]
    change B - D - B * t = 0
    dsimp [t]
    field_simp
    ring
  have heq : D = B * (1-t) := by
    dsimp [t]
    rw [sub_sub_cancel]
    field_simp
  have h := measureBound μ r 0 t D S (by linarith) hr.le h0 h1 hs
    (hi.sub hconst) hw hmean heq hS
  apply noOverrun r B D S hb hd hbr
  change S ≤ 2*D*r*t
  linarith

end Relay

#print axioms Relay.tangentIdentity
#print axioms Relay.tangentBound
#print axioms Relay.opticalBound
#print axioms Relay.varianceCost
#print axioms Relay.endpointGap
#print axioms Relay.thresholdIff
#print axioms Relay.survival
#print axioms Relay.thinPulse
#print axioms Relay.doublet
#print axioms Relay.crossSkew
#print axioms Relay.rescaling
#print axioms Relay.mixedCancel
#print axioms Relay.recordScale
#print axioms Relay.recordInvariant
#print axioms Relay.spaceTime
#print axioms Relay.boost
#print axioms Relay.gainCancel
#print axioms Relay.crossRead
#print axioms Relay.momentGap
#print axioms Relay.pulseBudget
#print axioms Relay.measureBound
#print axioms Relay.noOverrun
#print axioms Relay.oppositeSignals
#print axioms Relay.relayAngle
#print axioms Relay.propagatedCost
#print axioms Relay.quarterFromMoments
