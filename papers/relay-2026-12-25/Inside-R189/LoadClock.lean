import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace LoadClock
set_option maxHeartbeats 1500000

/- Scalar form identities, with real cross term b = Re <D u, v>. -/
theorem positiveForm (A m a b c d : ℝ) (ha : 0 < A) :
    A*(a+d)+m+c/(2*A)+2*b+A*d =
    (m+A*a)+(c+4*A*b+4*A^2*d)/(2*A) := by
  field_simp
  ring

theorem graphLower {A a d x : ℝ} (ha : 0 < A)
    (pos : 0 ≤ x+A*(a+d)) : -x/A-a ≤ d := by
  rw [sub_le_iff_le_add, div_le_iff₀ ha]
  linarith

theorem eliminate {A p m u v : ℝ} (ha : 0 < A) (low : p*u+A*v=0) :
    m*u+p^2/(2*A)*u+p*v=(m-p^2/(2*A))*u := by
  field_simp
  linear_combination 2*p*low

theorem current {A u b : ℝ} (ha : 0 < A) (low : A*b = -u) :
    u/A + 2*b = -u/A := by
  field_simp
  linear_combination 2*low

theorem detuned (A p m z : ℝ) (ha : 0 < A) (hz : z ≠ A) :
    (m-z+p^2/(2*A))-p^2/(A-z) = m-z-(A+z)*p^2/(2*A*(A-z)) := by
  have hd : A-z ≠ 0 := sub_ne_zero.mpr (Ne.symm hz)
  field_simp
  ring

theorem shiftedRoot {A p m z : ℝ} (ha : 0 < A) (hz : z ≠ A)
    (eq : m-z-(A+z)*p^2/(2*A*(A-z)) = 0) :
    (A+z)*p^2=2*A*(A-z)*(m-z) := by
  have hd : A-z ≠ 0 := sub_ne_zero.mpr (Ne.symm hz)
  field_simp at eq
  linarith

theorem boundedKinetic {B q m : ℝ} (cap : q ≤ B) (pos : 0 ≤ m) :
    0 ≤ B-q+m := by linarith

/- t is displacement in units of one step. The two observed lines are e-l-c and e-l+c. -/
theorem threeLines (A p s E : ℝ) (ha : 0 < A) :
    (E-(p+s)^2/(2*A) = E-p^2/(2*A)-s^2/(2*A)-p*s/A) ∧
    (E-(p-s)^2/(2*A) = E-p^2/(2*A)-s^2/(2*A)+p*s/A) := by
  constructor <;> field_simp <;> ring

theorem positiveRay {e b k c : ℝ} (hc : 0 < c) (he : 0 < e)
    (pos : 0 ≤ e + b*(2*e/c) + k*(2*e/c)^2) :
    0 ≤ c^2+2*c*b+4*e*k := by
  have hp := mul_nonneg pos (sq_nonneg c)
  have h : 0 ≤ e*(c^2+2*c*b+4*e*k) := by
    convert hp using 1
    field_simp
    ring
  exact nonneg_of_mul_nonneg_right h he

theorem weightedFloor {e b k c l x y : ℝ} (he : 0 < e) (hc : 0 < c) (hs : c ≤ 2*e)
    (pos : 0 ≤ e + b*(2*e/c) + k*(2*e/c)^2)
    (plus : l+k+(b+c) ≤ x) (minus : l+k-(b+c) ≤ y) :
    4*e*l+c^2 ≤ (2*e+c)*x+(2*e-c)*y := by
  have h := positiveRay hc he pos
  have hx := mul_le_mul_of_nonneg_left plus (by linarith : 0 ≤ 2*e+c)
  have hy := mul_le_mul_of_nonneg_left minus (by linarith : 0 ≤ 2*e-c)
  linarith

theorem commonCap {e c l x y M : ℝ} (he : 0 < e) (hc : 0 < c) (hs : c ≤ 2*e)
    (h : 4*e*l+c^2 ≤ (2*e+c)*x+(2*e-c)*y) (hx : x ≤ M) (hy : y ≤ M) :
    l+c^2/(4*e) ≤ M := by
  rw [← le_sub_iff_add_le', div_le_iff₀ (by positivity : 0 < 4*e)]
  linarith [mul_le_mul_of_nonneg_left hx (by linarith : 0 ≤ 2*e+c),
    mul_le_mul_of_nonneg_left hy (by linarith : 0 ≤ 2*e-c)]

/- t is the dial, p the lower population and x the real cross term. -/
theorem complementaryDet (t : ℝ) :
    (3-t/5)*(3/4-4*t/5)-(1-2*t/5)^2 = 5/4-7*t/4 := by ring

theorem belowBudget {t : ℝ} (ht : t ≤ 1/2) :
    3/8 ≤ 5/4-7*t/4 := by linarith

theorem row (p x t : ℝ) :
    (1-2*t/5)*x+(-3/4+4*t/5)*p =
    (1-2*t/5)*(5/4*((4*(1-p)+4*x+p)/5)-1)+t*p/2 := by ring

theorem recordBound {t p f r z : ℝ} (hp : 0 ≤ p) (ht : 0 ≤ t) (ht' : t ≤ 1/2)
    (hz : 0 ≤ z) (hr : 0 ≤ r)
    (h : z+(1-2*t/5)*(5/4*f-1)+t*p/2 ≤ r) : f ≤ 4/5+r := by
  by_contra! hbad
  nlinarith [mul_nonneg ht hp, mul_nonneg (show 0 ≤ 1/2-t by linarith)
    (show 0 ≤ f-4/5 by linarith)]

theorem threshold {e z : ℝ} (hz : 0 ≤ z) (h : z=e-5) : 5 ≤ e := by linarith

theorem ringTarget (t : ℝ) :
    (3/4+t/5-5/4)*2+(1-2*t/5)=0 ∧
    (1-2*t/5)*2+(3+4*t/5-5)=0 := by constructor <;> ring

theorem sharpRecord :
    (5/3+3/4-15/4)*(3/5:ℝ)+4/5=0 ∧
    (3/5:ℝ)+(3-15/4)*(4/5)=0 ∧
    ((2*(3/5:ℝ)+4/5)^2)/5=4/5 := by norm_num

theorem shiftedChannel (t : ℝ) :
    (-3/4+4*t/5) = 5/4-2*(1-2*t/5) := by ring

theorem residualOverlap {d r g : ℝ} (hd : 0 < d) (h : d*g ≤ r+r) :
    g ≤ 2*r/d := by rw [le_div_iff₀ hd]; linarith

open Finset

/- Real absolute Gram majorant. Input a_i can be the moduli of complex coefficients. -/
theorem gramRows {ι : Type} [Fintype ι] (a : ι → ℝ) (g : ι → ι → ℝ) (L : ℝ)
    (hg : ∀ i j, 0 ≤ g i j) (hs : ∀ i j, g i j = g j i)
    (hr : ∀ i, ∑ j, g i j ≤ L) :
    ∑ i, ∑ j, a i * a j * g i j ≤ L * ∑ i, (a i)^2 := by
  have one : ∑ i, ∑ j, (a i)^2 * g i j ≤ L * ∑ i, (a i)^2 := by
    rw [Finset.mul_sum]
    apply sum_le_sum
    intro i _
    rw [← Finset.mul_sum, mul_comm L]
    exact mul_le_mul_of_nonneg_left (hr i) (sq_nonneg _)
  have two : ∑ i, ∑ j, (a j)^2 * g i j ≤ L * ∑ i, (a i)^2 := by
    rw [Finset.sum_comm]
    simp_rw [show ∀ i j, (a j)^2 * g i j = (a j)^2 * g j i from
      fun i j => congrArg ((a j)^2 * ·) (hs i j)]
    exact one
  have h : 2*(∑ i, ∑ j, a i * a j * g i j) ≤
      (∑ i, ∑ j, (a i)^2 * g i j) + (∑ i, ∑ j, (a j)^2 * g i j) := by
    simp only [mul_sum, ← sum_add_distrib]
    exact sum_le_sum fun i _ => sum_le_sum fun j _ => by
      nlinarith [mul_nonneg (sq_nonneg (a i-a j)) (hg i j)]
  linarith

theorem gramDual {s b c L : ℝ} (hs : 0 ≤ s) (hc : 0 ≤ c) (hl : 0 ≤ L)
    (h1 : s^2 ≤ b*c) (h2 : b ≤ L*s) :
    s ≤ L*c := by
  have h : s*s ≤ s*(L*c) := by nlinarith [mul_le_mul_of_nonneg_right h2 hc]
  rcases hs.eq_or_lt with he | hp
  · rw [← he] at h2 ⊢
    exact mul_nonneg hl hc
  exact le_of_mul_le_mul_left h hp

theorem finiteScan {z a : ℝ} (hz : z ≤ (4/5)*(1/4096+a))
    (h : a^2 ≤ 65/512) (h0 : 0 ≤ z) : z^2 < 82/1000 := by
  have h1 : a < 357/1000 := by nlinarith
  have h2 : z < 286/1000 := by linarith
  nlinarith

theorem packetEstimate {w r b : ℝ} (hw : b-r ≤ w) (hr : r ≤ 4096/1000000)
    (hb : 0 ≤ b) (hs : 5*b^2=1) : 19/100 < w^2 := by
  have h : 447/1000 < b := by nlinarith
  have hh : 44/100 < w := by linarith
  nlinarith

theorem dilation {m d : ℝ} (hp : (m-d)/3 < m) : 0 < 2*m+d := by linarith

theorem stress {m d s : ℝ} (h : 0 < 4*m-4*d+s) (g : 0 < 8*m+d-s) :
    0 < 3*(4*m-d) ∧ 4*m-4*d+s < 3*(4*m-d) := by constructor <;> linarith

theorem scaledRow {t p f a r z : ℝ} (hp : 0 ≤ p) (ht : 0 ≤ t) (ht' : t ≤ 1/2)
    (hz : 0 ≤ z) (ha : 0 ≤ a) (hr : 0 ≤ r)
    (h : z+(1-2*t/5)*(5/4*f-a^2)+t*p/2 ≤ a*r) : f ≤ 4/5*a^2+a*r := by
  by_contra! hbad
  have hd : 0 ≤ f-4/5*a^2 := by nlinarith [mul_nonneg ha hr]
  nlinarith [mul_nonneg ht hp, mul_nonneg (show 0 ≤ 1/2-t by linarith) hd]

theorem pairedCauchy {a b r s d : ℝ} (norm : a^2+b^2=1) (hd : 0 ≤ d)
    (res : r^2+s^2 ≤ d^2) : a*r+b*s ≤ d ∧ a*s+b*r ≤ d := by
  have h : (a^2+b^2)*(r^2+s^2) ≤ d^2 := by rwa [norm,one_mul]
  constructor
  · by_contra! hb
    nlinarith [sq_nonneg (a*s-b*r)]
  · by_contra! hb
    nlinarith [sq_nonneg (a*r-b*s)]

/- f,g are squared norms in F, x,y are the real cross terms in F and Q. -/
theorem selector {a b r s d f g x y : ℝ} (norm : a^2+b^2=1) (hd : 0 ≤ d)
    (res : r^2+s^2 ≤ d^2) (hf : f ≤ 4/5*a^2+a*r) (hg : g ≤ 4/5*b^2+b*s)
    (hF : 2*x ≤ f+g) (hQ : y ≤ 2*(a*s+b*r)) :
    1/2+x+y ≤ 9/10+5*d/2 := by
  obtain ⟨h1,h2⟩ := pairedCauchy norm hd res
  linarith

theorem selectorMargin {d p : ℝ} (hd : d ≤ 1/4096) (hp : p ≤ 9/10+5*d/2) :
    p < 901/1000 := by linarith

theorem incidentBand {k : ℝ} (hk : 32 ≤ k) (hk' : k ≤ 34) :
    64 ≤ k+1024/k ∧ k+1024/k ≤ 34+1024/34 := by
  have hp : 0 < k := by linarith
  constructor
  · rw [← sub_le_iff_le_add', le_div_iff₀ hp]
    nlinarith [sq_nonneg (k-32)]
  · rw [← le_sub_iff_add_le', div_le_iff₀ hp]
    nlinarith [mul_nonneg (show 0 ≤ 34-k by linarith) (show 0 ≤ k-32 by linarith)]

theorem detectorGain {x d : ℝ} (hx : 64 ≤ x) (hy : x ≤ 34+1024/34)
    (hd : 0 ≤ d) (eq : d^2*(1+(x/(1584/5))^2)=1) :
    980/1000 < d ∧ d ≤ 99/101 := by
  have hlo : 1+(64/(1584/5):ℝ)^2 ≤ 1+(x/(1584/5))^2 := by nlinarith
  have hhi : 1+(x/(1584/5))^2 ≤ 1+((34+1024/34)/(1584/5):ℝ)^2 := by nlinarith
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hhi (sq_nonneg d)]
  · nlinarith [mul_le_mul_of_nonneg_left hlo (sq_nonneg d)]

theorem fluxError {e k L R : ℝ} (hk : 32 ≤ k) (hl : 10 ≤ L)
    (hr : R ≤ (1/2+2*(1/4096))/32)
    (h : e ≤ R/L+(1/2+1/4096)/k^2) : e < 21/10000 := by
  have h1 : R/L ≤ ((1/2+2*(1/4096))/32)/10 := by
    rw [div_le_iff₀ (show 0 < L by linarith)]
    linarith
  have h2 : (1/2+1/4096)/k^2 ≤ (1/2+1/4096)/32^2 := by
    rw [div_le_iff₀ (show 0 < k^2 by nlinarith)]
    nlinarith
  linarith

theorem flippedUpper {amp gain s q : ℝ} (ha : 0 ≤ amp)
    (hg : gain ≤ 99/101) (hp : s^2 ≤ 901/1000) (hs : 0 ≤ s)
    (hq : 1-1/1000000 ≤ q) (h : amp*q ≤ gain*s+21/10000) :
    amp^2 < 875/1000 := by
  have h1 : s ≤ 95/100 := by nlinarith
  have h2 : amp < 935/1000 := by
    nlinarith [mul_le_mul_of_nonneg_right hg hs, mul_le_mul_of_nonneg_left hq ha]
  nlinarith

theorem flippedLower {amp gain s q : ℝ} (ha : 0 ≤ amp)
    (hg : 980/1000 ≤ gain) (hp : 99998/100000 ≤ s^2) (hs : 0 ≤ s)
    (hq : q ≤ 1+1/1000000) (h : gain*s-21/10000 ≤ amp*q) :
    955/1000 < amp^2 := by
  have h1 : 99998/100000 ≤ s := by nlinarith
  have h2 : 9775/10000 < amp := by
    nlinarith [mul_le_mul_of_nonneg_right hg hs, mul_le_mul_of_nonneg_left hq ha]
  nlinarith

/- a = 3/4 + extra budget. R is 5(1+a²) times the squared-projection gap. -/
theorem budgetCurve (a U V c : ℝ) :
    (2*a+1)^2*(U+V)-(1+a^2)*(4*U+4*c+V) =
    (4*a-3)*(U-2*a*c+a^2*V)+2*(2-a)*(2*a+1)*(a*V-c) := by ring

theorem curveDual {a : ℝ} (ha : 3/4 ≤ a) (hb : a ≤ 2) :
    0 ≤ 4*a-3 ∧ 0 ≤ 2*(2-a)*(2*a+1) ∧
    2*(2-a)*(2*a+1) ≤ 4*(1+a^2) := by
  refine ⟨by linarith, ?_, ?_⟩
  · nlinarith [mul_nonneg (show 0 ≤ 2-a by linarith) (show 0 ≤ 2*a+1 by linarith)]
  · nlinarith [mul_nonneg (show 0 ≤ 4*a-3 by linarith) (show 0 ≤ a by linarith)]

theorem curveBound {a U V c r : ℝ} (ha : 3/4 ≤ a) (hb : a ≤ 2)
    (hr : 0 ≤ r) (hs : 0 ≤ U-2*a*c+a^2*V) (hx : c-a*V ≤ 5*r/4) :
    (1+a^2)*(4*U+4*c+V) ≤ (2*a+1)^2*(U+V)+5*(1+a^2)*r := by
  obtain ⟨h1,h2,h3⟩ := curveDual ha hb
  linarith [budgetCurve a U V c, mul_nonneg h1 hs,
    mul_le_mul_of_nonneg_left hx h2, mul_le_mul_of_nonneg_right h3 hr]

theorem curveDeficit (a : ℝ) :
    5*(1+a^2)-(2*a+1)^2=(2-a)^2 := by ring

end LoadClock

#print axioms LoadClock.positiveForm
#print axioms LoadClock.graphLower
#print axioms LoadClock.eliminate
#print axioms LoadClock.current
#print axioms LoadClock.detuned
#print axioms LoadClock.shiftedRoot
#print axioms LoadClock.boundedKinetic
#print axioms LoadClock.threeLines
#print axioms LoadClock.positiveRay
#print axioms LoadClock.weightedFloor
#print axioms LoadClock.commonCap
#print axioms LoadClock.complementaryDet
#print axioms LoadClock.belowBudget
#print axioms LoadClock.row
#print axioms LoadClock.recordBound
#print axioms LoadClock.threshold
#print axioms LoadClock.ringTarget
#print axioms LoadClock.sharpRecord
#print axioms LoadClock.shiftedChannel
#print axioms LoadClock.residualOverlap
#print axioms LoadClock.gramRows
#print axioms LoadClock.gramDual
#print axioms LoadClock.finiteScan
#print axioms LoadClock.packetEstimate
#print axioms LoadClock.dilation
#print axioms LoadClock.stress
#print axioms LoadClock.scaledRow
#print axioms LoadClock.pairedCauchy
#print axioms LoadClock.selector
#print axioms LoadClock.selectorMargin
#print axioms LoadClock.incidentBand
#print axioms LoadClock.detectorGain
#print axioms LoadClock.fluxError
#print axioms LoadClock.flippedUpper
#print axioms LoadClock.flippedLower
#print axioms LoadClock.budgetCurve
#print axioms LoadClock.curveDual
#print axioms LoadClock.curveBound
#print axioms LoadClock.curveDeficit
