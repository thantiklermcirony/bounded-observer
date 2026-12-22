import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

open Filter Topology
namespace LocalRecord

/- From a compactness bound on possible effects and a family of attaining
   tests, infer convergence of the optimal contrast. The field argument
   supplying these assumptions is in Aperture and Resolution. -/
theorem allEffectsLimit {E : Type} (contrast : ℕ → E → ℝ) (D : ℕ → ℝ) (target : ℝ)
    (upper : ∀ n x, contrast n x ≤ D n)
    (approx : ∀ n r, r < D n → ∃ x, r < contrast n x)
    (compactBound : ∀ (k : ℕ → ℕ), Tendsto k atTop atTop → ∀ (x : ℕ → E),
      ∃ (j : ℕ → ℕ) (z : ℝ), StrictMono j ∧ z ≤ target ∧
        Tendsto (fun n => contrast (k (j n)) (x (j n))) atTop (𝓝 z))
    (readout : ∀ r < target, ∃ (x : ℕ → E) (z : ℝ), r < z ∧
      Tendsto (fun n => contrast n (x n)) atTop (𝓝 z)) :
    Tendsto D atTop (𝓝 target) := by
  apply tendsto_order.mpr
  constructor
  · intro r hr
    obtain ⟨x,z,hz,hx⟩ := readout r hr
    exact ((tendsto_order.mp hx).1 r hz).mono fun n hn => lt_of_lt_of_le hn (upper n (x n))
  · intro r hr
    rw [eventually_atTop]
    by_contra bad
    have late : ∀ n : ℕ, ∃ k : ℕ, n ≤ k ∧ r ≤ D k := by
      intro n
      by_contra no
      apply bad
      refine ⟨n, ?_⟩
      intro k hk
      exact lt_of_not_ge (fun h => no ⟨k,hk,h⟩)
    let k := fun n => Classical.choose (late n)
    have hk : Tendsto k atTop atTop :=
      tendsto_atTop_mono (fun n => (Classical.choose_spec (late n)).1) tendsto_id
    let a := (target+r)/2
    have test : ∀ n, ∃ x, a < contrast (k n) x := by
      intro n
      apply approx
      exact lt_of_lt_of_le (show a < r by unfold a; linarith)
        (Classical.choose_spec (late n)).2
    let x := fun n => Classical.choose (test n)
    obtain ⟨j,z,_,hz,conv⟩ := compactBound k hk x
    have hz' : z < a := by unfold a; linarith
    obtain ⟨n,hn⟩ := ((tendsto_order.mp conv).2 a hz').exists
    exact (not_lt_of_ge (Classical.choose_spec (test (j n))).le) hn

theorem hiddenStates {E : Type} (d : ℕ → E → ℝ) (D : ℕ → ℝ)
    (upper : ∀ n x, d n x ≤ D n)
    (approx : ∀ n r, r < D n → ∃ x, r < d n x)
    (zero : ∃ x, ∀ n, d n x = 0)
    (invisible : ∀ (k : ℕ → ℕ), Tendsto k atTop atTop → ∀ (x : ℕ → E),
      ∃ j : ℕ → ℕ, StrictMono j ∧
        Tendsto (fun n => d (k (j n)) (x (j n))) atTop (𝓝 0)) :
    Tendsto (fun n => (1 + D n)/2) atTop (𝓝 (1/2 : ℝ)) := by
  have limit : Tendsto D atTop (𝓝 0) := by
    apply allEffectsLimit d D 0 upper approx
    · intro k hk x
      obtain ⟨j,hj,h⟩ := invisible k hk x
      exact ⟨j,0,hj,le_rfl,h⟩
    · intro r hr
      obtain ⟨x,hx⟩ := zero
      refine ⟨fun _ => x,0,hr,?_⟩
      simp only [hx]
      exact tendsto_const_nhds
  have h := ((tendsto_const_nhds (x := (1:ℝ))).add limit).div_const (2:ℝ)
  simpa only [add_zero] using h

/- Translation invariance on a fibre of P + l Q. -/
theorem observableFactor (f : ℝ → ℝ → ℝ) (l : ℝ)
    (inv : ∀ p q v, f (p-l*v) (q+v) = f p q) (p q : ℝ) :
    f p q = f (p+l*q) 0 := by
  have h := inv p q (-q)
  rw [show p-l*(-q) = p+l*q by ring, add_neg_cancel] at h
  exact h.symm

theorem zeroCorrection (u p d h : ℝ) (hh : h ≠ 0) :
    (u+p*d)-h*(p*d/h) = u := by field_simp; ring

theorem cancelCentral (w h d q z a : ℝ) (h0 : h ≠ 0) (w0 : w ≠ 0) :
    w*(q+h*(-d*z/(w*h)-q/h-a/(w*h)))+d*z+a = 0 := by
  field_simp
  ring

theorem criticalNoise (p q v l : ℝ) :
    (p-l*v)+l*(q+v) = p+l*q := by ring

theorem derivativeOnly (a b w q p : ℝ) (h : w ≠ 0) :
    (a*q+p/w)-(a/w)*(w*q-b) = (p+a*b)/w := by
  field_simp
  ring

theorem twoFrequencies (x : ℝ) :
    2*x^2 + (2*x^2-1)^2 = 4*(x^2-1/4)^2 + 3/4 := by ring

theorem finiteTV {ι : Type} (s : Finset ι) (p q f : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ f i) (hb : ∀ i ∈ s, f i ≤ 1) :
    ∑ i ∈ s, (p i-q i)*f i ≤ ∑ i ∈ s, max (p i-q i) 0 := by
  apply Finset.sum_le_sum
  intro i hi
  by_cases h : 0 ≤ p i-q i
  · exact (mul_le_of_le_one_right h (hb i hi)).trans (le_max_left _ _)
  · exact (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h) (ha i hi)).trans (le_max_right _ _)

theorem finiteTest {ι : Type} (s : Finset ι) (p q : ι → ℝ) :
    ∑ i ∈ s, (p i-q i)*(if q i ≤ p i then (1:ℝ) else 0) =
    ∑ i ∈ s, max (p i-q i) 0 := by
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : q i ≤ p i
  · rw [ite_eq_left h, mul_one, max_eq_left (sub_nonneg.mpr h)]
  · rw [ite_eq_right h, mul_zero, max_eq_right (sub_nonpos.mpr (le_of_not_ge h))]

/- Positive kinetic recorder and the source of its output. -/
theorem shearMean (l r x y : ℝ) :
    (1+l^2)*y-l*(x+l*y) =
      (1+r^2)*y-r*(x+l*y)+(l-r)*(r*y-x) := by ring

theorem nullRate (r s d e : ℝ) (hd : d ≠ 0) (he : e ≠ 0) :
    (r*e+s*d)/(2*d*e) = (r/d+s/e)/2 := by field_simp

theorem strongRead (r d : ℝ) (hr : 86/10000000 < r)
    (hd : 0 < d) (hu : d ≤ 102/10000000) : 84/100 < r/d := by
  apply (lt_div_iff₀ hd).mpr
  linarith

theorem weakRead (r d : ℝ) (hr : |r| < 221/100000000)
    (hd : 97/10000000 ≤ d) : |r/d| < 23/100 := by
  rw [abs_div, abs_of_pos (by linarith : 0 < d)]
  apply (div_lt_iff₀ (by linarith : 0 < d)).mpr
  linarith

theorem readMargin (x y e f : ℝ) (hx : x < 23/100) (hy : 84/100 < y)
    (he : e ≤ 29/100) (hf : -(29/100) ≤ f) :
    x+e < 53/100 ∧ 53/100 < y+f := by constructor <;> linarith

theorem energyExchange (t v w q r c : ℝ) :
    t*v*q + t*w*r + (c-t*(v*q+w*r)) = c := by ring

theorem calibration (A B x y : ℝ) (ha : 0 < A) (hb : 0 < B) :
    x/A ≤ y/B ↔ x*B ≤ y*A := div_le_div_iff₀ ha hb

theorem launchClock (b u g p h : ℝ) :
    2*u*(-b*g*p/2)+g*h+g*p*((1-b)+b*u)=g*(h+(1-b)*p) := by ring

theorem durationSeparation (a b e f : ℝ) (ha : 11052/10000 < a)
    (hb : b < 10920/10000) (he : -6/1000 ≤ e) (hf : f ≤ 6/1000) :
    b+f < 10985/10000 ∧ 10985/10000 < a+e := by constructor <;> linarith

theorem inverseWidth (b c x y w : ℝ)
    (slope : 134/10000*(c-b) ≤ x-y) (gap : x-y ≤ w) :
    c-b ≤ w/(134/10000) := by linarith

theorem isolateFourth (a b c : ℝ) :
    ((a+4*b+16*c)-4*(a+b+c)+3*a)/12 = c := by ring

theorem cubicDifference (a b x y : ℝ) (h : x^2 ≠ y^2) :
    ((a+x^2*b)-(a+y^2*b))/(x^2-y^2) = b := by
  apply (div_eq_iff (sub_ne_zero.mpr h)).mpr
  ring

theorem simpson (a b c d : ℝ) :
    (a+4*(a+b/2+c/4+d/8)+(a+b+c+d))/6 = a+b/2+c/3+d/4 := by ring

theorem projectionGram (x y a b : ℝ) :
    (x^2+y^2)*(a^2+b^2)-(x*a+y*b)^2=(x*b-y*a)^2 := by ring

theorem clockReaction (t u a v b : ℝ) :
    (t*a*u+t*b*v)/2 - t*(a*u+b*v)/2 = 0 := by ring

/- Relay and comparison inequalities. -/
theorem phaseIndependent (a b c s : ℝ) (h : c^2+s^2=1) :
    (a*c-b*s)^2+(b*c+a*s)^2 = a^2+b^2 := by
  linear_combination (a^2+b^2)*h

theorem oppositeRates (p q h n : ℝ) :
    2*p*(-n*q-h*p)+2*q*(n*p+h*q) = 2*h*(q^2-p^2) := by ring

theorem twoStageNoise (a b c d : ℝ) (h : a^2-b^2=1) (k : c^2-d^2=1) :
    (c*b)^2+d^2-(d*a)^2 = b^2 := by
  linear_combination b^2*k-d^2*h

theorem copyMargin (d e r s x y : ℝ)
    (hd : r ≤ d) (he : s ≤ e) (hx : d-r ≤ x) (hy : e-s ≤ y) :
    (d-r)*(e-s) ≤ x*y :=
  mul_le_mul hx hy (sub_nonneg.mpr he) ((sub_nonneg.mpr hd).trans hx)

theorem radialDecision (a b m u v : ℝ) (ha : m-u ≤ a)
    (hb : b ≤ v) (hu : u < m/2) (hv : v < m/2) : b < a := by linarith

theorem densityIdentity (p q : ℝ) :
    ((p+q)^2+(p-q)^2)/4 = (p^2+q^2)/2 := by ring

theorem residualEnergy (p q r s : ℝ) :
    ((p+r)^2+(p-r)^2+(q+s)^2+(q-s)^2)/4 -
      (p^2+q^2)/2 = (r^2+s^2)/2 := by ring

theorem fourthMargin (s d : ℝ) (hs : 0 ≤ s) (hd : 0 ≤ d)
    (h : s+d < 1) : s^2+d^2 < 1 := by
  nlinarith [mul_nonneg hs hd, mul_pos (show 0 < 1-s-d by linarith)
    (show 0 < 1+s+d by linarith)]

/- A cost for access even when information survives. -/
theorem disturbanceCombination (b l x y : ℝ) :
    (b*x+l*y)^2+(b*y-l*x)^2=(b^2+l^2)*(x^2+y^2) := by ring

theorem localCost (b l x y d : ℝ) (h : x^2+y^2 ≤ 2*d) :
    (b*x+l*y)^2 ≤ 2*(b^2+l^2)*d := by
  have hn : 0 ≤ b^2+l^2 := by nlinarith [sq_nonneg b, sq_nonneg l]
  nlinarith [mul_le_mul_of_nonneg_left h hn, disturbanceCombination b l x y,
    sq_nonneg (b*y-l*x)]

theorem recoilLower (d angle w b l D p : ℝ)
    (hd : 0 < d) (hw : 0 < w) (hb : 0 < b) (hp : 0 < p)
    (h : angle^2 ≤ d^2*(2*w/p)*(b^2+l^2)*D) :
    p*angle^2/(2*d^2*w*(b^2+l^2)) ≤ D := by
  have hh : 0 < b^2+l^2 := by nlinarith [mul_pos hb hb, sq_nonneg l]
  have h1 : 0 < 2*d^2*w*(b^2+l^2) :=
    mul_pos (mul_pos (mul_pos (by norm_num) (pow_pos hd _)) hw) hh
  apply (div_le_iff₀ h1).mpr
  field_simp at h
  linarith

theorem calibrationContrast (a b e : ℝ) (ha : a ≤ e) (hb : 1-e ≤ b) :
    1-2*e ≤ b-a := by linarith

theorem kickDeposit (p u w : ℝ) :
    ((p+u)^2+(p-u)^2)/(4*w^2)-p^2/(2*w^2) = u^2/(2*w^2) := by
  by_cases h : w = 0
  · simp [h]
  field_simp
  ring

theorem focalCost (b w s : ℝ) (hb : b ≠ 0) (hw : w ≠ 0) (hs : s ≠ 0) :
    (1/((w/s^2)*(s*b)^2)) = 1/(w*b^2) := by field_simp

theorem finiteContrast (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (h : p^2+q^2=1) :
    (p-q)^2 ≤ 1 := by nlinarith [mul_nonneg hp hq]

end LocalRecord

#print axioms LocalRecord.allEffectsLimit
#print axioms LocalRecord.hiddenStates
#print axioms LocalRecord.observableFactor
#print axioms LocalRecord.zeroCorrection
#print axioms LocalRecord.cancelCentral
#print axioms LocalRecord.criticalNoise
#print axioms LocalRecord.derivativeOnly
#print axioms LocalRecord.twoFrequencies
#print axioms LocalRecord.finiteTV
#print axioms LocalRecord.finiteTest
#print axioms LocalRecord.shearMean
#print axioms LocalRecord.nullRate
#print axioms LocalRecord.strongRead
#print axioms LocalRecord.weakRead
#print axioms LocalRecord.readMargin
#print axioms LocalRecord.energyExchange
#print axioms LocalRecord.calibration
#print axioms LocalRecord.launchClock
#print axioms LocalRecord.durationSeparation
#print axioms LocalRecord.inverseWidth
#print axioms LocalRecord.isolateFourth
#print axioms LocalRecord.cubicDifference
#print axioms LocalRecord.simpson
#print axioms LocalRecord.projectionGram
#print axioms LocalRecord.clockReaction
#print axioms LocalRecord.phaseIndependent
#print axioms LocalRecord.oppositeRates
#print axioms LocalRecord.twoStageNoise
#print axioms LocalRecord.copyMargin
#print axioms LocalRecord.radialDecision
#print axioms LocalRecord.densityIdentity
#print axioms LocalRecord.residualEnergy
#print axioms LocalRecord.fourthMargin
#print axioms LocalRecord.disturbanceCombination
#print axioms LocalRecord.localCost
#print axioms LocalRecord.recoilLower
#print axioms LocalRecord.calibrationContrast
#print axioms LocalRecord.kickDeposit
#print axioms LocalRecord.focalCost
#print axioms LocalRecord.finiteContrast
