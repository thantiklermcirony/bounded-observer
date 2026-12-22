import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Let x = log a and F = dt/dx. For a rotor with rate proportional to exp(-k x),
equality of the two time readings at all origins and positive widths selects
a single expansion law up to normalization. The case k = 3 is dust scaling.
-/

open Set MeasureTheory Filter Topology

namespace Mirror

/-- Future time equals past displacement per current rate. -/
def Matched (k : ℝ) (F : ℝ → ℝ) : Prop :=
  ∀ x d : ℝ, 0 < d →
    (∫ u in (0 : ℝ)..d, F (x + u)) = ∫ u in (0 : ℝ)..d, Real.exp (k * u) * F (x - u)

/-- Differentiate in the width. Only continuity of the time density is needed. -/
theorem endpoints {k : ℝ} {F : ℝ → ℝ} (cf : Continuous F) (hm : Matched k F)
    (x d : ℝ) (hd : 0 < d) : F (x + d) = Real.exp (k * d) * F (x - d) := by
  have cl : Continuous (fun u => F (x + u)) :=
    cf.comp (continuous_const.add continuous_id)
  have cr : Continuous (fun u => Real.exp (k * u) * F (x - u)) :=
    (continuous_const.mul continuous_id).rexp.mul
      (cf.comp (continuous_const.sub continuous_id))
  have dl := intervalIntegral.integral_hasDerivAt_right (cl.intervalIntegrable 0 d)
    (cl.stronglyMeasurableAtFilter _ _) cl.continuousAt
  have dr := intervalIntegral.integral_hasDerivAt_right (cr.intervalIntegrable 0 d)
    (cr.stronglyMeasurableAtFilter _ _) cr.continuousAt
  exact dl.unique (dr.congr_of_eventuallyEq ((eventually_gt_nhds hd).mono (hm x)))

/-- Any pair of distinct log scales are endpoints of a window about their midpoint. -/
theorem midpoint {k : ℝ} {F : ℝ → ℝ} (cf : Continuous F) (hm : Matched k F)
    {a b : ℝ} (hab : a < b) :
    F b * Real.exp (k * a / 2) = F a * Real.exp (k * b / 2) := by
  have h := endpoints cf hm ((a + b) / 2) ((b - a) / 2) (by linarith)
  rw [show (a + b) / 2 + (b - a) / 2 = b by ring,
      show (a + b) / 2 - (b - a) / 2 = a by ring] at h
  rw [h, mul_comm _ (F a), mul_assoc, ← Real.exp_add]
  congr 2
  ring

/-- Universal agreement fixes the full density, including its normalization at zero. -/
theorem forced {k : ℝ} {F : ℝ → ℝ} (cf : Continuous F) (hm : Matched k F)
    (x : ℝ) : F x = F 0 * Real.exp (k * x / 2) := by
  rcases lt_trichotomy x 0 with hx | hx | hx
  · simpa using (midpoint cf hm hx).symm
  · simp [hx]
  · simpa using midpoint cf hm hx

/-- The converse holds pointwise, before any integration. -/
theorem exponential_match (k C : ℝ) : Matched k (fun x => C * Real.exp (k * x / 2)) := by
  intro x d _
  apply intervalIntegral.integral_congr
  intro u _
  dsimp only
  rw [mul_left_comm _ C, ← Real.exp_add]
  congr 2
  ring

/-- With k = 3, exact agreement at every origin and width is equivalent to
dust scaling of the inverse Hubble rate as a function of log scale. -/
theorem dust_iff {F : ℝ → ℝ} (cf : Continuous F) (pos : ∀ x, 0 < F x) :
    Matched 3 F ↔ ∃ C : ℝ, 0 < C ∧ ∀ x, F x = C * Real.exp (3 * x / 2) := by
  constructor
  · exact fun hm => ⟨F 0, pos 0, forced cf hm⟩
  · rintro ⟨C, _, h⟩
    rw [show F = (fun x => C * Real.exp (3 * x / 2)) from funext h]
    exact exponential_match 3 C

/-- Conservation of the free rotor charge in proper time. -/
theorem conserved {a p H : ℝ → ℝ} {s t : ℝ}
    (ha : ∀ u ∈ uIcc s t, HasDerivAt a (H u * a u) u)
    (hp : ∀ u ∈ uIcc s t, HasDerivAt p (-(3 * H u * p u)) u) :
    a t ^ 3 * p t = a s ^ 3 * p s := by
  have hz : ∀ u ∈ uIcc s t, HasDerivAt (fun v => a v ^ 3 * p v) (0 : ℝ) u := by
    intro u hu
    convert ((ha u hu).pow 3).mul (hp u hu) using 1
    simp only [Pi.pow_apply]
    ring
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f' := fun _ => (0 : ℝ)) hz intervalIntegrable_const
  rw [intervalIntegral.integral_zero] at h
  exact sub_eq_zero.mp h.symm

/-- The same charge in log scale implies the precise past-to-present rate factor. -/
theorem past_rate {p : ℝ → ℝ} {x u : ℝ}
    (h : Real.exp (x - u) ^ 3 * p (x - u) = Real.exp x ^ 3 * p x) :
    p (x - u) = Real.exp (3 * u) * p x := by
  have cube (z : ℝ) : Real.exp z ^ 3 = Real.exp (3 * z) := by
    simpa using (Real.exp_natCast_mul 3 z).symm
  apply mul_left_cancel₀ (pow_ne_zero 3 (Real.exp_ne_zero (x - u)))
  rw [h, ← mul_assoc, cube (x - u), ← Real.exp_add,
    show 3 * (x - u) + 3 * u = 3 * x by ring, cube x]

/-- Use unwrapped displacement. A zero present rate cannot serve as the divisor. -/
theorem past_ratio {p : ℝ → ℝ} (F : ℝ → ℝ) (x d : ℝ) (hp : p x ≠ 0)
    (charge : ∀ y, Real.exp y ^ 3 * p y = Real.exp x ^ 3 * p x) :
    (∫ y in x - d..x, p y * F y) / p x =
      ∫ u in (0 : ℝ)..d, Real.exp (3 * u) * F (x - u) := by
  have h := intervalIntegral.integral_comp_sub_left (a := 0) (b := d)
    (fun y => p y * F y) x
  rw [sub_zero] at h
  rw [← h, ← intervalIntegral.integral_div]
  apply intervalIntegral.integral_congr
  intro u _
  dsimp only
  rw [div_eq_iff hp, past_rate (charge (x - u))]
  ring

/-- Past rotor displacement per present rate gives the exact next interval
at every log scale and positive width if and only if the expansion has dust scaling. -/
theorem rotor_iff_dust {F p : ℝ → ℝ} (cf : Continuous F) (pos : ∀ x, 0 < F x)
    (hp : ∀ x, p x ≠ 0)
    (charge : ∀ x y, Real.exp y ^ 3 * p y = Real.exp x ^ 3 * p x) :
    (∀ x d : ℝ, 0 < d →
      (∫ y in x..x + d, F y) = (∫ y in x - d..x, p y * F y) / p x) ↔
      ∃ C : ℝ, 0 < C ∧ ∀ x, F x = C * Real.exp (3 * x / 2) := by
  rw [← dust_iff cf pos]
  unfold Matched
  apply forall_congr'
  intro x
  apply forall_congr'
  intro d
  rw [past_ratio F x d (hp x) (charge x),
    intervalIntegral.integral_comp_add_left F x, add_zero]

end Mirror

#print axioms Mirror.endpoints
#print axioms Mirror.midpoint
#print axioms Mirror.forced
#print axioms Mirror.exponential_match
#print axioms Mirror.dust_iff
#print axioms Mirror.conserved
#print axioms Mirror.past_rate
#print axioms Mirror.past_ratio
#print axioms Mirror.rotor_iff_dust
