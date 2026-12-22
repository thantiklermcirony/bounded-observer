import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

open Filter Topology
namespace QuantumWrite

/- Scalar estimates in Write §§4-6. The analytic form identities, evolution
   argument and spatial consistency estimates are separate hypotheses. -/
theorem coerciveBlock (v y : ℝ) :
    v^2/8-9*y^2/4 ≤ v^2/4-v*y-y^2/4 := by
  nlinarith [sq_nonneg (v-4*y)]

theorem upperBlock (v y : ℝ) :
    v^2+v*y+y^2/4 ≤ 3*v^2/2+3*y^2/4 := by
  nlinarith [sq_nonneg (v-y)]

theorem combinedLower (u y m f : ℝ) (hy : 0 ≤ y) (hm : m ≤ 2*y)
    (hf : u/8-9*m/4 ≤ f) : (u+y)/8 ≤ f+6*y := by linarith

theorem combinedUpper (u y m f : ℝ) (hu : 0 ≤ u) (hy : 0 ≤ y) (hm : m ≤ 2*y)
    (hf : f ≤ 3*u/2+3*m/4) : f+6*y ≤ 8*(u+y) := by linarith

theorem derivativeBlock (v y : ℝ) :
    5*v^2/2+3*v*y+3*y^2/4 ≤ 4*v^2+9*y^2/4 := by
  nlinarith [sq_nonneg (v-y)]

theorem meanDrift (u y : ℝ) :
    12*y*(2*u+y) ≤ 12*u^2+24*y^2 := by
  nlinarith [sq_nonneg (u-y)]

theorem residualBound (u y r : ℝ) :
    r*(2*u+y) ≤ 3*(u^2+y^2)/2+r^2 := by
  nlinarith [sq_nonneg (r-u-y/2), sq_nonneg (u-y), sq_nonneg y]

theorem propagationConstant (a b e : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (he : a+b ≤ 8*e) :
    (4*a+4.5*b)+(12*a+24*b)+1.5*(a+b) ≤ 256*e := by linarith

theorem uncertaintyFloor (a b c : ℝ) (h : c ≤ 2*a*b) :
    c ≤ a^2+b^2 := by nlinarith [sq_nonneg (a-b)]

/- Separation margins and support. -/
theorem highRead (p : ℝ) (h : 0.8729 ≤ p) : 0.32 < p-0.55 := by linarith
theorem lowRead (p : ℝ) (h : p ≤ 0.224536) : 0.32 < 0.55-p := by linarith
theorem highRate (p v : ℝ) (hp : 0.87376 ≤ p) (hv : v ≤ 1.00244) :
    0.30 < p-0.53*v := by linarith
theorem lowRate (p v : ℝ) (hp : p ≤ 0.224536) (hv : 0.99756 ≤ v) :
    p-0.53*v < -0.30 := by linarith

def lower (u : ℝ) := 0.0158+0.99756*u-0.0004*(2+u)
def upper (u : ℝ) := 0.016+1.00244*u+0.0004*(2+u)
def width (u : ℝ) := 0.08+0.04*u

theorem freeAfter (u z : ℝ) (hu : 0 ≤ u) (hz : lower u ≤ z) :
    0.014 < z := by unfold lower at hz; linarith
theorem beforeTurn (u z : ℝ) (hu : u ≤ 1) (hz : z ≤ upper u) :
    z < 1.1 := by unfold upper at hz; linarith
theorem afterTurn (u z : ℝ) (hu : 2 ≤ u) (hz : lower u ≤ z) :
    1.9 < z := by unfold lower at hz; linarith
theorem highTrigger (u z w : ℝ) (hu : 1 ≤ u) (hz : z ≤ upper u)
    (hw : 0.87376*u-width u ≤ w) : 0.1 < w-0.53*z := by
  unfold upper at hz
  unfold width at hw
  linarith
theorem lowTrigger (u z w : ℝ) (hu : 1 ≤ u) (hz : lower u ≤ z)
    (hw : w ≤ 0.224536*u+width u) : w-0.53*z < -0.1 := by
  unfold lower at hz
  unfold width at hw
  linarith

theorem transportCancellation (x p u : ℝ) :
    (1+u)*p-(x+u*p) = p-x := by ring

theorem meanTail (u : ℝ) (hu : 0 ≤ u) :
    4*81000*(0.001+u) < 600+996000*u := by linarith

theorem shellClock : (22/7:ℝ)*(2*(142000+7000))^2 < (6*101600:ℝ)^2 := by norm_num
theorem shellOutput : (22/7:ℝ)*(2*(64+5))^2 < (0.0025*101600:ℝ)^2 := by norm_num

/- A branch fixed by each projection. The budget is cumulative, so adding
   inspections does not duplicate the initial approximation error. -/
theorem histories (error budget : ℕ → ℝ) (e : ℝ)
    (start : error 0 ≤ e+budget 0)
    (step : ∀ n, error (n+1) ≤ error n + (budget (n+1)-budget n)) :
    ∀ n, error n ≤ e+budget n := by
  intro n
  induction n with
  | zero => exact start
  | succ n ih => linarith [step n]

theorem successMass (a b e d : ℝ) (hb : 1-d ≤ b) (hab : b-a ≤ e)
    (h : 0 ≤ 1-d-e) : (1-d-e)^2 ≤ a^2 := by
  have hh : 1-d-e ≤ a := by linarith
  exact pow_le_pow_left₀ h hh 2

theorem spinError (a : ℝ) (ha : 0 ≤ a) (he : a ≤ 0.046) :
    a^2 < 0.0022 := by nlinarith

theorem mixedFailure (a : ℝ) (ha : 0.565-0.046 ≤ a) :
    0.26 < a^2 := by nlinarith

/- Selection. K=10^12, g=K lambda, v=sin^4 W. -/
noncomputable def boost (g v : ℝ) := g*v/(1+g*v/10^12)

theorem conservedSpeed (g v w : ℝ) (h : 0 < 1+g*v/10^12)
    (energy : w^2+10^12/(1+g*v/10^12) = 10^12+1) :
    w^2 = 1+boost g v := by
  unfold boost
  have eq : (w^2-1)*(1+g*v/10^12) = g*v := by
    have e : 10^12/(1+g*v/10^12) = 10^12+1-w^2 := by linarith
    have ee := (div_eq_iff (ne_of_gt h)).mp e
    linarith
  have e := (eq_div_iff (ne_of_gt h)).mpr eq
  linarith

theorem strictBoost (g h v : ℝ) (hg : 0 ≤ g) (hh : g < h) (hv : 0 < v) :
    boost g v < boost h v := by
  unfold boost
  have ha : 0 < 1+g*v/10^12 := by positivity
  have hb : 0 < 1+h*v/10^12 := by
    have : 0 < h := by linarith
    positivity
  apply (div_lt_div_iff₀ ha hb).mpr
  nlinarith [mul_lt_mul_of_pos_right hh hv]

theorem speedGap (g v w : ℝ) (hg : 400 ≤ g) (hv : 1/16 ≤ v)
    (hw : 0 ≤ w) (he : w^2 = 1+boost g v) : 5 < w := by
  have h : 25 ≤ g*v := by nlinarith
  have d : 0 < 1+g*v/10^12 := by linarith
  have z : 24 < boost g v := by
    unfold boost
    exact (lt_div_iff₀ d).mpr (by linarith)
  nlinarith

theorem earlyMark (p s : ℝ) (hp : p < 22/7) (hs : s ≤ p/6+p/15) :
    s < 0.734 := by linarith

theorem originalMark (p : ℝ) (hp : 3.14 < p) : 1.57 < p/2 := by linarith
theorem earlyTolerance (s a : ℝ) (hs : s < 0.734) (ha : a-s ≤ 0.41) :
    a < 1.15 := by linarith
theorem lateTolerance (s a : ℝ) (hs : 1.57 < s) (ha : s-a ≤ 0.41) :
    1.15 < a := by linarith

theorem curvatureLower (g : ℝ) (h : 400 ≤ g) :
    799 < 2*g/(1+g/10^12) := by
  apply (lt_div_iff₀ (by linarith : 0 < 1+g/10^12)).mpr
  linarith

theorem perturbCost (p l : ℝ) (hp : 3.14159 ≤ p) (hl : l ≤ 5/10^10) :
    20*l*1601/(2*p) < 0.00000255 := by
  apply (div_lt_iff₀ (by linarith : 0 < 2*p)).mpr
  linarith

theorem totalCost : (0.00066:ℝ)+0.00000255+0.0000001 < 0.00067 := by norm_num

/- Two-mark identification with bounded errors in both readings. -/
theorem firstHalf (t m : ℝ) (ht : 0.27 < t) (hm : t-m < 0.079) :
    0.70*t < m := by linarith

theorem positiveHarmonic (t m a n : ℝ) (ha : 0 ≤ a) (hb : a ≤ t/2)
    (hn : 5 ≤ n) (hm : m = t/2+a/n) : m ≤ 0.60*t := by
  have h : a/n ≤ 0.1*t := by
    apply (div_le_iff₀ (by linarith : 0 < n)).mpr
    have ht : 0 ≤ t := by linarith
    nlinarith
  linarith

theorem nonpositiveHarmonic (t m : ℝ) (ht : 0 ≤ t) (hm : m ≤ t/2) :
    m ≤ 0.60*t := by linarith

theorem acceptFirst (t m a b : ℝ) (ht : 0.27 < t) (hm : 0.70*t < m)
    (he : a-t ≤ 0.008) (hf : m-b ≤ 0.008) : 0.65*a < b := by linarith

theorem rejectHigher (t m a b : ℝ) (ht : 0.27 < t) (hm : m ≤ 0.60*t)
    (he : t-a ≤ 0.008) (hf : b-m ≤ 0.008) : b < 0.65*a := by linarith

theorem invertProfile (f k y : ℝ) (hk : 0 < k) (hf : 0 ≤ f)
    (hy : y = f/(1+f/k)) : f*(1-y/k) = y := by
  have h : 0 < 1+f/k := by positivity
  have e := (eq_div_iff (ne_of_gt h)).mp hy
  linear_combination -e

theorem markLength (a d g : ℝ) (hg : 0 < g) (h : a*g ≤ d) :
    a ≤ d/g := (le_div_iff₀ hg).mpr h

/- Internal single-gate classifier in Witness. -/
theorem insideClock (s : ℝ) (hs : 0.270 ≤ s) (he : s ≤ 0.275) :
    3.527 ≤ 3.5 + 0.1*s ∧ 3.5 + 0.1*s ≤ 3.5275 := by
  constructor <;> linarith

theorem gateFree (s : ℝ) (h : s ≤ 0.275) : s < 0.28 := by linarith

theorem gateFirstLower (w : ℝ) (h : 0.20+0.07*1.26 ≤ w) :
    0.285 < w := by linarith

theorem gateFirstUpper (t m p s w : ℝ) (ht : 0.384 < t)
    (hm : t-m < 0.079) (hp : p < 22/7) (hs : s ≤ 0.275)
    (hw : w ≤ p/4-(m-s)) : w < 0.76 := by linarith

theorem gateHigher (t m p s w : ℝ) (ht : t < 0.417) (hm : m ≤ 0.60*t)
    (hp : 3.14 < p) (hs : 0.270 ≤ s)
    (hw : p/4+(s-m) ≤ w) : 0.80 < w := by linarith

theorem pointerEnergy (p b u q : ℝ) (h : p = q-b*u) :
    p^2 = q^2-2*b*u*q+b^2*u^2 := by rw [h]; ring

theorem noExtraWork (p b u q : ℝ) (h : p = q-b*u) (hz : p = 0) :
    q = b*u ∧ (q-b*u)^2 = 0 := by
  have he : q-b*u = 0 := by linarith
  constructor
  · linarith
  · rw [he]; norm_num

end QuantumWrite

#print axioms QuantumWrite.coerciveBlock
#print axioms QuantumWrite.upperBlock
#print axioms QuantumWrite.combinedLower
#print axioms QuantumWrite.combinedUpper
#print axioms QuantumWrite.derivativeBlock
#print axioms QuantumWrite.meanDrift
#print axioms QuantumWrite.residualBound
#print axioms QuantumWrite.propagationConstant
#print axioms QuantumWrite.uncertaintyFloor
#print axioms QuantumWrite.highRead
#print axioms QuantumWrite.lowRead
#print axioms QuantumWrite.highRate
#print axioms QuantumWrite.lowRate
#print axioms QuantumWrite.freeAfter
#print axioms QuantumWrite.beforeTurn
#print axioms QuantumWrite.afterTurn
#print axioms QuantumWrite.highTrigger
#print axioms QuantumWrite.lowTrigger
#print axioms QuantumWrite.transportCancellation
#print axioms QuantumWrite.meanTail
#print axioms QuantumWrite.shellClock
#print axioms QuantumWrite.shellOutput
#print axioms QuantumWrite.histories
#print axioms QuantumWrite.successMass
#print axioms QuantumWrite.spinError
#print axioms QuantumWrite.mixedFailure
#print axioms QuantumWrite.conservedSpeed
#print axioms QuantumWrite.strictBoost
#print axioms QuantumWrite.speedGap
#print axioms QuantumWrite.earlyMark
#print axioms QuantumWrite.originalMark
#print axioms QuantumWrite.earlyTolerance
#print axioms QuantumWrite.lateTolerance
#print axioms QuantumWrite.curvatureLower
#print axioms QuantumWrite.perturbCost
#print axioms QuantumWrite.totalCost
#print axioms QuantumWrite.firstHalf
#print axioms QuantumWrite.positiveHarmonic
#print axioms QuantumWrite.nonpositiveHarmonic
#print axioms QuantumWrite.acceptFirst
#print axioms QuantumWrite.rejectHigher
#print axioms QuantumWrite.invertProfile
#print axioms QuantumWrite.markLength
#print axioms QuantumWrite.insideClock
#print axioms QuantumWrite.gateFree
#print axioms QuantumWrite.gateFirstLower
#print axioms QuantumWrite.gateFirstUpper
#print axioms QuantumWrite.gateHigher
#print axioms QuantumWrite.pointerEnergy
#print axioms QuantumWrite.noExtraWork
