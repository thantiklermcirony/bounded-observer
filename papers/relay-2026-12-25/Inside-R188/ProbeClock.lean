import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

open Real Finset
namespace ProbeClock
set_option maxHeartbeats 1600000

/- The two pairs are the X and Z coordinates in the chosen axes, reversed on site two. -/
theorem productBound {a b c d : ℝ}
    (l : a^2+b^2 ≤ 1) (r : c^2+d^2 ≤ 1) : |(a*c+b*d)/2| ≤ 1/2 := by
  apply abs_le.mpr
  constructor
  · nlinarith [sq_nonneg (a+c),sq_nonneg (b+d)]
  · nlinarith [sq_nonneg (a-c),sq_nonneg (b-d)]

theorem mixedUpper {ι : Type} [Fintype ι] (p result : ι → ℝ) (M : ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (each : ∀ i, result i ≤ M) : ∑ i, p i * result i ≤ M := by
  calc
    _ ≤ ∑ i, p i * M := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (each i) (hp i)
    _ = _ := by rw [← sum_mul,one,one_mul]

theorem mixedLower {ι : Type} [Fintype ι] (p result : ι → ℝ) (M : ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (each : ∀ i, M ≤ result i) : M ≤ ∑ i, p i * result i := by
  calc
    _ = ∑ i, p i * M := by rw [← sum_mul,one,one_mul]
    _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (each i) (hp i)

/- Dimensionless energy h/A and d/A, with T*A as the phase multiplier. -/
noncomputable def root (z : ℝ) := √(1+2*z)
noncomputable def bend (t z v : ℝ) := t*(2*root (z+v)-root z-root (z+2*v))

theorem squareRootWindow {z : ℝ} (hz : 0 ≤ z) (hw : z ≤ 1/64) :
    root z ^ 2 = 1+2*z ∧ 1 ≤ root z ∧ root z ≤ 65/64 := by
  have e : root z ^ 2 = 1+2*z := sq_sqrt (by linarith)
  have e0 : 0 ≤ root z := sqrt_nonneg _
  exact ⟨e,by nlinarith,by nlinarith⟩

theorem bendProduct {a b c t v : ℝ}
    (l : b^2-a^2 = 2*v) (r : c^2-b^2 = 2*v) (cal : t*v^2 = π) :
    (t*(2*b-a-c))*((a+b)*(b+c)*(a+c)) = 8*π := by
  have m : (2*b-a-c)*(a+b)*(b+c) = 2*v*(c-a) := by
    linear_combination (b+c)*l - (a+b)*r
  have k : (c-a)*(a+c) = 4*v := by linear_combination l+r
  calc
    _ = t*((2*b-a-c)*(a+b)*(b+c))*(a+c) := by ring
    _ = t*2*v*((c-a)*(a+c)) := by rw [m]; ring
    _ = 8*π := by rw [k, ← cal]; ring

theorem bendInterval {q a b c : ℝ} (ha : 1 ≤ a ∧ a ≤ 65/64)
    (hb : 1 ≤ b ∧ b ≤ 65/64) (hc : 1 ≤ c ∧ c ≤ 65/64)
    (h : q*((a+b)*(b+c)*(a+c)) = 8*π) : 0 ≤ π-q ∧ π-q ≤ 3/20 := by
  have l₁ : 2 ≤ a+b := by linarith
  have l₂ : 2 ≤ b+c := by linarith
  have l₃ : 2 ≤ a+c := by linarith
  have u₁ : a+b ≤ 65/32 := by linarith
  have u₂ : b+c ≤ 65/32 := by linarith
  have u₃ : a+c ≤ 65/32 := by linarith
  have l : (2:ℝ)*2*2 ≤ (a+b)*(b+c)*(a+c) :=
    mul_le_mul (mul_le_mul l₁ l₂ (by norm_num) (by linarith)) l₃ (by norm_num)
      (mul_nonneg (by linarith) (by linarith))
  have u : (a+b)*(b+c)*(a+c) ≤ (65:ℝ)/32*(65/32)*(65/32) :=
    mul_le_mul (mul_le_mul u₁ u₂ (by linarith) (by norm_num)) u₃ (by linarith) (by norm_num)
  have pos : 0 < q := by
    by_contra! bad
    have e := mul_nonpos_of_nonpos_of_nonneg bad (show 0 ≤ (a+b)*(b+c)*(a+c) by linarith)
    linarith [Real.pi_pos]
  exact ⟨by linarith [mul_le_mul_of_nonneg_left l pos.le],
    by linarith [mul_le_mul_of_nonneg_left u pos.le,Real.pi_lt_d2]⟩

theorem spectralAngle {t z v : ℝ} (hz : 0 ≤ z) (hv : 0 ≤ v)
    (range : z+2*v ≤ 1/64) (cal : t*v^2 = π) :
    0 ≤ π - bend t z v ∧ π - bend t z v ≤ 3/20 := by
  obtain ⟨ea,ha⟩ := squareRootWindow hz (by linarith)
  obtain ⟨eb,hb⟩ := squareRootWindow (z:=z+v) (by linarith) (by linarith)
  obtain ⟨ec,hc⟩ := squareRootWindow (z:=z+2*v) (by linarith) range
  exact bendInterval ha hb hc (bendProduct (by linarith) (by linarith) cal)

theorem idealScore {t z v : ℝ} (hz : 0 ≤ z) (hv : 0 ≤ v)
    (range : z+2*v ≤ 1/64) (cal : t*v^2 = π) :
    (994:ℝ)/1000 < (1 - cos (bend t z v))/2 := by
  obtain ⟨l,u⟩ := spectralAngle hz hv range cal
  have h := Real.one_sub_sq_div_two_le_cos (x:=π - bend t z v)
  rw [Real.cos_pi_sub] at h
  nlinarith [mul_nonneg l (sub_nonneg.mpr u)]

theorem robustScore {t z v d : ℝ} (hz : 0 ≤ z) (hv : 0 ≤ v)
    (range : z+2*v ≤ 1/64) (cal : t*v^2 = π) (er : |d| ≤ 1/20) :
    (989:ℝ)/1000 < (cos d - cos (bend t z v + d))/2 := by
  obtain ⟨l,u⟩ := spectralAngle hz hv range cal
  obtain ⟨dl,du⟩ := abs_le.mp er
  have h := Real.one_sub_sq_div_two_le_cos (x:=π - (bend t z v + d))
  rw [Real.cos_pi_sub] at h
  have hd : d^2 ≤ (1/20:ℝ)^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr du) (sub_nonneg.mpr dl)]
  have hh : (π-(bend t z v+d))^2 ≤ (1/5:ℝ)^2 := by
    have e : -(1/5:ℝ) ≤ π-(bend t z v+d) := by linarith
    have f : π-(bend t z v+d) ≤ (1/5:ℝ) := by linarith
    nlinarith [mul_nonneg (sub_nonneg.mpr f) (sub_nonneg.mpr e)]
  linarith [Real.one_sub_sq_div_two_le_cos (x:=d)]

/- An arbitrary finite energy distribution and arbitrary bin-dependent phase errors. -/
theorem allBins {ι : Type} [Fintype ι] (p z err : ι → ℝ) (t v : ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (hz : ∀ i, 0 ≤ z i) (hv : 0 ≤ v)
    (range : ∀ i, z i+2*v ≤ 1/64) (cal : t*v^2 = π)
    (er : ∀ i, |err i| ≤ 1/20) :
    (989:ℝ)/1000 ≤ ∑ i, p i * ((cos (err i)-cos (bend t (z i) v + err i))/2) := by
  apply mixedLower p _ _ hp one
  intro i
  exact (robustScore (hz i) hv (range i) cal (er i)).le

theorem separable {ι : Type} [Fintype ι] (p a b c d : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (l : ∀ i, a i^2 + b i^2 ≤ 1) (r : ∀ i, c i^2 + d i^2 ≤ 1) :
    ∑ i, p i * ((a i*c i + b i*d i)/2) ≤ 1/2 := by
  apply mixedUpper p _ _ hp one
  exact fun i => (abs_le.mp (productBound (l i) (r i))).2

theorem decision {s p es ep : ℝ} (high : 989/1000 ≤ s) (low : p ≤ 1/2)
    (hs : |es| ≤ 3/100) (hp : |ep| ≤ 3/100) :
    1/5 < s+es-3/4 ∧ 1/5 < 3/4-(p+ep) := by
  obtain ⟨_,ub⟩ := abs_le.mp hp
  obtain ⟨lb,_⟩ := abs_le.mp hs
  constructor <;> linarith

/- Positive spectral subspace probability of the two-qubit witness is at least its score. -/
theorem peak {s p n : ℝ} (neg : 0 ≤ n) (h : s = p-n) : s ≤ p := by linarith

/- Quantitative loss of an interaction-only explanation after the angular estimate. -/
theorem forceCost {s a : ℝ} (a0 : 0 ≤ a) (high : 989/1000 ≤ s)
    (reach : a ≤ 68/100 → s ≤ 1 - sin (π/4-a)^2) : 68/100 < a := by
  by_contra! h
  have st : sin (1053/10000) ≤ sin (π/4-a) :=
    Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith [Real.pi_pos])
      (by linarith [Real.pi_pos]) (by linarith [Real.pi_gt_d4])
  have v := Real.sin_ge_sub_cube (x:=1053/10000) (by norm_num)
  have y : 105/1000 ≤ sin (π/4-a) := by linarith
  nlinarith [reach h]

/- Discrete three-register response from four scalar transmission deficits. -/
noncomputable def third (a b c d : ℝ) : ℝ := a - 3*b + 3*c - d

theorem reflection (u k a b c d : ℝ) :
    third (-k*(3*u-a)) (-k*(u-b)) (-k*(-u-c)) (-k*(-3*u-d)) =
      k * third a b c d := by unfold third; ring

theorem signedInterval {a b c d x y z w A B C D : ℝ}
    (ha : x ≤ a ∧ a ≤ A) (hb : y ≤ b ∧ b ≤ B)
    (hc : z ≤ c ∧ c ≤ C) (hd : w ≤ d ∧ d ≤ D) :
    third x B z D ≤ third a b c d ∧ third a b c d ≤ third A y C w := by
  unfold third
  constructor <;> linarith

theorem readError {s a b c d : ℝ}
    (ha : |a| ≤ s) (hb : |b| ≤ s) (hc : |c| ≤ s) (hd : |d| ≤ s) :
    |third a b c d| ≤ 8*s := by
  simp only [abs_le,third] at *
  constructor <;> linarith

theorem logTail {u v : ℝ} (r : u ≤ v) :
    0 ≤ (v-v^2/2)-(u-u^2/2) ↔ u=v ∨ v+u ≤ 2 := by
  have eq : (v-v^2/2)-(u-u^2/2)=(v-u)*(2-v-u)/2 := by ring
  rw [eq]
  rcases r.eq_or_lt with e|e
  · subst v; simp
  · constructor
    · intro g
      right
      by_contra! bad
      nlinarith [mul_neg_of_pos_of_neg (sub_pos.mpr e) (show 2-v-u < 0 by linarith)]
    · rintro (g|g)
      · linarith
      · exact div_nonneg (mul_nonneg (by linarith) (by linarith)) (by norm_num)

theorem filterCost {d eps r s e : ℝ}
    (good : d*r ≤ eps/2) (tail : 4096*s ≤ eps) (he : 0 < eps)
    (bound : e ≤ d*r/6+512*s) : e < eps := by linarith

theorem inverseMinor {a b c x y z : ℝ}
    (gram : ∀ t : ℝ, 0 ≤ (a-x) * t^2 + 2*(b-y)*t + (c-z))
    (left : 0 < a-x) : (b-y)^2 ≤ (a-x)*(c-z) := by
  have h := gram (-(b-y)/(a-x))
  have h0 : a-x ≠ 0 := ne_of_gt left
  field_simp at h
  nlinarith

theorem averageCos {ι : Type} [Fintype ι] (p y : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (sq : ∑ i, p i * (y i)^2 ≤ (127/1000:ℝ)^2) :
    1 - (127/1000:ℝ)^2/2 ≤ ∑ i, p i * cos (y i) := by
  have h : (∑ i, (p i - p i * (y i)^2/2)) ≤ ∑ i, p i * cos (y i) := by
    apply sum_le_sum
    intro i _
    have hi := mul_le_mul_of_nonneg_left (Real.one_sub_sq_div_two_le_cos (x:=y i)) (hp i)
    linarith
  rw [sum_sub_distrib,one] at h
  simp only [div_eq_mul_inv, ← sum_mul] at h
  linarith

theorem unobserved {x y cost : ℝ} (hx : 1-(127/1000:ℝ)^2/2 ≤ x)
    (hy : 1-(127/1000:ℝ)^2/2 ≤ y) (e : cost ≤ 2/1000) :
    (989:ℝ)/1000 < (x+y)/2-cost := by linarith

theorem shiftedClock {d s e : ℝ} (hd : 0 ≤ d) (hs : s ≤ 42/1000)
    (he : e ≤ 1/1000) (tiny : d ≤ 1/10^8) :
    d*(s/(151/100)+π/3)+2*e < (20001:ℝ)/10^7 := by
  have q : s/(151/100)+π/3 ≤ 2 := by linarith [Real.pi_lt_d2]
  linarith [mul_le_mul_of_nonneg_left q hd]

theorem spectrumWidth {l u b : ℝ} (width : u-l ≤ 1835843/10^9)
    (h : b ≤ 24/10^8) : (u+b)-(l-b) < 184/100000 := by linarith

end ProbeClock

#print axioms ProbeClock.productBound
#print axioms ProbeClock.mixedUpper
#print axioms ProbeClock.mixedLower
#print axioms ProbeClock.squareRootWindow
#print axioms ProbeClock.bendProduct
#print axioms ProbeClock.bendInterval
#print axioms ProbeClock.spectralAngle
#print axioms ProbeClock.idealScore
#print axioms ProbeClock.robustScore
#print axioms ProbeClock.allBins
#print axioms ProbeClock.separable
#print axioms ProbeClock.decision
#print axioms ProbeClock.peak
#print axioms ProbeClock.forceCost
#print axioms ProbeClock.reflection
#print axioms ProbeClock.signedInterval
#print axioms ProbeClock.readError
#print axioms ProbeClock.logTail
#print axioms ProbeClock.filterCost
#print axioms ProbeClock.inverseMinor
#print axioms ProbeClock.averageCos
#print axioms ProbeClock.unobserved
#print axioms ProbeClock.shiftedClock
#print axioms ProbeClock.spectrumWidth
