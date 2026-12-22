import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

namespace ReturnLaw

/- Algebra for the reciprocal trajectories and the integrated radial estimate.
   p denotes pi only in the cost identities. The transport and integral
   hypotheses are supplied by the paper. -/
theorem reciprocal (x y : ℝ) :
    ((x+y)/2)^2 - ((x-y)/2)^2 = x*y := by ring

theorem defect (x y u v : ℝ) (h : x*u+y*v = 1) :
    (x-u)^2 + (y-v)^2 = x^2+y^2+(u^2+v^2)-2 := by
  linear_combination -2*h

theorem sensitivity (x y : ℝ) :
    ((x+y)/2)^2 + ((x-y)/2)^2 = (x^2+y^2)/2 := by ring

theorem localBudget (r f w u : ℝ) (hf : f^2+w^2 = 1)
    (hu : r^2+u^2 ≤ 1) : f*r+w*u ≤ 1 := by
  nlinarith [sq_nonneg (f-r), sq_nonneg (w-u)]

theorem integratedBudget (a b c x y z m : ℝ) (hm : 0 ≤ m)
    (hx : x ≤ y) (hz : m*y+a+b ≤ z) (ha : c ≤ a) (hb : c ≤ b) :
    m*x + 2*c ≤ z := by
  linarith [mul_le_mul_of_nonneg_left hx hm]

theorem radialPrice (p θ m n : ℝ) :
    m*θ + 2*(p/2*(m-n)) = (p+θ)*m - p*n := by ring

theorem sharpGap (p θ m n : ℝ) (h : m^2-n^2=1) :
    ((p+θ)*m-p*n)^2 - θ*(2*p+θ) = ((p+θ)*n-p*m)^2 := by
  linear_combination (θ*(2*p+θ))*h

theorem turnBound (p θ m n l : ℝ) (h : m^2-n^2=1)
    (hp : 0 ≤ p) (hθ : 0 ≤ θ) (hn : 0 ≤ n) (hm : n ≤ m)
    (hl : (p+θ)*m-p*n ≤ l) : θ*(2*p+θ) ≤ l^2 := by
  have ha : 0 ≤ (p+θ)*m-p*n := by
    nlinarith [mul_nonneg hp (sub_nonneg.mpr hm), mul_nonneg hθ (hn.trans hm)]
  have hb := mul_le_mul hl hl ha (ha.trans hl)
  nlinarith [sharpGap p θ m n h, sq_nonneg ((p+θ)*n-p*m)]

theorem equalityCondition (p θ m n : ℝ) (h : m^2-n^2=1)
    (he : ((p+θ)*m-p*n)^2 = θ*(2*p+θ)) :
    (p+θ)*n = p*m := by
  have hx := sharpGap p θ m n h
  rw [he, sub_self] at hx
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp hx.symm)

theorem quarterTurn (p l S : ℝ) (hl : 0 ≤ l) (hs : 2*l ≤ S)
    (ht : (p/2)*(2*p+p/2) ≤ l^2) : 5*p^2 ≤ S^2 := by
  nlinarith [mul_self_le_mul_self (show 0 ≤ 2*l by linarith) hs]

theorem integratedQuarterTurn (p m n l S length up down : ℝ)
    (hp : 0 ≤ p) (hn : 0 ≤ n) (hm : n ≤ m) (h : m^2-n^2=1)
    (arc : p/2 ≤ length) (cost : m*length+up+down ≤ l)
    (rise : p/2*(m-n) ≤ up) (fall : p/2*(m-n) ≤ down)
    (hl : 0 ≤ l) (hs : 2*l ≤ S) : 5*p^2 ≤ S^2 := by
  have hh := integratedBudget _ _ _ _ _ _ _ (hn.trans hm) arc cost rise fall
  rw [radialPrice] at hh
  exact quarterTurn p l S hl hs
    (turnBound p (p/2) m n l h hp (by linarith) hn hm hh)

theorem flatShortfall (p : ℝ) (hp : 0 < p) : (2*p)^2 < 5*p^2 := by
  nlinarith [mul_pos hp hp]

theorem cappedPrice (p θ m n : ℝ) (hn : n ≠ 0) (h : m^2-n^2=1) :
    p/n + m*(θ-p*(m/n-1)) = (p+θ)*m-p*n := by
  field_simp
  linear_combination -p*h

theorem capFour (p : ℝ) :
    2*((p+p/2)*(5/3)-p*(4/3)) = 7*p/3 := by ring

theorem pairedDefect (a b : ℝ) :
    (1+(a-b)^2/2)+(1+(a+b)^2/2)-2 = a^2+b^2 := by ring

theorem bothGains (a b : ℝ) (h : (1+(a-b)^2/2)+(1+(a+b)^2/2) ≤ 2) :
    a = 0 ∧ b = 0 := by
  have hh := pairedDefect a b
  constructor
  · apply sq_eq_zero_iff.mp
    nlinarith [sq_nonneg b]
  · apply sq_eq_zero_iff.mp
    nlinarith [sq_nonneg a]

theorem oneSidedFailure (a : ℝ) :
    (1+(a-a)^2/2 = 1) ∧ (1+(a+a)^2/2 = 1+2*a^2) := by
  constructor <;> ring

theorem clockCost (L q S k c d w : ℝ)
    (hL : q*S ≤ L) (h : L ≤ q*S+2*c*w) (hw : w^2 ≤ k*S*d) :
    (L-q*S)^2 ≤ 4*k*c^2*S*d := by
  have h1 : 0 ≤ L-q*S := by linarith
  have h2 : L-q*S ≤ 2*c*w := by linarith
  have h3 := mul_self_le_mul_self h1 h2
  nlinarith [mul_le_mul_of_nonneg_left hw (sq_nonneg (2*c))]

theorem homogeneousClock (S k c a q : ℝ) (hk : k ≠ 0) :
    ((q+c*a)*S-q*S)^2 = 4*k*c^2*S*(a^2*S/(4*k)) := by
  field_simp
  ring

theorem uniformMinimum (u v x y : ℝ) :
    (u+v)*(u*x^2+v*y^2)-(u*x+v*y)^2 = u*v*(x-y)^2 := by ring

theorem freeFallCost (S : ℝ) : 2*(S/4)-S/2 = 0 := by ring

/- Shear write, flux, and finite late reading. -/
theorem momentumRecovery (u v l : ℝ) :
    (u+l*(v+l*u))-l*(v+l*u) = u := by ring

theorem shearVelocity (p P l : ℝ) :
    P-l*(p-l*P) = (1+l^2)*P-l*p := by ring

theorem positiveFlux (p P l x y : ℝ) :
    (p-l*P)^2+P^2+x^2+(y+l*x)^2-2*(p*x+P*y) =
    ((p-l*P)-x)^2+(P-y-l*x)^2 := by ring

theorem shearSpeed (a b : ℝ) : 2*a*b ≤ a^2+b^2 := by
  nlinarith [sq_nonneg (a-b)]

theorem energyDerivative (z v h dh : ℝ) :
    (v-h*z)^2/2 = v^2/2 + (dh+h^2)*z^2/2 - (dh*z^2+2*h*z*v)/2 := by ring

theorem signedRead (q p P I h d : ℝ) (hd : d ≠ 0) :
    (1+h/d)*(q+h*P-I*p)-(h/d)*(q+(h+d)*P-I*p) = q-I*p := by
  field_simp
  ring

theorem slippedRead (q p P I h a b : ℝ) :
    2*(q+(h+a)*P-I*p)-(q+(2*h+b)*P-I*p) =
    q-I*p+(2*a-b)*P := by ring

theorem slipBudget (a b e : ℝ) (ha : -e ≤ a) (hb : a ≤ e)
    (hc : -e ≤ b) (hd : b ≤ e) : -3*e ≤ 2*a-b ∧ 2*a-b ≤ 3*e := by
  constructor <;> linarith

theorem tentArea (r l : ℝ) :
    (r*l-r+1)+(r^2-r*l-r) = (r-1)^2 := by ring

theorem signalCap (x y b : ℝ) (hb : 0 < b) (h : x^2 ≤ y^2) :
    x^2/(b+x^2) ≤ y^2/(b+y^2) := by
  apply (div_le_div_iff₀ (by nlinarith [sq_nonneg x]) (by nlinarith [sq_nonneg y])).mpr
  nlinarith [mul_le_mul_of_nonneg_left h hb.le]

theorem asymptoticNoise (x b : ℝ) (hb : 0 < b) : x^2/(b+x^2) < 1 := by
  apply (div_lt_iff₀ (by nlinarith [sq_nonneg x])).mpr
  linarith

theorem probeCost (p t : ℝ) :
    ((p-t)^2+(p+t)^2)/4-p^2/2 = t^2/2 := by ring

/- Nonlinear response to two incident waves and a finite comparison. -/
theorem balancedWaves (r l : ℝ) : ((r+l)/2)*((r-l)/2) = (r^2-l^2)/4 := by ring

theorem directionalSource (u v d : ℝ) :
    (u+v)*d*(u-v)/2 = (d*u^2-d*v^2)/2 := by ring

theorem twoWaveBound (r l : ℝ) :
    r*l/2 ≤ (r^2+l^2)/4 := by nlinarith [sq_nonneg (r-l)]

theorem commonHistory (s b : ℝ) : (1-b)*s+b*s = s := by ring

theorem responseSample (J q S k D a v : ℝ) (h : J ≤ q*S+v)
    (hl : q*S ≤ J) (hv : v^2 ≤ 4*k*D*a) :
    (J-q*S)^2 ≤ 4*k*D*a := by
  have h₁ : 0 ≤ J-q*S := by linarith
  have h₂ : J-q*S ≤ v := by linarith
  nlinarith [mul_self_le_mul_self h₁ h₂]

theorem twoLaws (x y z e : ℝ) (he : 16487/10000 < e)
    (hx : (e-3/2)/2 ≤ 1/2-x) (hy : y ≤ x+3/100) (hz : 1/2-3/100 ≤ z) :
    y < 463/1000 ∧ 463/1000 < z := by
  constructor <;> linarith

theorem stableRead (mean sd : ℝ) (hm : 763/100-129/1000 ≤ mean)
    (hs : sd ≤ 1104/1000+129/1000) : (608/100)*sd < mean := by linarith

end ReturnLaw

#print axioms ReturnLaw.reciprocal
#print axioms ReturnLaw.defect
#print axioms ReturnLaw.sensitivity
#print axioms ReturnLaw.localBudget
#print axioms ReturnLaw.integratedBudget
#print axioms ReturnLaw.radialPrice
#print axioms ReturnLaw.sharpGap
#print axioms ReturnLaw.turnBound
#print axioms ReturnLaw.equalityCondition
#print axioms ReturnLaw.quarterTurn
#print axioms ReturnLaw.integratedQuarterTurn
#print axioms ReturnLaw.flatShortfall
#print axioms ReturnLaw.cappedPrice
#print axioms ReturnLaw.capFour
#print axioms ReturnLaw.pairedDefect
#print axioms ReturnLaw.bothGains
#print axioms ReturnLaw.oneSidedFailure
#print axioms ReturnLaw.clockCost
#print axioms ReturnLaw.homogeneousClock
#print axioms ReturnLaw.uniformMinimum
#print axioms ReturnLaw.freeFallCost
#print axioms ReturnLaw.momentumRecovery
#print axioms ReturnLaw.shearVelocity
#print axioms ReturnLaw.positiveFlux
#print axioms ReturnLaw.shearSpeed
#print axioms ReturnLaw.energyDerivative
#print axioms ReturnLaw.signedRead
#print axioms ReturnLaw.slippedRead
#print axioms ReturnLaw.slipBudget
#print axioms ReturnLaw.tentArea
#print axioms ReturnLaw.signalCap
#print axioms ReturnLaw.asymptoticNoise
#print axioms ReturnLaw.probeCost
#print axioms ReturnLaw.balancedWaves
#print axioms ReturnLaw.directionalSource
#print axioms ReturnLaw.twoWaveBound
#print axioms ReturnLaw.commonHistory
#print axioms ReturnLaw.responseSample
#print axioms ReturnLaw.twoLaws
#print axioms ReturnLaw.stableRead
