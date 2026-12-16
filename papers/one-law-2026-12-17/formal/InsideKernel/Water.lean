import Mathlib

/-!
# Water with light going in

A worked example of the law's one sentence, "nothing is ever less than nothing", on something alive. Light goes into a vessel of water
at the front and comes out, weaker, at the back. The cells in it live on the light they see. A pump takes the same share of the water
away at all times. Nobody inside has a count of cells, a length or a unit of light. What they have is this.

* The reading `b` says how many times over the light gets weaker on its way. Two waters in a row multiply what they let through, so
  this is the number that adds.
* Light is counted the same way. It goes in at `u` and comes out at `u - b`.
* A cell in light `x` earns `p x`, and that is never less than nothing. The pump takes `D`.

Then only the two ends count, and two bounds follow with no number fitted: no return, and no fall, is faster than the pump. Both were
tested on living water in `patterns/CYANO.md`, and both were broken there. So the reading was not the crowd alone, and something quicker
moved as well. The last theorem says why a law that knows only of an edge can be right all the same, if the edge is near. The law of
growth itself is textbook.
-/

open MeasureTheory intervalIntegral

namespace InsideKernel.Reconstruction

/-- What a water with the reading `b` gains: all that its cells earn, from the light that comes out to the light that goes in, less what
the pump takes. -/
noncomputable def water (p : ℝ → ℝ) (D u b : ℝ) : ℝ := (∫ x in (u - b)..u, p x) - D * b

/-- **Only the two ends count.** There is one worth of light, the same at the front and at the back, and what the water gains is the
worth of what goes in less the worth of what comes out. So it rests exactly where the two ends are worth the same. -/
theorem only_the_ends_count {p : ℝ → ℝ} (hp : Continuous p) (D : ℝ) :
    ∃ worth : ℝ → ℝ, ∀ u b, water p D u b = worth u - worth (u - b) := by
  refine ⟨fun x => (∫ t in (0 : ℝ)..x, p t) - D * x, fun u b => ?_⟩
  have cut := integral_interval_sub_left (μ := volume) (hp.intervalIntegrable 0 u) (hp.intervalIntegrable 0 (u - b))
  simp only [water]
  rw [← cut]
  ring

/-- **What a flush tells.** Take a little away, and the gain changes by what the last cell before the far wall earns, less the pump. So
the rate at which the water returns is the pump less what that last cell earns. -/
theorem flush_tells {p : ℝ → ℝ} (hp : Continuous p) (D u b : ℝ) : HasDerivAt (water p D u) (p (u - b) - D) b := by
  have far : HasDerivAt (fun z => ∫ x in z..u, p x) (-p (u - b)) (u - b) :=
    integral_hasDerivAt_left (hp.intervalIntegrable _ _) (hp.stronglyMeasurableAtFilter _ _) hp.continuousAt
  have back : HasDerivAt (fun b : ℝ => u - b) (-1) b := by simpa using (hasDerivAt_id b).const_sub u
  have one := far.comp b back
  have two := one.sub ((hasDerivAt_id b).const_mul D)
  convert two using 1
  · rfl
  · ring

/-- **No return is faster than the pump.** A cell never earns less than nothing, so the rate of return is never more than the pump. -/
theorem no_return_faster_than_the_pump {p : ℝ → ℝ} (hp : Continuous p) (nothing : ∀ x, 0 ≤ p x) (D u b : ℝ) :
    -deriv (water p D u) b ≤ D := by
  rw [(flush_tells hp D u b).deriv]
  linarith [nothing (u - b)]

/-- **The edge is where the last cell just breaks even.** Turn up the light until the water has only one reading left at which it could
rest, the one at which it gains most. There the rate of return is nothing, and the last cell before the far wall earns just what the
pump takes. -/
theorem edge_breaks_even {p : ℝ → ℝ} (hp : Continuous p) {D u b : ℝ} (most : IsLocalMax (water p D u) b) : p (u - b) = D := by
  have := most.hasDerivAt_eq_zero (flush_tells hp D u b)
  linarith

/-- **No fall is faster than the pump.** Cells leave only through the pump, and none earns less than nothing. Then what is left after
a time `t` is at least what the pump alone would have left. Water that clears faster than this loses cells, or their colour, in
some other way. -/
theorem no_fall_faster_than_the_pump {y e : ℝ → ℝ} {D : ℝ} (road : ∀ t, HasDerivAt y (y t * (e t - D)) t)
    (nothing : ∀ t, 0 ≤ e t) (here : ∀ t, 0 ≤ y t) {t : ℝ} (ht : 0 ≤ t) : y 0 * Real.exp (-(D * t)) ≤ y t := by
  have rise : ∀ s, HasDerivAt (fun s => y s * Real.exp (D * s)) (y s * e s * Real.exp (D * s)) s := by
    intro s
    have clock : HasDerivAt (fun s => Real.exp (D * s)) (Real.exp (D * s) * D) s := by
      simpa using ((hasDerivAt_id s).const_mul D).exp
    convert (road s).mul clock using 1
    ring
  have up : Monotone fun s => y s * Real.exp (D * s) :=
    monotone_of_deriv_nonneg (fun s => (rise s).differentiableAt) fun s => by
      rw [(rise s).deriv]
      exact mul_nonneg (mul_nonneg (here s) (nothing s)) (Real.exp_pos _).le
  have h := up ht
  simp only [mul_zero, Real.exp_zero, mul_one] at h
  rw [Real.exp_neg, ← div_eq_mul_inv, div_le_iff₀ (Real.exp_pos _)]
  exact h

/-- **Near an edge one number is enough.** A thing that was pushed a little has many ways back, each with a pace of its own. One of
them is slow. All the others are at least as quick as `g`. Then there is a time after which what is left is the slow way alone, as
nearly as you like. That time does not depend on how slow the slow way is. An edge is where the slow way stands still. So the
nearer the edge, the less of the slow way is over by the time that all else is forgotten, and there a law can be right that knows of
nothing but the edge. -/
theorem near_an_edge_one_number_is_enough {ι : Type*} (ways : Finset ι) (share pace : ι → ℝ) {g : ℝ} (hg : 0 < g)
    (quick : ∀ i ∈ ways, g ≤ pace i) {ε : ℝ} (hε : 0 < ε) :
    ∃ T : ℝ, 0 ≤ T ∧ ∀ most slow t : ℝ, T ≤ t →
      |(most * Real.exp (-slow * t) + ∑ i ∈ ways, share i * Real.exp (-pace i * t)) - most * Real.exp (-slow * t)| ≤ ε := by
  have C0 : 0 ≤ ∑ i ∈ ways, |share i| := Finset.sum_nonneg fun i _ => abs_nonneg _
  generalize hC : ∑ i ∈ ways, |share i| = C at C0
  refine ⟨max 0 (Real.log ((C + 1) / ε) / g), le_max_left _ _, fun most slow t ht => ?_⟩
  have t0 : 0 ≤ t := (le_max_left _ _).trans ht
  have t1 : Real.log ((C + 1) / ε) ≤ t * g := (div_le_iff₀ hg).mp ((le_max_right _ _).trans ht)
  have small : Real.exp (-g * t) ≤ ε / (C + 1) := by
    rw [← Real.exp_log (show 0 < ε / (C + 1) by positivity), Real.exp_le_exp, ← inv_div, Real.log_inv]
    linarith
  rw [add_sub_cancel_left]
  calc |∑ i ∈ ways, share i * Real.exp (-pace i * t)|
      ≤ ∑ i ∈ ways, |share i * Real.exp (-pace i * t)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ ways, |share i| * Real.exp (-g * t) := Finset.sum_le_sum fun i hi => by
        rw [abs_mul, abs_of_pos (Real.exp_pos _)]
        exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (by nlinarith [quick i hi])) (abs_nonneg _)
    _ = C * Real.exp (-g * t) := by rw [← Finset.sum_mul, hC]
    _ ≤ (C + 1) * (ε / (C + 1)) := mul_le_mul (by linarith) small (Real.exp_pos _).le (by linarith)
    _ = ε := by field_simp

end InsideKernel.Reconstruction
