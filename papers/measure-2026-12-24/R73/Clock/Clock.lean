import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Set Finset Real
namespace LocalClock

-- Dirichlet boundary conditions a(0) = a(D+1) = 0.
theorem sineStep (x θ c : ℝ) :
    c * sin (x - θ) + c * sin (x + θ) = 2 * cos θ * (c * sin x) := by
  rw [sin_sub, sin_add]
  ring

theorem neighbourOverlap (a : ℕ → ℝ) (D : ℕ) (θ : ℝ)
    (h₀ : a 0 = 0) (hD : a (D+1) = 0)
    (hn : ∑ j ∈ range D, a (j+1)^2 = 1)
    (hs : ∀ j < D, a j + a (j+2) = 2 * cos θ * a (j+1)) :
    ∑ j ∈ range D, a j * a (j+1) = cos θ := by
  let b := fun j => a j * a (j+1)
  have he : ∑ j ∈ range D, b (j+1) = ∑ j ∈ range D, b j := by
    have ht := (sum_range_succ' b D).symm.trans (sum_range_succ b D)
    simpa [b, h₀, hD] using ht
  have hx : ∑ j ∈ range D, (b j + b (j+1)) =
      ∑ j ∈ range D, 2 * cos θ * a (j+1)^2 := by
    apply sum_congr rfl
    intro j hj
    dsimp [b]
    linear_combination a (j+1) * hs j (mem_range.mp hj)
  rw [sum_add_distrib, he, ← Finset.mul_sum, hn] at hx
  change ∑ j ∈ range D, b j = cos θ
  linarith

theorem phaseConcentration (θ overlap variance : ℝ) (ho : overlap = cos θ)
    (hd : 16 * variance ≤ 2 - 2 * overlap) :
    variance ≤ (θ/4)^2 := by
  rw [ho] at hd
  linarith [Real.one_sub_sq_div_two_le_cos (x := θ)]

theorem phaseChord (d : ℝ) (hd : 0 ≤ d) (hu : d ≤ 1/2) :
    (4*d)^2 ≤ (2 * sin (π*d))^2 := by
  have ht := Real.le_sin_mul (x := 2*d) (by linarith) (by linarith)
  rw [show π / 2 * (2*d) = π*d by ring] at ht
  exact pow_le_pow_left₀ (by linarith) (by linarith) 2

theorem timing (r δ x : ℝ) (hr : |r-1| ≤ 1/8192) (hd : |δ| ≤ 1/8192)
    (hx : 0 ≤ x) (hu : x ≤ 1) :
    |δ + r*x - x| ≤ 1/4096 := by
  rw [show δ + r*x - x = δ+(r-1)*x by ring]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_of_nonneg hx]
  nlinarith

theorem slotOrder (a b x y : ℝ) (hab : a+1/512 ≤ b)
    (hx : x ≤ a+3/4096) (hy : b-3/4096 ≤ y) : x+1/2048 ≤ y := by
  linarith

theorem areaMatched (speed rate bias : ℝ) (h : speed ≠ 0)
    (hr : rate = speed * (1+bias)) :
    rate / speed = 1 + bias := by
  rw [hr]
  field_simp

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

-- Apply to the reference state pulled back by the exact autonomous evolution.
theorem clockComparison {ι : Type*} (gates : Finset ι)
    (path : ℝ → E) (res : ℝ → ι → E) (cost : ι → ℝ) (T : ℝ) (hT : 0 ≤ T)
    (hp : ∀ x ∈ Icc 0 T, HasDerivAt path (∑ j ∈ gates, res x j) x)
    (hb : ∀ x ∈ Ico 0 T, ∀ j ∈ gates, ‖res x j‖ ≤ cost j) :
    ‖path T - path 0‖ ≤ (∑ j ∈ gates, cost j) * T := by
  have hd : ∀ x ∈ Ico 0 T, ‖∑ j ∈ gates, res x j‖ ≤ ∑ j ∈ gates, cost j := by
    intro x hx
    exact (norm_sum_le _ _).trans (sum_le_sum (hb x hx))
  simpa using norm_image_sub_le_of_norm_deriv_le_segment'
    (fun x hx => (hp x hx).hasDerivWithinAt) hd T (right_mem_Icc.mpr hT)

omit [NormedSpace ℝ E] in
theorem badProjection (A : E → E) (u v : E) (a b : ℝ)
    (hA : ∀ x y, ‖A x - A y‖ ≤ ‖x-y‖)
    (du : ‖u-v‖ ≤ a) (dv : ‖A v‖ ≤ b) : ‖A u‖ ≤ a+b := by
  linarith [hA u v, norm_sub_norm_le (A u) (A v)]

theorem finalRisk (x b c d : ℝ) (hx : 0 ≤ x) (he : x ≤ b+c+d)
    (hb : b ≤ 18/10^9) (hc : c ≤ 1/(2*10^9)) (hd : d ≤ 1/10^9) :
    x^2 < 4/10^16 := by
  have h : x ≤ 39/(2*10^9) := by linarith
  nlinarith

theorem readyConditional (bad ready : ℝ) (hb : bad ≤ 4/10^16)
    (hr : 1/2 ≤ ready) : bad / ready ≤ 8/10^16 := by
  rw [div_le_iff₀ (by linarith : 0 < ready)]
  linarith

theorem expansionClock (z H V τ : ℝ) (hv : 0 < V)
    (ht : 0 ≤ τ) (hh : 0 ≤ H) : -τ/4 ≤ -τ/4 + τ*z^2*H/V := by
  have hp := div_nonneg (mul_nonneg (mul_nonneg ht (sq_nonneg z)) hh) hv.le
  linarith

theorem boundedPilot (r e m L ρ b : ℝ) (hr : 0 ≤ r)
    (he : |e| ≤ m) (hL : 0 ≤ L) (hρ : 0 ≤ ρ) (hb : 0 ≤ b) :
    r * (1+e) * L * ρ * b ≤ r * (1+m) * L * ρ * b := by
  have h : 1+e ≤ 1+m := by linarith [le_abs_self e]
  exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left h hr) hL) hρ) hb

theorem flagSeparation (gap plus minus a b e : ℝ)
    (h : gap ≤ a-b) (h₁ : |plus-a| ≤ e) (h₂ : |minus-b| ≤ e) :
    gap - 2*e ≤ plus-minus := by
  linarith [(abs_le.mp h₁).1, (abs_le.mp h₂).2]

theorem levels (D : ℕ) (gap : ℝ)
    (h : 63439/100000 - 2/10^8 ≤ gap) (hu : gap ≤ 2*π*((D:ℝ)-1)/8192) :
    829 ≤ D := by
  by_contra hn
  have hD : D ≤ 828 := by omega
  have hR : (D:ℝ) ≤ 828 := by exact_mod_cast hD
  linarith [mul_le_mul_of_nonneg_left hR pi_pos.le, Real.pi_lt_d4]

theorem sourceShift (z H C V τ : ℝ) :
    (-τ/4 + τ*z^2*(H+C)/V) - (-τ/4 + τ*z^2*H/V) = τ*z^2*C/V := by
  ring

end LocalClock

#print axioms LocalClock.sineStep
#print axioms LocalClock.neighbourOverlap
#print axioms LocalClock.phaseConcentration
#print axioms LocalClock.phaseChord
#print axioms LocalClock.timing
#print axioms LocalClock.slotOrder
#print axioms LocalClock.areaMatched
#print axioms LocalClock.clockComparison
#print axioms LocalClock.badProjection
#print axioms LocalClock.finalRisk
#print axioms LocalClock.readyConditional
#print axioms LocalClock.expansionClock
#print axioms LocalClock.boundedPilot
#print axioms LocalClock.flagSeparation
#print axioms LocalClock.levels
#print axioms LocalClock.sourceShift

