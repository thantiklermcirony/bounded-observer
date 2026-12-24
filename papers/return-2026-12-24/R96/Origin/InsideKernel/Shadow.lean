import InsideKernel.Cut
import Mathlib.Analysis.SpecialFunctions.Artanh
import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv

/-!
# What every shadow keeps

We never see a record. We see a number that comes from it: the length of a shadow, the ratio of two lights on a
sensor, the odds of an answer. Change the sensor and every such number changes. What stays?

**Four shadows give the loop value.** `four_shadows`: let a record of two numbers take the same step `g` again and
again, and look at it through any lens `h` at all. From four readings in a row, one combination always comes out
the same: `(trace g) ^ 2 / det g`. The lens drops out, and so does the start. For a step that keeps the whole
(`det g = 1`) it is the square of the loop value `W`.

**And its size says what is going on.** `ceiling_iff`, `what_four_shadows_say`: below 4 there is nothing to settle on,
at 4 is the edge, above 4 there is a ceiling.

**UHL and SIH are one law with two signs.** `steps_put`: steps add as `(a + b) / (1 + k a b)`.
* `k = 1`, the Universal Hyperbolic Law: `uhl_inside`, `uhl_never`, `uhl_adds`. A ceiling, and no finite number of
  steps gets there.
* `k = -1`, the Singularity Inversion Hypothesis: `sih_adds`, `sih_runs_away`, `sih_nothing_happens`. The number runs
  off to infinity in a finite time, the record behind it only turns, and the number comes back from the other side.
* `same_law_upside_down`: the number and its inverse obey the same law.
* `quarter_turn`: a quarter turn of time carries one into the other.
* `adding_is_growing`: whatever adds by the law also grows by it, with the same sign.
* `one_stone_both_laws`: a stone thrown up through air obeys the minus law going up and the plus law coming down.
* `sign_from_shadows`: four readings tell which of the two it is.

**When is an infinity real?** `runaway_is_zero`: the answer of a bounded record can only run away where its loop count
is zero, that is, where something comes back exactly as it went.
-/

namespace InsideKernel.Reconstruction

open Matrix

/-! ## Four shadows -/

section Four

variable {K : Type*} [Field K]

/-- What is seen of a record of two numbers: their ratio. -/
def shadow (ψ : Fin 2 → K) : K := ψ 0 / ψ 1

/-- One combination of four readings in a row. Geometers call it a cross-ratio. -/
def four (x₀ x₁ x₂ x₃ : K) : K := (x₂ - x₀) * (x₃ - x₁) / ((x₁ - x₀) * (x₃ - x₂))

/-- How far two records are from casting the same shadow. -/
def across (ψ φ : Fin 2 → K) : K := ψ 0 * φ 1 - φ 0 * ψ 1

theorem shadow_sub {ψ φ : Fin 2 → K} (h : ψ 1 ≠ 0) (h' : φ 1 ≠ 0) :
    shadow ψ - shadow φ = across ψ φ / (ψ 1 * φ 1) := by
  rw [shadow, shadow, across, div_sub_div _ _ h h']
  ring

theorem across_mulVec (g : Matrix (Fin 2) (Fin 2) K) (ψ φ : Fin 2 → K) :
    across (g *ᵥ ψ) (g *ᵥ φ) = g.det * across ψ φ := by
  simp only [across, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.det_fin_two]
  ring

theorem across_twice (g : Matrix (Fin 2) (Fin 2) K) (ψ : Fin 2 → K) :
    across (g *ᵥ (g *ᵥ ψ)) ψ = g.trace * across (g *ᵥ ψ) ψ := by
  simp only [across, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.trace_fin_two]
  ring

/-- **What every shadow keeps.** A record of two numbers takes the same step `g` again and again. We see its
shadow through a lens `h`, and know neither the lens nor the start. Four readings in a row give the square of the
trace of `g` over its determinant, whatever the lens and whatever the start. -/
theorem four_shadows (g h : Matrix (Fin 2) (Fin 2) K) (hg : g.det ≠ 0) (hh : h.det ≠ 0) (ψ : ℕ → Fin 2 → K)
    (move : ∀ i, ψ (i + 1) = g *ᵥ ψ i) (bottom : ∀ i < 4, (h *ᵥ ψ i) 1 ≠ 0)
    (moves : shadow (h *ᵥ ψ 1) ≠ shadow (h *ᵥ ψ 0)) :
    four (shadow (h *ᵥ ψ 0)) (shadow (h *ᵥ ψ 1)) (shadow (h *ᵥ ψ 2)) (shadow (h *ᵥ ψ 3))
      = g.trace ^ 2 / g.det := by
  have b0 := bottom 0 (by norm_num)
  have b1 := bottom 1 (by norm_num)
  have b2 := bottom 2 (by norm_num)
  have b3 := bottom 3 (by norm_num)
  set c := across (ψ 1) (ψ 0) with hc
  have e10 : across (h *ᵥ ψ 1) (h *ᵥ ψ 0) = h.det * c := across_mulVec _ _ _
  have c0 : c ≠ 0 := fun hz => moves (by
    have := shadow_sub b1 b0
    rw [e10, hz, mul_zero, zero_div] at this
    exact sub_eq_zero.mp this)
  have e20 : across (h *ᵥ ψ 2) (h *ᵥ ψ 0) = h.det * (g.trace * c) := by
    rw [across_mulVec, move 1, hc, move 0, across_twice]
  have e21 : across (ψ 2) (ψ 1) = g.det * c := by
    rw [move 1, hc]
    conv_lhs => rw [show ψ 1 = g *ᵥ ψ 0 from move 0]
    rw [across_mulVec, ← move 0]
  have e31 : across (h *ᵥ ψ 3) (h *ᵥ ψ 1) = h.det * (g.det * (g.trace * c)) := by
    rw [across_mulVec, move 2]
    conv_lhs => rw [show ψ 1 = g *ᵥ ψ 0 from move 0]
    rw [across_mulVec, move 1, hc, move 0, across_twice]
  have e32 : across (h *ᵥ ψ 3) (h *ᵥ ψ 2) = h.det * (g.det * (g.det * c)) := by
    rw [across_mulVec, move 2]
    conv_lhs => rw [show ψ 2 = g *ᵥ ψ 1 from move 1]
    rw [across_mulVec, ← move 1, e21]
  rw [four, shadow_sub b2 b0, shadow_sub b3 b1, shadow_sub b1 b0, shadow_sub b3 b2, e10, e20, e31, e32]
  field_simp

end Four

/-! ## What the number says -/

section Ceiling

/-- **Is there anything to settle on?** A step has a direction that it keeps if and only if the square of its
trace reaches four times its determinant. -/
theorem ceiling_iff (g : Matrix (Fin 2) (Fin 2) ℝ) :
    (∃ v ≠ 0, ∃ t : ℝ, g *ᵥ v = t • v) ↔ 4 * g.det ≤ g.trace ^ 2 := by
  have key : ∀ t : ℝ, (g - t • (1 : Matrix (Fin 2) (Fin 2) ℝ)).det = t ^ 2 - g.trace * t + g.det := fun t => by
    simp [Matrix.det_fin_two, Matrix.trace_fin_two]
    ring
  have turn : ∀ (v : Fin 2 → ℝ) (t : ℝ), g *ᵥ v = t • v ↔ (g - t • (1 : Matrix (Fin 2) (Fin 2) ℝ)) *ᵥ v = 0 :=
    fun v t => by rw [Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, sub_eq_zero]
  constructor
  · rintro ⟨v, hv, t, h⟩
    have h0 := Matrix.exists_mulVec_eq_zero_iff.mp ⟨v, hv, (turn v t).mp h⟩
    rw [key] at h0
    nlinarith [sq_nonneg (2 * t - g.trace)]
  · intro h
    set s := √(g.trace ^ 2 - 4 * g.det)
    have hs : s * s = g.trace ^ 2 - 4 * g.det := Real.mul_self_sqrt (by linarith)
    have h0 : (g - ((g.trace + s) / 2) • (1 : Matrix (Fin 2) (Fin 2) ℝ)).det = 0 := by
      rw [key]; linear_combination (1 / 4) * hs
    obtain ⟨v, hv, h1⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr h0
    exact ⟨v, hv, _, (turn v _).mpr h1⟩

/-- **Four readings, no knowledge of the sensor, one answer.** If the combination of four shadows is below 4, the
step keeps no direction: whatever is being watched has nothing to settle on. If it is 4 or more, it has. -/
theorem what_four_shadows_say (g h : Matrix (Fin 2) (Fin 2) ℝ) (hg : 0 < g.det) (hh : h.det ≠ 0)
    (ψ : ℕ → Fin 2 → ℝ) (move : ∀ i, ψ (i + 1) = g *ᵥ ψ i) (bottom : ∀ i < 4, (h *ᵥ ψ i) 1 ≠ 0)
    (moves : shadow (h *ᵥ ψ 1) ≠ shadow (h *ᵥ ψ 0)) :
    4 ≤ four (shadow (h *ᵥ ψ 0)) (shadow (h *ᵥ ψ 1)) (shadow (h *ᵥ ψ 2)) (shadow (h *ᵥ ψ 3))
      ↔ ∃ v ≠ 0, ∃ t : ℝ, g *ᵥ v = t • v := by
  rw [four_shadows g h hg.ne' hh ψ move bottom moves, ceiling_iff, le_div_iff₀ hg]

end Ceiling

/-! ## One law, two signs -/

section OneLaw

/-- How two steps add up. `k` is the sign of the law. -/
noncomputable def put (k a b : ℝ) : ℝ := (a + b) / (1 + k * a * b)

/-- One step, as it acts on the record of two numbers behind the ratio. -/
def stepBy (k b : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![1, b; k * b, 1]

/-- **The law of adding steps is only the shadow of two steps made one after the other.** -/
theorem steps_put {k a b : ℝ} (h : 1 + k * a * b ≠ 0) :
    stepBy k a * stepBy k b = (1 + k * a * b) • stepBy k (put k a b) := by
  have e : (1 + k * a * b) * put k a b = a + b := mul_div_cancel₀ _ h
  ext i j
  fin_cases i <;> fin_cases j <;> simp [stepBy, Matrix.mul_apply, Fin.sum_univ_two]
  · ring
  · linear_combination -e
  · linear_combination -k * e
  · ring

theorem stepBy_trace (k b : ℝ) : (stepBy k b).trace = 2 := by
  simp [stepBy, Matrix.trace_fin_two]; norm_num

theorem stepBy_det (k b : ℝ) : (stepBy k b).det = 1 - k * b ^ 2 := by
  simp [stepBy, Matrix.det_fin_two]; ring

/-- **The sign can be read off.** Four readings of the same step give a number below 4 if the sign is minus, 4 if
there is no sign, and above 4 if it is plus. -/
theorem sign_from_shadows {k b : ℝ} (hb : b ≠ 0) (hd : 0 < 1 - k * b ^ 2) (h : Matrix (Fin 2) (Fin 2) ℝ)
    (hh : h.det ≠ 0) (ψ : ℕ → Fin 2 → ℝ) (move : ∀ i, ψ (i + 1) = stepBy k b *ᵥ ψ i)
    (bottom : ∀ i < 4, (h *ᵥ ψ i) 1 ≠ 0) (moves : shadow (h *ᵥ ψ 1) ≠ shadow (h *ᵥ ψ 0)) :
    let w := four (shadow (h *ᵥ ψ 0)) (shadow (h *ᵥ ψ 1)) (shadow (h *ᵥ ψ 2)) (shadow (h *ᵥ ψ 3))
    (w < 4 ↔ k < 0) ∧ (w = 4 ↔ k = 0) ∧ (4 < w ↔ 0 < k) := by
  have hd' : (stepBy k b).det ≠ 0 := by rw [stepBy_det]; exact hd.ne'
  have hb2 : 0 < b ^ 2 := by positivity
  intro w
  have hw : w = 4 / (1 - k * b ^ 2) := by
    change four _ _ _ _ = _
    rw [four_shadows _ h hd' hh ψ move bottom moves, stepBy_trace, stepBy_det]; norm_num
  rw [hw]
  refine ⟨?_, ?_, ?_⟩
  · rw [div_lt_iff₀ hd]
    exact ⟨fun h1 => by nlinarith, fun h1 => by nlinarith⟩
  · rw [div_eq_iff hd.ne']
    exact ⟨fun h1 => by
      have h2 : k * b ^ 2 = 0 := by linarith
      exact (mul_eq_zero.mp h2).resolve_right hb2.ne', fun h1 => by rw [h1]; ring⟩
  · rw [lt_div_iff₀ hd]
    exact ⟨fun h1 => by nlinarith, fun h1 => by nlinarith⟩

/-! ### Plus: the Universal Hyperbolic Law -/

/-- Two steps that stay under the ceiling stay under it together. -/
theorem uhl_inside {a b : ℝ} (ha : |a| < 1) (hb : |b| < 1) : |put 1 a b| < 1 := by
  obtain ⟨a1, a2⟩ := abs_lt.mp ha
  obtain ⟨b1, b2⟩ := abs_lt.mp hb
  have pos : 0 < 1 + 1 * a * b := by nlinarith
  rw [put, abs_lt]
  exact ⟨by rw [lt_div_iff₀ pos]; nlinarith, by rw [div_lt_iff₀ pos]; nlinarith⟩

/-- **Certainty is never reached.** However many steps are made, the sum stays under the ceiling. -/
theorem uhl_never (l : List ℝ) (h : ∀ b ∈ l, |b| < 1) : |l.foldr (put 1) 0| < 1 := by
  induction l with
  | nil => simp
  | cons a l ih =>
    exact uhl_inside (h a (by simp)) (ih fun b hb => h b (by simp [hb]))

/-- In the right measure, the steps simply add. -/
theorem uhl_adds {a b : ℝ} (ha : |a| < 1) (hb : |b| < 1) :
    Real.artanh (put 1 a b) = Real.artanh a + Real.artanh b := by
  obtain ⟨a1, a2⟩ := abs_lt.mp ha
  obtain ⟨b1, b2⟩ := abs_lt.mp hb
  have pos : 0 < 1 + a * b := by nlinarith
  have hp := abs_lt.mp (uhl_inside ha hb)
  rw [Real.artanh_eq_half_log ⟨hp.1.le, hp.2.le⟩, Real.artanh_eq_half_log ⟨a1.le, a2.le⟩,
    Real.artanh_eq_half_log ⟨b1.le, b2.le⟩, ← mul_add,
    ← Real.log_mul (by have : 0 < (1 + a) / (1 - a) := div_pos (by linarith) (by linarith)
                       exact this.ne')
      (by have : 0 < (1 + b) / (1 - b) := div_pos (by linarith) (by linarith)
          exact this.ne')]
  congr 2
  have h1 : (1 - a) ≠ 0 := by linarith
  have h2 : (1 - b) ≠ 0 := by linarith
  have h3 : (1 + a * b - (a + b)) ≠ 0 := by
    have : 0 < (1 - a) * (1 - b) := mul_pos (by linarith) (by linarith)
    nlinarith
  rw [put, one_mul]
  have e1 : 1 + (a + b) / (1 + a * b) = (1 + a * b + (a + b)) / (1 + a * b) := by field_simp
  have e2 : 1 - (a + b) / (1 + a * b) = (1 + a * b - (a + b)) / (1 + a * b) := by field_simp
  rw [e1, e2, div_div_div_cancel_right₀ pos.ne', div_mul_div_comm, div_eq_div_iff h3 (mul_ne_zero h1 h2)]
  ring

/-! ### Minus: the Singularity Inversion Hypothesis -/

/-- With the minus sign, the steps of the number are the steps of an angle. -/
theorem sih_adds {s t : ℝ} (hs : Real.cos s ≠ 0) (ht : Real.cos t ≠ 0) :
    Real.tan (s + t) = put (-1) (Real.tan s) (Real.tan t) := by
  have h : Real.sin s * Real.cos t + Real.cos s * Real.sin t
      = (Real.tan s + Real.tan t) * (Real.cos s * Real.cos t) := by
    rw [Real.tan_eq_sin_div_cos, Real.tan_eq_sin_div_cos]; field_simp
  have h' : Real.cos s * Real.cos t - Real.sin s * Real.sin t
      = (1 + -1 * Real.tan s * Real.tan t) * (Real.cos s * Real.cos t) := by
    rw [Real.tan_eq_sin_div_cos, Real.tan_eq_sin_div_cos]; field_simp; ring
  rw [Real.tan_eq_sin_div_cos, Real.sin_add, Real.cos_add, h, h', put,
    mul_div_mul_right _ _ (mul_ne_zero hs ht)]

/-- **The number runs away in a finite time.** -/
theorem sih_runs_away : Filter.Tendsto Real.tan (nhdsWithin (Real.pi / 2) (Set.Iio (Real.pi / 2))) Filter.atTop :=
  Real.tendsto_tan_pi_div_two

/-- **And nothing happens to the record.** Behind the number `tan t` stand two numbers, `sin t` and `cos t`. They pass
the moment of the runaway smoothly, at unit size, and one of them is simply zero there. -/
theorem sih_nothing_happens :
    (∀ t, Real.cos t ≠ 0 → Real.tan t = shadow ![Real.sin t, Real.cos t]) ∧
      (∀ t, Real.sin t ^ 2 + Real.cos t ^ 2 = 1) ∧ Continuous Real.sin ∧ Continuous Real.cos ∧
      Real.cos (Real.pi / 2) = 0 ∧ Real.sin (Real.pi / 2) = 1 :=
  ⟨fun t _ => by simp [shadow, Real.tan_eq_sin_div_cos], Real.sin_sq_add_cos_sq, Real.continuous_sin,
    Real.continuous_cos, Real.cos_pi_div_two, Real.sin_pi_div_two⟩

/-- **The law looks the same upside down.** If a number obeys the law, so does its inverse, with the sign of the law
in front. So an infinity of the number is a plain zero of another number that obeys the same law. -/
theorem same_law_upside_down {k : ℝ} (hk : k * k = 1) {x : ℝ → ℝ} {t : ℝ} (hx : x t ≠ 0)
    (h : HasDerivAt x (1 - k * x t ^ 2) t) : HasDerivAt (fun s => k / x s) (1 - k * (k / x t) ^ 2) t := by
  have h1 := (h.inv hx).const_mul k
  have e : k * (-(1 - k * x t ^ 2) / x t ^ 2) = 1 - k * (k / x t) ^ 2 := by
    field_simp
    linear_combination (x t ^ 2 + k) * hk
  rw [e] at h1
  simpa [div_eq_mul_inv] using h1

/-- **Adding steps and growing are one law.** If steps add as `(a + b) / (1 + k a b)`, then the number itself grows by
`x' = 1 - k x²`, with the same sign `k`. So what is true of speeds, of evidence and of angles is true of everything that
grows this way. -/
theorem adding_is_growing {k t : ℝ} {x : ℝ → ℝ} (zero : x 0 = 0) (start : HasDerivAt x 1 0)
    (adds : ∀ᶠ s in nhds 0, x (t + s) = put k (x t) (x s)) : HasDerivAt x (1 - k * x t ^ 2) t := by
  have h1 : HasDerivAt (fun s => put k (x t) (x s)) (1 - k * x t ^ 2) 0 := by
    have top : HasDerivAt (fun s => x t + x s) 1 0 := start.const_add _
    have bottom : HasDerivAt (fun s => 1 + k * x t * x s) (k * x t * 1) 0 := (start.const_mul _).const_add _
    have := top.div bottom (by rw [zero]; simp)
    refine this.congr_deriv ?_
    rw [zero]; ring
  have h2 : HasDerivAt (fun s => x (t + s)) (1 - k * x t ^ 2) 0 := h1.congr_of_eventuallyEq adds
  have h3 : HasDerivAt (fun u => x (t + (u - t))) (1 - k * x t ^ 2) t := by
    have h2' : HasDerivAt (fun s => x (t + s)) (1 - k * x t ^ 2) (t - t) := by rwa [sub_self]
    exact h2'.comp_sub_const t t
  simpa using h3

/-- The minus law is the law of `tan`: it grows by the law because it adds by the law. -/
theorem sih_law {t : ℝ} (h : Real.cos t ≠ 0) : HasDerivAt Real.tan (1 - (-1) * Real.tan t ^ 2) t := by
  refine adding_is_growing Real.tan_zero ?_ ?_
  · have := Real.hasDerivAt_tan (x := 0) (by simp)
    simpa using this
  · have near : ∀ᶠ s in nhds (0 : ℝ), Real.cos s ≠ 0 := Real.continuous_cos.continuousAt.eventually_ne (by simp)
    filter_upwards [near] with s hs using sih_adds h hs

/-- The plus law is the law of `tanh`. -/
theorem uhl_law (t : ℝ) : HasDerivAt Real.tanh (1 - 1 * Real.tanh t ^ 2) t := by
  have hc : Real.cosh t ≠ 0 := (Real.cosh_pos t).ne'
  have h1 := (Real.hasDerivAt_sinh t).div (Real.hasDerivAt_cosh t) hc
  have e : (Real.cosh t * Real.cosh t - Real.sinh t * Real.sinh t) / Real.cosh t ^ 2
      = 1 - 1 * Real.tanh t ^ 2 := by
    rw [Real.tanh_eq_sinh_div_cosh]; field_simp
  rw [e] at h1
  exact h1.congr_of_eventuallyEq (Filter.Eventually.of_forall fun s => Real.tanh_eq_sinh_div_cosh s)

/-- **The plus law from above.** Read upside down, the number comes down to its limit instead of climbing up to it. -/
theorem uhl_from_above {t : ℝ} (ht : t ≠ 0) :
    HasDerivAt (fun s => 1 / Real.tanh s) (1 - 1 * (1 / Real.tanh t) ^ 2) t := by
  refine same_law_upside_down (one_mul 1) ?_ (uhl_law t)
  rw [Real.tanh_eq_sinh_div_cosh]
  exact div_ne_zero (Real.sinh_ne_zero.mpr ht) (Real.cosh_pos t).ne'

/-- **An expanding universe obeys it.** Take the textbook balance for a flat universe, `H² = a ρ + F²`, with matter that
thins out as space grows and a push `F` that stays. Then the rate of growth `H` obeys the plus law, with `F` as its limit. -/
theorem expansion_obeys_the_law {H ρ : ℝ → ℝ} {a F H' t : ℝ} (balance : ∀ s, H s ^ 2 = a * ρ s + F ^ 2)
    (thins : HasDerivAt ρ (-3 * H t * ρ t) t) (hH : HasDerivAt H H' t) (h0 : H t ≠ 0) :
    H' = 3 / 2 * (F ^ 2 - H t ^ 2) := by
  have h1 : HasDerivAt (fun s => H s ^ 2) (2 * H t * H') t := by
    refine ((hH.mul hH).congr_deriv (by ring)).congr_of_eventuallyEq (Filter.Eventually.of_forall fun s => ?_)
    simp [pow_two]
  have h2 : HasDerivAt (fun s => H s ^ 2) (a * (-3 * H t * ρ t)) t := by
    have := (thins.const_mul a).add_const (F ^ 2)
    exact this.congr_of_eventuallyEq (Filter.Eventually.of_forall balance)
  have h3 := h1.unique h2
  have h4 := balance t
  have h5 : H t * (2 * H' - 3 * (F ^ 2 - H t ^ 2)) = 0 := by linear_combination h3 + 3 * H t * h4
  rcases mul_eq_zero.mp h5 with h | h
  · exact absurd h h0
  · linarith

/-- **One stone, both laws.** Throw a stone straight up through air. Count its speed downwards, in units of the speed at which
the air would hold it, and time from the top of its flight. On the way up it is `tan`, the law with the minus sign. On
the way down it is `tanh`, the law with the plus sign. One equation covers the whole flight: weight less drag. -/
theorem one_stone_both_laws {t : ℝ} (ht : -(Real.pi / 2) < t) :
    let v : ℝ → ℝ := fun s => if s ≤ 0 then Real.tan s else Real.tanh s
    HasDerivAt v (1 - v t * |v t|) t := by
  intro v
  have tan0 : ∀ s, s ≤ 0 → v s = Real.tan s := fun s hs => ite_eq_left hs
  have tanh0 : ∀ s, 0 < s → v s = Real.tanh s := fun s hs => ite_eq_right (not_le.mpr hs)
  rcases lt_trichotomy t 0 with h | h | h
  · have hc : Real.cos t ≠ 0 := (Real.cos_pos_of_mem_Ioo ⟨ht, by linarith [Real.pi_pos]⟩).ne'
    have neg : Real.tan t < 0 := Real.tan_neg_of_neg_of_pi_div_two_lt h ht
    have e : 1 - v t * |v t| = 1 - (-1) * Real.tan t ^ 2 := by
      rw [tan0 t h.le, abs_of_neg neg]; ring
    rw [e]
    refine (sih_law hc).congr_of_eventuallyEq ?_
    filter_upwards [gt_mem_nhds h] with s hs using tan0 s hs.le
  · subst h
    have e : 1 - v 0 * |v 0| = 1 := by rw [tan0 0 le_rfl, Real.tan_zero]; simp
    rw [e]
    have left : HasDerivWithinAt v 1 (Set.Iic 0) 0 := by
      have := (sih_law (t := 0) (by simp)).hasDerivWithinAt (s := Set.Iic 0)
      simp only [Real.tan_zero] at this
      norm_num at this
      exact this.congr (fun s hs => tan0 s hs) (tan0 0 le_rfl)
    have right : HasDerivWithinAt v 1 (Set.Ici 0) 0 := by
      have := (uhl_law 0).hasDerivWithinAt (s := Set.Ici 0)
      simp only [Real.tanh_zero] at this
      norm_num at this
      refine this.congr (fun s hs => ?_) (by rw [tan0 0 le_rfl, Real.tan_zero, Real.tanh_zero])
      rcases eq_or_lt_of_le (Set.mem_Ici.mp hs) with h | h
      · rw [← h, tan0 0 le_rfl, Real.tan_zero, Real.tanh_zero]
      · exact tanh0 s h
    have := left.union right
    rwa [Set.Iic_union_Ici, hasDerivWithinAt_univ] at this
  · have pos : 0 < Real.tanh t := by
      rw [Real.tanh_eq_sinh_div_cosh]; exact div_pos (Real.sinh_pos_iff.mpr h) (Real.cosh_pos t)
    have e : 1 - v t * |v t| = 1 - 1 * Real.tanh t ^ 2 := by
      rw [tanh0 t h, abs_of_pos pos]; ring
    rw [e]
    refine (uhl_law t).congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds h] with s hs using tanh0 s hs

/-- **Growth with a doomsday sits exactly on the edge.** A number that grows like `A / (D - t)` runs away at the day `D`. Four
readings, any equal time apart, always give four. A little less or a little more, and there is no such day. -/
theorem doomsday_is_the_edge {A D t s : ℝ} (hA : A ≠ 0) (hs : s ≠ 0) (before : ∀ i : ℕ, i < 4 → D - (t + i * s) ≠ 0) :
    let y : ℕ → ℝ := fun i => A / (D - (t + i * s))
    four (y 0) (y 1) (y 2) (y 3) = 4 := by
  intro y
  have h0 : D - t ≠ 0 := by simpa using before 0 (by norm_num)
  have h1 : D - (t + s) ≠ 0 := by simpa using before 1 (by norm_num)
  have h2 : D - (t + 2 * s) ≠ 0 := by simpa using before 2 (by norm_num)
  have h3 : D - (t + 3 * s) ≠ 0 := by simpa using before 3 (by norm_num)
  have y0 : y 0 = A / (D - t) := by simp [y]
  have y1 : y 1 = A / (D - (t + s)) := by simp [y]
  have y2 : y 2 = A / (D - (t + 2 * s)) := by simp [y]
  have y3 : y 3 = A / (D - (t + 3 * s)) := by simp [y]
  have d1 : y 1 - y 0 = A * s / ((D - (t + s)) * (D - t)) := by
    rw [y1, y0, div_sub_div _ _ h1 h0]; congr 1; ring
  have d2 : y 3 - y 2 = A * s / ((D - (t + 3 * s)) * (D - (t + 2 * s))) := by
    rw [y3, y2, div_sub_div _ _ h3 h2]; congr 1; ring
  have d3 : y 2 - y 0 = 2 * (A * s) / ((D - (t + 2 * s)) * (D - t)) := by
    rw [y2, y0, div_sub_div _ _ h2 h0]; congr 1; ring
  have d4 : y 3 - y 1 = 2 * (A * s) / ((D - (t + 3 * s)) * (D - (t + s))) := by
    rw [y3, y1, div_sub_div _ _ h3 h1]; congr 1; ring
  rw [four, d1, d2, d3, d4]
  have hAs : A * s ≠ 0 := mul_ne_zero hA hs
  generalize D - (t + 3 * s) = p3 at h3 ⊢
  generalize D - (t + 2 * s) = p2 at h2 ⊢
  generalize D - (t + s) = p1 at h1 ⊢
  generalize D - t = p0 at h0 ⊢
  generalize A * s = a at hAs ⊢
  field_simp
  norm_num

/-- **A quarter turn of time carries one law into the other.** -/
theorem quarter_turn (t : ℂ) : Complex.tan (t * Complex.I) = Complex.tanh t * Complex.I :=
  Complex.tan_mul_I t

/-! ### The two, seen through four readings -/

/-- **Sunset.** The shadow of a stick grows without end as the sun goes down, while the sky only turns. Four readings
at equal times give the square of the loop value `2 cos θ`, where `θ` is how far the sky turns between two of them.
The height of the stick and the slope of the ground are the lens, and drop out. -/
theorem sunset (θ φ : ℝ) (h : Matrix (Fin 2) (Fin 2) ℝ) (hh : h.det ≠ 0)
    (bottom : ∀ i : ℕ, i < 4 → (h *ᵥ ![Real.sin (φ + i * θ), Real.cos (φ + i * θ)]) 1 ≠ 0)
    (moves : shadow (h *ᵥ ![Real.sin (φ + (1 : ℕ) * θ), Real.cos (φ + (1 : ℕ) * θ)])
      ≠ shadow (h *ᵥ ![Real.sin (φ + (0 : ℕ) * θ), Real.cos (φ + (0 : ℕ) * θ)])) :
    let x : ℕ → ℝ := fun i => shadow (h *ᵥ ![Real.sin (φ + i * θ), Real.cos (φ + i * θ)])
    four (x 0) (x 1) (x 2) (x 3) = (2 * Real.cos θ) ^ 2 := by
  intro x
  let g : Matrix (Fin 2) (Fin 2) ℝ := !![Real.cos θ, Real.sin θ; -Real.sin θ, Real.cos θ]
  have hd : g.det = 1 := by
    simp only [g, Matrix.det_fin_two_of]; nlinarith [Real.sin_sq_add_cos_sq θ]
  have ht : g.trace = 2 * Real.cos θ := by simp [g, Matrix.trace_fin_two]; ring
  have := four_shadows g h (by rw [hd]; exact one_ne_zero) hh
    (fun i => ![Real.sin (φ + i * θ), Real.cos (φ + i * θ)]) (fun i => by
      have e : φ + ((i + 1 : ℕ) : ℝ) * θ = (φ + i * θ) + θ := by push_cast; ring
      rw [e, Real.sin_add (φ + i * θ) θ, Real.cos_add (φ + i * θ) θ]
      funext j
      fin_cases j <;> simp [g, Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring) bottom moves
  rw [ht, hd, div_one] at this
  exact this

end OneLaw

/-! ## When is an infinity real? -/

section Runaway

open Polynomial

variable {n : ℕ}

/-- The answer of a record when what comes back is fed in again: `a` reads, `b` pushes, `z` is how strongly it is
fed back. It adds up every number of rounds. -/
noncomputable def answer (A : Matrix (Fin n) (Fin n) ℂ) (a b : Fin n → ℂ) (z : ℂ) : ℂ :=
  a ⬝ᵥ ((1 - z • A)⁻¹ *ᵥ b)

theorem count_at (A : Matrix (Fin n) (Fin n) ℂ) (z : ℂ) : (loopPoly A).eval (-z) = (1 - z • A).det := by
  rw [loopPoly, ← Polynomial.coe_evalRingHom, RingHom.map_det]
  congr 1
  ext i j
  simp [Matrix.one_apply, apply_ite, sub_eq_add_neg]
  exact mul_comm _ _

/-- **Top over bottom.** The answer is one finite thing divided by another, and the bottom is the loop count. -/
theorem answer_is_a_ratio (A : Matrix (Fin n) (Fin n) ℂ) (a b : Fin n → ℂ) (z : ℂ) :
    answer A a b z = (a ⬝ᵥ ((1 - z • A).adjugate *ᵥ b)) / (loopPoly A).eval (-z) := by
  rw [answer, count_at, Matrix.inv_def, Ring.inverse_eq_inv', Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul,
    div_eq_inv_mul]

/-- **An infinity is a zero, read upside down.** Where the loop count is not zero, the answer of a bounded record
does not even jump. So it can only run away where the count is zero: where something comes back exactly as it
went. -/
theorem runaway_is_zero (A : Matrix (Fin n) (Fin n) ℂ) (a b : Fin n → ℂ) (z : ℂ)
    (jump : ¬ ContinuousAt (answer A a b) z) : (loopPoly A).eval (-z) = 0 := by
  by_contra h
  refine jump ?_
  have top : Continuous fun z : ℂ => a ⬝ᵥ ((1 - z • A).adjugate *ᵥ b) := by fun_prop
  have bottom : Continuous fun z : ℂ => (loopPoly A).eval (-z) := by fun_prop
  have e : answer A a b = fun z => (a ⬝ᵥ ((1 - z • A).adjugate *ᵥ b)) / (loopPoly A).eval (-z) :=
    funext (answer_is_a_ratio A a b)
  rw [e]
  exact top.continuousAt.div bottom.continuousAt h

/-- **And there something goes round for ever.** -/
theorem runaway_is_edge (A : Matrix (Fin n) (Fin n) ℂ) (a b : Fin n → ℂ) (z : ℂ)
    (jump : ¬ ContinuousAt (answer A a b) z) : ∃ v ≠ 0, (z • A) *ᵥ v = v := by
  have h := runaway_is_zero A a b z jump
  rw [count_at] at h
  obtain ⟨v, hv, h0⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr h
  exact ⟨v, hv, by rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_eq_zero] at h0; exact h0.symm⟩

end Runaway

end InsideKernel.Reconstruction
