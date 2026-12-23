import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace ClockTrace
noncomputable section

def imprint (d f : ℝ) := d*(f-f^2/2)
def source (d x : ℝ) := x^2/(2*d)
def transfer (d e c f : ℝ) :=
  d*(1-c)*f + (d/2)*(d/e*c^2-1)*f^2

theorem freeCharge (l r s d e n : ℝ) (hd : d ≠ 0) (he : e ≠ 0)
    (step : n=(1+e/d)*(l+r)/2-e/d*s) :
    ((n-l)+(n-r))/e = ((l-s)+(r-s))/d := by
  rw [step]
  field_simp
  ring

theorem localRoutes (l r s d e n : ℝ) (hd : d ≠ 0) (he : e ≠ 0)
    (step : n=(1+e/d)*(l+r)/2-e/d*s) :
    source d (l-s) + source e (n-l) = source d (r-s) + source e (n-r) := by
  unfold source
  rw [step]
  field_simp
  ring

theorem forcedClockStep (d f x : ℝ) (hd : d ≠ 0) (h : x/d+f=1) :
    x=d*(1-f) := by
  field_simp at h
  linarith

theorem forcedPrice (d f x E : ℝ) (hd : d ≠ 0)
    (h : x/d+f=1) (k : source d x + E = d/2) : E = imprint d f := by
  rw [forcedClockStep d f x hd h] at k
  unfold source at k
  unfold imprint
  field_simp at k
  linarith

theorem paidBothWays (d f : ℝ) (hd : d ≠ 0) :
    source d (d*(1-f)) + imprint d f = d/2 ∧ d*(1-f)/d+f=1 := by
  unfold source imprint
  constructor
  · field_simp
    ring
  · field_simp
    ring

theorem costNonnegative (d f : ℝ) (hd : 0 ≤ d) (hf : 0 ≤ f) (hu : f ≤ 1/4) :
    0 ≤ imprint d f := by
  unfold imprint
  exact mul_nonneg hd (by nlinarith)

theorem clockFront (s m g b d : ℝ) :
    (1+b)*(m+(g-d))/2-b*s - ((1+b)*(m+g)/2-b*s) = -(1+b)*d/2 := by ring

theorem recordArrives (d e c f : ℝ) (he : e ≠ 0) :
    source e (e-d*c*f) + imprint d f - source e e = transfer d e c f := by
  unfold source imprint transfer
  field_simp
  ring

theorem stillInvisible (d f : ℝ) (hd : d ≠ 0) : transfer d d 1 f = 0 := by
  unfold transfer
  rw [div_self hd]
  ring

theorem transferFactor (r : ℝ) :
    ((1+r)/2)^2 - r = (1-r)^2/4 := by ring

theorem transferProduct (c r z : ℝ) (h : z ≤ c^2) (hr : 0 ≤ r) :
    z*r ≤ (c*((1+r)/2))^2 := by
  have a := mul_le_mul_of_nonneg_right h hr
  have b := mul_nonneg (sq_nonneg c) (sq_nonneg (1-r))
  nlinarith

theorem firstPositive (d e c : ℝ) (hd : 0 < d) (he : 0 < e)
    (hc : c < 1) (hz : e/d ≤ c^2) :
    0 < d*(1-c) ∧ 0 ≤ d/2*(d/e*c^2-1) := by
  constructor
  · exact mul_pos hd (sub_pos.mpr hc)
  · apply mul_nonneg (by linarith)
    rw [sub_nonneg]
    field_simp at hz ⊢
    linarith

theorem inverseMargin (d e c a b : ℝ) (ha : 0 ≤ a) (hb : a ≤ b)
    (hk : 0 ≤ d/2*(d/e*c^2-1)) :
    d*(1-c)*(b-a) ≤ transfer d e c b - transfer d e c a := by
  have t := mul_nonneg hk (show 0 ≤ b^2-a^2 by nlinarith)
  unfold transfer
  linarith

theorem boundedScale (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    -1 < (b-a)/(b+a) ∧ (b-a)/(b+a) < 1 := by
  constructor <;> field_simp <;> linarith

theorem boundedAddition (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    ((b-a)/(b+a)+(c-b)/(c+b))/(1+(b-a)/(b+a)*((c-b)/(c+b)))=(c-a)/(c+a) := by
  have h : 0 < (b+a)*(c+b)+(b-a)*(c-b) := by
    nlinarith [mul_pos hb hc, mul_pos ha hb]
  have pos : 0 < 1+(b-a)/(b+a)*((c-b)/(c+b)) := by
    field_simp
    linarith
  field_simp
  ring

theorem excessFactor (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    (((1+a/b)/2)^2/(a/b))*(1-((b-a)/(b+a))^2)=1 := by
  field_simp
  ring

theorem metricGlues (s l r f a b g : ℝ) (hl : l=s+a) (hr : r=s+b)
    (law : a+f=b+g) : l+f=r+g := by linarith

theorem oneCarrierFails (x y p : ℝ) (eq : x=y) (cost : 0 < p) : x-p≠y := by linarith

theorem readBound (x a b : ℝ)
    (g : 0.0006*x ≤ a) (ha : a ≤ 0.000000525)
    (hb : b ≤ 0.032*x + 0.00001) : b ≤ 0.000038 := by linarith

end
end ClockTrace

#print axioms ClockTrace.freeCharge
#print axioms ClockTrace.localRoutes
#print axioms ClockTrace.forcedClockStep
#print axioms ClockTrace.forcedPrice
#print axioms ClockTrace.paidBothWays
#print axioms ClockTrace.costNonnegative
#print axioms ClockTrace.clockFront
#print axioms ClockTrace.recordArrives
#print axioms ClockTrace.stillInvisible
#print axioms ClockTrace.transferFactor
#print axioms ClockTrace.transferProduct
#print axioms ClockTrace.firstPositive
#print axioms ClockTrace.inverseMargin
#print axioms ClockTrace.boundedScale
#print axioms ClockTrace.boundedAddition
#print axioms ClockTrace.excessFactor
#print axioms ClockTrace.metricGlues
#print axioms ClockTrace.oneCarrierFails
#print axioms ClockTrace.readBound
