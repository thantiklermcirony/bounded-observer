import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

namespace LocalClock

/- Geometric and field identities. Inputs are point values of the indicated jets. -/
theorem momentumBalance (t p q px qx u v fx gx j : ℝ)
    (hp : u + fx = t*px) (hq : v + gx = t*qx) (hj : j=fx*p+gx*q) :
    u*p+v*q+j=t*(px*p+qx*q) := by
  linear_combination p*hp + q*hq + hj

theorem areaRescale (t z v a : ℝ) (ht : t ≠ 0) :
    (v-z/(2*t))/(2*t)+a-v/(2*t)+z/(2*t^2)=a+z/(4*t^2) := by
  field_simp
  ring

theorem currentNull (j : ℝ) (h : j ≠ 0) : 2*j<0 ∨ -2*j<0 := by
  rcases lt_or_gt_of_ne h with h1|h1
  · left; linarith
  · right; linarith

theorem supportPressure (e p f : ℝ) (hp : 0 ≤ p) (hf : 0 ≤ f)
    (h : p+f ≤ e) : p^2 ≤ e^2 - f^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ e+(p+f) by linarith),
    mul_nonneg hp hf]

theorem patchSource (h hpp k g delta mu ztt zxx z : ℝ)
    (hh : ztt-zxx+mu*z=h*delta) :
    (ztt-hpp*k)-(zxx+h*(delta+g))+mu*(z-h*k)=-(hpp+mu*h)*k-h*g := by
  linear_combination hh

theorem patchPair (n q rem h : ℝ) (hn : n ≠ 0)
    (he : q = h/n^2 + rem) :
    n^3*q^2 = h^2/n + 2*n*h*rem + n^3*rem^2 := by
  rw [he]
  field_simp
  ring

/- Lower bounds for record formation. -/
theorem mismatch (x e a b c : ℝ) (h1 : a-b ≤ x) (h2 : b-c ≤ 2*e) :
    2*a-2*c ≤ 2*(x+2*e) := by linarith

theorem doublePhase (p q r : ℝ) : (-p-q+r)+(p-q-r) = -2*q := by ring

theorem witnessUpper (h u v H U V : ℝ) (a : H ≤ h) (b : U ≤ u) (c : V ≤ v) :
    (3-2*h-2*u-2*v)/18 ≤ (3-2*H-2*U-2*V)/18 := by linarith

theorem relayParity (same opposite eta : ℝ) (h : same+opposite=1) :
    same*((1-eta)/2)+opposite*((1+eta)/2) =
    1/2-eta*(same-opposite)/2 := by
  linear_combination h/2

theorem separableCeiling (q eta denom : ℝ) (hq : 0 ≤ q) (he : 0 ≤ eta) (hd : 0 < denom) :
    1/2-eta*q/denom ≤ 1/2 := by
  exact sub_le_self _ (div_nonneg (mul_nonneg he hq) hd.le)

theorem recordEight (q eta : ℝ) (hq : q ≤ -44967/1000000)
    (he : 886978/1000000 ≤ eta) : 509971/1000000 ≤ 1/2-eta*q/4 := by
  nlinarith [mul_nonneg (show 0 ≤ eta-886978/1000000 by linarith)
    (show 0 ≤ -44967/1000000-q by linarith)]

theorem recordFour (q eta l : ℝ) (hq : q ≤ -4/100) (he : 87/100 ≤ eta)
    (hl : 0 < l) (hu : l ≤ 11381/10000) :
    51528/100000 ≤ 1/2-eta*q/(2*l) := by
  have ht : eta*q/(2*l) ≤ -1528/100000 := by
    rw [div_le_iff₀ (by linarith : 0 < 2*l)]
    nlinarith [mul_nonneg (show 0 ≤ eta-87/100 by linarith)
      (show 0 ≤ -4/100-q by linarith)]
  linarith

theorem signMask (a b s : ℝ) :
    ((a*s+b)-(-a*s+b))/2=a*s := by ring

theorem sampleExponent : (5 : ℝ) < 2*48000*(75/10000)^2 := by norm_num

/- Angular responses. No special functions are needed after the integration. -/
theorem secondTensor (t v s : ℝ) (h : t+v+s=1) :
    11/21-(11*t/21+5*v/21+s/7)=2*v/7+8*s/21 := by
  linear_combination -11*h/21

theorem tensorStability (t v s e : ℝ) (h : t+v+s=1) (hs : 0 ≤ s)
    (he : 11/21-(11*t/21+5*v/21+s/7) ≤ e) : 1-t ≤ 7*e/2 := by linarith

theorem momentInverse (t v s a b : ℝ) (h : t+v+s=1)
    (ha : a=11*t/21+5*v/21+s/7) (hb : b=23*t/63+v/9+s/21) :
    t=(63*b-42*a+3)/4 ∧ v=(105*a-126*b-9)/2 ∧ s=(189*b-168*a+19)/4 := by
  constructor
  · linarith
  constructor <;> linarith

theorem angularRank (p q : ℝ)
    (h : -p-q=0) (k : p/4+q/16=0) : p=0 ∧ q=0 := by
  constructor <;> linarith

theorem nullOffset (p q : ℝ) :
    5*(-p-q)+128*(p/4+q/16)+243*(-p/9-q/81)=0 := by ring

theorem higherMoment (p q r : ℝ) :
    5*(-p-q-r)+128*(p/4+q/16+r/64)+243*(-p/9-q/81-r/729) = -10*r/3 := by ring

theorem nullSum (a b c x y z : ℝ) (h : 5*a+128*b+243*c=0) (k : 5*x+128*y+243*z=0) :
    5*(a+x)+128*(b+y)+243*(c+z)=0 := by linarith

theorem nullTolerance (x y z e : ℝ) (hx : x ≤ 34*e) (hy : y ≤ 34*e) (hz : z ≤ 34*e) :
    5*x+128*y+243*z ≤ 376*34*e := by linarith

theorem disjointBands (a b : ℝ) (ha : -376*34*(3/1000) ≤ a)
    (hb : b ≤ -82+376*34*(3/1000)) : b < a := by linarith

end LocalClock

#print axioms LocalClock.momentumBalance
#print axioms LocalClock.areaRescale
#print axioms LocalClock.currentNull
#print axioms LocalClock.supportPressure
#print axioms LocalClock.patchSource
#print axioms LocalClock.patchPair
#print axioms LocalClock.mismatch
#print axioms LocalClock.doublePhase
#print axioms LocalClock.witnessUpper
#print axioms LocalClock.relayParity
#print axioms LocalClock.separableCeiling
#print axioms LocalClock.recordEight
#print axioms LocalClock.recordFour
#print axioms LocalClock.signMask
#print axioms LocalClock.sampleExponent
#print axioms LocalClock.secondTensor
#print axioms LocalClock.tensorStability
#print axioms LocalClock.momentInverse
#print axioms LocalClock.angularRank
#print axioms LocalClock.nullOffset
#print axioms LocalClock.higherMoment
#print axioms LocalClock.nullSum
#print axioms LocalClock.nullTolerance
#print axioms LocalClock.disjointBands
