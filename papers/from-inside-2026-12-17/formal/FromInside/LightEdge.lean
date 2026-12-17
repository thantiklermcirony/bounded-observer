import FromInside.FromTheLaw
import FromInside.Pairs
/-!
# Gravity weighs what drives the steps

In the web of all theorems gravity stood far from the edge. `gravity_in_a_lawful_web` says that Einstein's equation holds for whatever table the clocks in small balls read. It does not say what that table is, and its `2 π` is put in as a unit. The edge has a clock of its own, with the rate `2 π`, and steps of light that lead inward. This file joins the two.

1. `the_clock_reads_energy`: move an edge by the step `a`, and its clock reads `2 π a` less for each unit of energy. Energy means what drives the steps. Neither the `2 π` nor that a clock reads energy is put in.
2. `energy_is_never_less_than_nothing`: because light goes one way.
3. `edge_counts_iff`: push a small edge along a ray of light. Its size by echoes counts what its clock reads, exactly if neighbouring rays are drawn together by the energy that crosses them.
4. `gravity_at_an_edge_of_light`: so, if energy is kept, this bet and Einstein's equation say the same. One constant stays free, and it is what no edge of light can read (`no_edge_reads_the_empty`).
   With real clocks in place of the formula it is `gravity_by_the_clocks`, and there is content for them to read (`there_is_content_of_every_weight`).
5. `balls_weigh_energy`: and what the clocks in small balls read is the energy, up to that constant.

**What stays a bet:** that echoes count links, now said of edges of light. That energy is kept is put in here. And an edge with exact steps stands in no finite room (`no_exact_boost`), so there all this holds nearly (`nine_rays_nearly`).

**Who had it before.** Jacobson (1995, gr-qc/9504004) got Einstein's equation from edges of light, with heat, and with the constant left free. That the clock of a moved edge reads the energy along the ray goes back to Borchers and Wiesbrock. Casini, Teste and Torroba (2017, 1703.10656) give the formula, and Faulkner and others (2016, 1605.08072) get from it that energy along a ray is never negative. That gravity should not feel what is the same for everyone was argued by Padmanabhan (2007, 0705.2533). What we add is that all of it hangs in one web with the law, checked by machine.
-/
open Complex Set Filter Topology MeasureTheory
open scoped InnerProductSpace ComplexConjugate ENNReal

namespace InsideKernel.LightEdge
open InsideKernel.Bets

/-! ## What the clock of an edge reads -/

section clock
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (M : Mirror H) (R : Ray H)

/-- **What a mark weighs.** Take a little step along the ray. The mark begins to turn, and how fast it turns is its energy. Nothing else is meant by the word here: energy is what drives the steps. -/
def Weighs (x : H) (E : ℝ) : Prop := ∃ p, HasDerivWithinAt (fun z : ℂ => R.step z x) p {z | 0 ≤ z.im} 0 ∧ E = (⟪x, p⟫_ℂ).im

/-- **What the clock of an edge reads of a mark.** The edge has been moved by the step `a`: step back, let the clock run, step forward. How fast the mark turns then is what the clock reads. (It reads evidence. What weighs turns the other way round, hence the sign.) -/
def Reads (a : ℝ) (x : H) (r : ℝ) : Prop := ∃ k, HasDerivAt (fun t : ℝ => R.step a (M.clock t (R.step ((-a : ℝ) : ℂ) x))) k 0 ∧ r = -(⟪x, k⟫_ℂ).im

theorem reads_once {a : ℝ} {x : H} {r s : ℝ} (h : Reads M R a x r) (h' : Reads M R a x s) : r = s := by
  obtain ⟨k, hk, rfl⟩ := h
  obtain ⟨l, hl, rfl⟩ := h'
  rw [hk.unique hl]

/-- **Energy is never less than nothing,** because light goes one way: steps can be followed to one side, and there they never bring back more than went out. -/
theorem energy_is_never_less_than_nothing {x : H} {E : ℝ} (h : Weighs R x E) : 0 ≤ E := by
  obtain ⟨p, hp, rfl⟩ := h
  have path : HasDerivWithinAt (fun s : ℝ => R.step ((s : ℂ) * I) x) (I • p) (Ici 0) 0 := by
    have inner : HasDerivWithinAt (fun s : ℝ => (s : ℂ) * I) I (Ici (0 : ℝ)) 0 := by
      simpa using ((hasDerivAt_id (0 : ℝ)).ofReal_comp.mul_const I).hasDerivWithinAt
    have start : HasDerivWithinAt (fun z : ℂ => R.step z x) p {z | 0 ≤ z.im} (((0 : ℝ) : ℂ) * I) := by simpa using hp
    exact start.scomp (0 : ℝ) inner fun s hs => by simpa using hs
  have seen : HasDerivWithinAt (fun s : ℝ => (⟪x, R.step ((s : ℂ) * I) x⟫_ℂ).re) (⟪x, I • p⟫_ℂ).re (Ici 0) 0 := by
    have := (((innerSL ℂ x).restrictScalars ℝ).hasFDerivAt.comp_hasDerivWithinAt (0 : ℝ) path)
    exact (Complex.reCLM.hasFDerivAt.comp_hasDerivWithinAt (0 : ℝ) this)
  have top : ∀ s : ℝ, 0 ≤ s → (⟪x, R.step ((s : ℂ) * I) x⟫_ℂ).re ≤ (⟪x, R.step (((0 : ℝ) : ℂ) * I) x⟫_ℂ).re := fun s hs => by
    have z : R.step (((0 : ℝ) : ℂ) * I) x = x := by simp [R.stay]
    have n : (⟪x, x⟫_ℂ).re = ‖x‖ * ‖x‖ := inner_self_eq_norm_mul_norm (𝕜 := ℂ) x
    rw [z, n]
    calc (⟪x, R.step ((s : ℂ) * I) x⟫_ℂ).re ≤ ‖x‖ * ‖R.step ((s : ℂ) * I) x‖ := (Complex.re_le_norm _).trans (norm_inner_le_norm _ _)
      _ ≤ ‖x‖ * (1 * ‖x‖) := by
        refine mul_le_mul_of_nonneg_left ((R.step _).le_of_opNorm_le (R.never_more _ (by simpa using hs)) x) (norm_nonneg _)
      _ = _ := by rw [one_mul]
  have down : (⟪x, I • p⟫_ℂ).re ≤ 0 := by
    have lim := (hasDerivWithinAt_iff_tendsto_slope' (by simp)).mp (seen.mono Ioi_subset_Ici_self)
    refine le_of_tendsto lim ?_
    filter_upwards [self_mem_nhdsWithin] with s hs
    have hs : 0 < s := hs
    rw [slope_def_field, sub_zero]
    exact div_nonpos_of_nonpos_of_nonneg (by linarith [top s hs.le]) hs.le
  rw [inner_smul_right] at down
  simpa using down

/-- The clock draws steps in, whichever way they go. -/
theorem pace_both_ways (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H)) (t b : ℝ) (y : H) :
    M.clock t (R.step b y) = R.step ((Real.exp (-(2 * Real.pi * t)) * b : ℝ) : ℂ) (M.clock t y) := by
  obtain ⟨pace, opposite⟩ := (Pairs.inward_iff_pace_and_mirror M R all).mp inward
  rcases le_total 0 b with h | h
  · exact pace t b h y
  · have e : R.step b y = M.flip (R.step ((-b : ℝ) : ℂ) (M.flip y)) := by rw [opposite, M.twice, neg_neg]
    rw [e, ← M.in_step, pace t (-b) (by linarith), opposite, M.in_step, M.twice]
    congr 3
    push_cast
    ring

/-- Two small changes, one after the other: they add, to first order. -/
theorem first_order_adds {x p k : H} (hp : HasDerivWithinAt (fun z : ℂ => R.step z x) p {z | 0 ≤ z.im} 0) {U : ℝ → H} (hk : HasDerivAt U k 0) (U0 : U 0 = x)
    {c : ℝ → ℝ} {m : ℝ} (hc : HasDerivAt c m 0) (c0 : c 0 = 0) : HasDerivAt (fun t : ℝ => R.step (c t) (U t)) ((m : ℂ) • p + k) 0 := by
  have steady : ∀ y, Tendsto (fun t : ℝ => R.step (c t) y) (𝓝 0) (𝓝 y) := fun y => by
    have s := R.steady y 0 (by simp)
    have : Tendsto (fun t : ℝ => ((c t : ℝ) : ℂ)) (𝓝 0) (𝓝[{b | 0 ≤ b.im}] 0) := by
      refine tendsto_nhdsWithin_iff.mpr ⟨?_, Eventually.of_forall fun t => by simp⟩
      have := (Complex.continuous_ofReal.tendsto (c 0)).comp hc.continuousAt.tendsto
      rw [c0] at this
      simpa [Function.comp_def] using this
    have := s.tendsto.comp this
    simpa [R.stay, Function.comp_def] using this
  have one : HasDerivAt (fun t : ℝ => R.step (c t) x) ((m : ℂ) • p) 0 := by
    have inner : HasDerivWithinAt (fun t : ℝ => ((c t : ℝ) : ℂ)) (m : ℂ) univ 0 := hc.ofReal_comp.hasDerivWithinAt
    have start : HasDerivWithinAt (fun z : ℂ => R.step z x) p {z | 0 ≤ z.im} ((fun t : ℝ => ((c t : ℝ) : ℂ)) 0) := by
      change HasDerivWithinAt _ p _ ((c 0 : ℝ) : ℂ)
      rw [c0, Complex.ofReal_zero]
      exact hp
    exact hasDerivWithinAt_univ.mp (HasDerivWithinAt.scomp (h := fun t : ℝ => ((c t : ℝ) : ℂ)) (0 : ℝ) start inner fun s _ => by simp)
  have two : HasDerivAt (fun t : ℝ => R.step (c t) (U t - x)) k 0 := by
    rw [hasDerivAt_iff_tendsto_slope]
    have s := hasDerivAt_iff_tendsto_slope.mp hk
    have e : ∀ t : ℝ, slope (fun t : ℝ => R.step (c t) (U t - x)) 0 t = R.step (c t) (slope U 0 t) := fun t => by
      simp only [slope_def_module, sub_zero, U0, sub_self, map_zero]
      rw [← Complex.coe_smul, ← Complex.coe_smul, map_smul]
    refine (tendsto_congr e).mpr ?_
    rw [tendsto_iff_norm_sub_tendsto_zero] at s ⊢
    have st := (tendsto_iff_norm_sub_tendsto_zero.mp (steady k)).mono_left (nhdsWithin_le_nhds (s := {0}ᶜ))
    have both := s.add st
    rw [add_zero] at both
    refine squeeze_zero (fun _ => norm_nonneg _) (fun t => ?_) both
    have split : R.step (c t) (slope U 0 t) - k = R.step (c t) (slope U 0 t - k) + (R.step (c t) k - k) := by rw [map_sub]; abel
    rw [split]
    refine (norm_add_le _ _).trans ?_
    have := (R.step (c t)).le_of_opNorm_le (R.never_more _ (by simp)) (slope U 0 t - k)
    rw [one_mul] at this
    linarith
  refine (one.add two).congr_of_eventuallyEq (Eventually.of_forall fun t => ?_)
  simp only [Pi.add_apply]
  rw [← map_add, add_sub_cancel]

/-- **The clock of an edge reads energy.** Move the edge by the step `a`, and its clock reads `2 π a` less for each unit of energy. The `2 π` is not put in: it is the rate that inward steps give the clock (`inward_iff_two_pi`). Nor is it put in that a clock reads energy. -/
theorem the_clock_reads_energy (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H))
    (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) {x : H} {E r : ℝ} (weighs : Weighs R x E) (reads : Reads M R 0 x r) (a : ℝ) :
    Reads M R a x (r - 2 * Real.pi * a * E) := by
  obtain ⟨p, hp, rfl⟩ := weighs
  obtain ⟨k, hk, rfl⟩ := reads
  have hk : HasDerivAt (fun t : ℝ => M.clock t x) k 0 := by
    refine hk.congr_of_eventuallyEq (Eventually.of_forall fun t => ?_)
    simp [R.stay]
  have hc : HasDerivAt (fun t : ℝ => (1 - Real.exp (-(2 * Real.pi * t))) * a) (2 * Real.pi * a) 0 := by
    have := (((hasDerivAt_id (0 : ℝ)).const_mul (2 * Real.pi)).neg.exp.const_sub 1).mul_const a
    simpa using this
  have h := first_order_adds R hp hk (M.start x) hc (by simp)
  refine ⟨_, h.congr_of_eventuallyEq (Eventually.of_forall fun t => ?_), ?_⟩
  · beta_reduce
    rw [pace_both_ways M R inward all, ← steps_add]
    congr 3
    ring
  · rw [inner_add_right, inner_smul_right, add_im, Complex.im_ofReal_mul]
    ring

/-- **How far, times how heavy.** Content stands on the ray where the edge `c` would read nothing of it. Then every edge `a` reads `2 π` times its energy, times how far it is from the edge. -/
theorem how_far_times_how_heavy (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H))
    (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) {x : H} {E r c : ℝ} (weighs : Weighs R x E) (reads : Reads M R 0 x r) (stands : Reads M R c x 0) (a : ℝ) :
    Reads M R a x (2 * Real.pi * (c - a) * E) := by
  have h := reads_once M R stands (the_clock_reads_energy M R inward all steps_add weighs reads c)
  have := the_clock_reads_energy M R inward all steps_add weighs reads a
  rwa [show r - 2 * Real.pi * a * E = 2 * Real.pi * (c - a) * E by linarith] at this

/-- **What is moved stands further on.** Move content by the step `c`. Then the edge at `a + c` reads of it what the edge at `a` read before. -/
theorem moved_content (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) {x : H} {a r : ℝ} (h : Reads M R a x r) (c : ℝ) : Reads M R (c + a) (R.step c x) r := by
  obtain ⟨k, hk, rfl⟩ := h
  have whole : ∀ y z : H, ⟪R.step c y, R.step c z⟫_ℂ = ⟪y, z⟫_ℂ := fun y z => by
    have b := R.back (-c) z y
    rw [show -((-c : ℝ) : ℂ) = (c : ℂ) by push_cast; ring] at b
    have b' := R.back (-c) (R.step c z) y
    rw [show -((-c : ℝ) : ℂ) = (c : ℂ) by push_cast; ring, ← steps_add, neg_add_cancel, Complex.ofReal_zero, R.stay] at b'
    exact b'
  refine ⟨R.step c k, ?_, by rw [whole]⟩
  have := ((R.step c).restrictScalars ℝ).hasFDerivAt.comp_hasDerivAt (0 : ℝ) hk
  refine this.congr_of_eventuallyEq (Eventually.of_forall fun t => ?_)
  change R.step ((c + a : ℝ) : ℂ) (M.clock t (R.step ((-(c + a) : ℝ) : ℂ) (R.step c x))) = R.step c (R.step a (M.clock t (R.step ((-a : ℝ) : ℂ) x)))
  rw [← steps_add, ← steps_add]
  congr 5
  ring

/-- Moved content weighs what it weighed. -/
theorem moved_weighs (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) (commute : ∀ (a : ℝ) (z : ℂ) x, 0 ≤ z.im → R.step z (R.step a x) = R.step a (R.step z x)) {x : H} {E : ℝ} (h : Weighs R x E) (c : ℝ) :
    Weighs R (R.step c x) E := by
  obtain ⟨p, hp, rfl⟩ := h
  have b' := R.back (-c) (R.step c p) x
  rw [show -((-c : ℝ) : ℂ) = (c : ℂ) by push_cast; ring, ← steps_add, neg_add_cancel, Complex.ofReal_zero, R.stay] at b'
  refine ⟨R.step c p, ?_, by rw [b']; rfl⟩
  refine ((R.step c).hasFDerivAt.comp_hasDerivWithinAt (0 : ℂ) hp).congr (fun z hz => commute c z x hz) (commute c 0 x (by simp))

/-- **Spread along the ray.** Take content that stands at the edge and weighs `E`. Lay it out evenly from the edge `0` to the edge `1`. The edge at `s` reads of each piece ahead of it how far times how heavy. -/
theorem spread_along (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H))
    (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) {x : H} {E : ℝ} (weighs : Weighs R x E) (stands : Reads M R 0 x 0) {read : ℝ → ℝ → ℝ}
    (reads : ∀ s c : ℝ, Reads M R s (R.step c x) (read s c)) (s : ℝ) : ∫ c in s..1, read s c = ∫ c in s..1, 2 * Real.pi * (c - s) * E := by
  refine intervalIntegral.integral_congr fun c _ => ?_
  have one := the_clock_reads_energy M R inward all steps_add weighs stands (s - c)
  have two := moved_content M R steps_add one c
  rw [show c + (s - c) = s by ring] at two
  have := reads_once M R (reads s c) two
  simp only [this]
  ring

/-- A mark made `c` times as strong weighs `c * c` times as much. -/
theorem stronger_weighs {x : H} {E : ℝ} (h : Weighs R x E) (c : ℝ) : Weighs R ((c : ℂ) • x) (c * c * E) := by
  obtain ⟨p, hp, rfl⟩ := h
  refine ⟨(c : ℂ) • p, (hp.const_smul (c : ℂ)).congr (fun z _ => by simp) (by simp), ?_⟩
  rw [inner_smul_left, inner_smul_right, Complex.conj_ofReal, Complex.im_ofReal_mul, Complex.im_ofReal_mul]
  ring

/-- And the clock reads `c * c` times as much. -/
theorem stronger_reads {x : H} {a r : ℝ} (h : Reads M R a x r) (c : ℝ) : Reads M R a ((c : ℂ) • x) (c * c * r) := by
  obtain ⟨k, hk, rfl⟩ := h
  refine ⟨(c : ℂ) • k, (hk.const_smul (c : ℂ)).congr_of_eventuallyEq (Eventually.of_forall fun t => ?_), ?_⟩
  · beta_reduce
    rw [map_smul, map_smul, map_smul]
    rfl
  rw [inner_smul_left, inner_smul_right, Complex.conj_ofReal, Complex.im_ofReal_mul, Complex.im_ofReal_mul]
  ring

end clock

/-- **Content on a ray of light that weighs `e`,** with an edge to look at it from. The edge has a clock and a mirror, the steps lead inward and add, and what is on this side builds everything. The content is a mark that stands at the edge: the clock there reads nothing of it. What drives its steps is `e`. -/
structure Content (e : ℝ) where
  H : Type
  [normed : NormedAddCommGroup H]
  [inner : InnerProductSpace ℂ H]
  M : Mirror H
  R : Ray H
  inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side
  all : Dense (Submodule.span ℂ M.side : Set H)
  steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)
  mark : H
  weighs : Weighs R mark e
  stands : Reads M R 0 mark 0

attribute [instance] Content.normed Content.inner

/-- What the clock of the edge at `s` reads of content that has been moved to `c`. -/
theorem Content.reads {e : ℝ} (C : Content e) (s c : ℝ) : Reads C.M C.R s (C.R.step c C.mark) (2 * Real.pi * (c - s) * e) := by
  have one := the_clock_reads_energy C.M C.R C.inward C.all C.steps_add C.weighs C.stands (s - c)
  have two := moved_content C.M C.R C.steps_add one c
  rw [show c + (s - c) = s by ring, show 0 - 2 * Real.pi * (s - c) * e = 2 * Real.pi * (c - s) * e by ring] at two
  exact two

/-! ## There is such content -/

section example_
open Bets.Line

/-- **There is content like that.** One traveller on a ray of light can leave a mark that weighs more than nothing, and that the clock of the edge reads. -/
theorem there_is_content_that_weighs : ∃ x : Marks, ∃ E r : ℝ, 0 < E ∧ Weighs ray x E ∧ Reads traveller ray 0 x r := by
  have shape : ∀ w : ℂ, hump w =ᵐ[volume] lean w := fun w => (lean_mem w).coeFn_toLp
  have next : ∀ (w : ℂ) (u : ℝ), (Real.exp u : ℂ) * lean w u = lean (w + 1) u := fun w u => by
    simp only [lean]
    rw [Complex.ofReal_exp, ← Complex.exp_add]
    congr 1
    ring
  -- how fast it turns
  have turns_so : HasDerivWithinAt (fun z : ℂ => ray.step z (hump 0)) (I • hump 1) {z | 0 ≤ z.im} 0 := by
    rw [hasDerivWithinAt_iff_isLittleO]
    refine Asymptotics.IsBigO.trans_isLittleO (g := fun h : ℂ => (h - 0) ^ 2) ?_ ?_
    · refine Asymptotics.IsBigO.of_bound (3 * ‖hump 2‖) ?_
      filter_upwards [self_mem_nhdsWithin] with z hz
      have hz : 0 ≤ z.im := hz
      rw [norm_pow, sub_zero, show 3 * ‖hump 2‖ * ‖z‖ ^ 2 = 3 * ‖z‖ ^ 2 * ‖hump 2‖ by ring]
      refine Lp.norm_le_mul_norm_of_ae_le_mul ?_
      have z0 : ray.step (0 : ℂ) (hump 0) = hump 0 := by rw [ray.stay]; rfl
      rw [z0]
      filter_upwards [Lp.coeFn_sub (ray.step z (hump 0) - hump 0) (z • I • hump 1), Lp.coeFn_sub (ray.step z (hump 0)) (hump 0), Lp.coeFn_smul z (I • hump 1), Lp.coeFn_smul I (hump 1),
        step_apply hz (hump 0), shape 0, shape 1, shape 2] with u h1 h2 h3 h4 h5 h6 h7 h8
      have h5 : (ray.step z (hump 0)) u = Line.turned z u * (hump 0) u := h5
      rw [h1, Pi.sub_apply, h2, Pi.sub_apply, h3, Pi.smul_apply, h4, Pi.smul_apply, h5, h6, h7, h8]
      have n1 : lean 1 u = (Real.exp u : ℂ) * lean 0 u := by rw [next, zero_add]
      have n2 : lean 2 u = (Real.exp u : ℂ) * ((Real.exp u : ℂ) * lean 0 u) := by rw [next, next]; norm_num
      set e := Real.exp u with he
      have e0 : 0 < e := Real.exp_pos u
      have w0 : (I * z * e).re ≤ 0 := by
        simp only [mul_re, I_re, I_im, ofReal_re, ofReal_im, mul_im]
        nlinarith
      have small : ‖cexp (I * z * e) - 1 - I * z * e‖ ≤ 3 * ‖I * z * e‖ ^ 2 := by
        rcases le_total ‖I * z * (e : ℂ)‖ 1 with b | b
        · have := Complex.norm_exp_sub_one_sub_id_le b
          nlinarith [sq_nonneg ‖I * z * (e : ℂ)‖]
        · have n1 : ‖cexp (I * z * e)‖ ≤ 1 := by rw [Complex.norm_exp]; exact Real.exp_le_one_iff.mpr w0
          have t := norm_sub_le (cexp (I * z * e) - 1) (I * z * e)
          have t' := norm_sub_le (cexp (I * z * e)) 1
          rw [norm_one] at t'
          nlinarith
      rw [n1, n2, smul_eq_mul, smul_eq_mul]
      have split : Line.turned z u * lean 0 u - lean 0 u - z * (I * (e * lean 0 u)) = (cexp (I * z * e) - 1 - I * z * e) * lean 0 u := by simp only [Line.turned, ← he]; ring
      rw [split, norm_mul, norm_mul, norm_mul]
      have size : ‖I * z * (e : ℂ)‖ = ‖z‖ * e := by rw [norm_mul, norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Real.norm_of_nonneg e0.le]
      have ne : ‖(e : ℂ)‖ = e := by rw [Complex.norm_real, Real.norm_of_nonneg e0.le]
      rw [size] at small
      rw [ne]
      calc ‖cexp (I * z * e) - 1 - I * z * e‖ * ‖lean 0 u‖ ≤ 3 * (‖z‖ * e) ^ 2 * ‖lean 0 u‖ := mul_le_mul_of_nonneg_right small (norm_nonneg _)
        _ = 3 * ‖z‖ ^ 2 * (e * (e * ‖lean 0 u‖)) := by ring
    · have := (Asymptotics.isLittleO_pow_id (𝕜 := ℂ) one_lt_two).mono (nhdsWithin_le_nhds (s := {z : ℂ | 0 ≤ z.im}))
      simpa using this
  have runs : HasDerivAt (fun t : ℝ => traveller.clock t (wave (-I / 4))) (deriv wave (-I / 4)) 0 := by
    have inner : HasDerivAt (fun t : ℝ => (t : ℂ) + -I / 4) 1 0 := ((hasDerivAt_id (0 : ℝ)).ofReal_comp.add_const _).congr_deriv (by simp)
    have outer : HasDerivAt wave (deriv wave (-I / 4)) (((0 : ℝ) : ℂ) + -I / 4) := by simpa using (wave_smooth (-I / 4)).hasDerivAt
    have := outer.scomp (0 : ℝ) inner
    rw [one_smul] at this
    refine this.congr_of_eventuallyEq (Eventually.of_forall fun t => ?_)
    exact (wave_moves t (-I / 4)).symm
  have it : wave (-I / 4) = hump 0 := by
    have z : 2 * (Real.pi : ℂ) * (-I / 4) + Real.pi / 2 * I = 0 := by ring
    rw [wave, z]
    simp
  rw [it] at runs
  refine ⟨hump 0, _, _, ?_, ⟨_, turns_so, rfl⟩, ⟨deriv wave (-I / 4), ?_, rfl⟩⟩
  · rw [inner_smul_right]
    have r : (I * ⟪hump 0, hump 1⟫_ℂ).im = (⟪hump 0, hump 1⟫_ℂ).re := by simp
    rw [r, L2.inner_def]
    have same : (fun u => ⟪hump 0 u, hump 1 u⟫_ℂ) =ᵐ[volume] fun u : ℝ => ((Real.exp (-(u ^ 2) / 2) * Real.exp (-(u ^ 2) / 2 + u) : ℝ) : ℂ) := by
      filter_upwards [shape 0, shape 1] with u h1 h2
      have l0 : lean 0 u = ((Real.exp (-(u ^ 2) / 2) : ℝ) : ℂ) := by simp [lean]
      have l1 : lean 1 u = ((Real.exp (-(u ^ 2) / 2 + u) : ℝ) : ℂ) := by simp [lean]
      rw [h1, h2, l0, l1, RCLike.inner_apply, Complex.conj_ofReal, ← Complex.ofReal_mul, mul_comm]
    have i : Integrable (fun u : ℝ => Real.exp (-(u ^ 2) / 2) * Real.exp (-(u ^ 2) / 2 + u)) := by
      have := ((L2.integrable_inner (𝕜 := ℂ) (hump 0) (hump 1)).congr same).re
      exact this.congr (ae_of_all _ fun u => Complex.ofReal_re _)
    rw [integral_congr_ae same, integral_complex_ofReal, Complex.ofReal_re]
    exact integral_pos_of_integrable_nonneg_ne_zero (x := 0) (by fun_prop) i (fun u => by positivity) (by simp)
  · refine runs.congr_of_eventuallyEq (Eventually.of_forall fun t => ?_)
    simp [ray.stay]

/-- **There is content of every weight** that is not less than nothing. So the clocks in the bet below have something to read, whatever the energy is. -/
theorem there_is_content_of_every_weight {e : ℝ} (he : 0 ≤ e) : Nonempty (Content e) := by
  obtain ⟨x, E, r, hE, weighs, reads⟩ := there_is_content_that_weighs
  obtain ⟨-, opposite, all, inward, -⟩ := there_is_such_a_cut
  have commute : ∀ (a : ℝ) (z : ℂ) (f : Marks), 0 ≤ z.im → ray.step z (ray.step a f) = ray.step a (ray.step z f) := fun a z f hz => by
    have ha : 0 ≤ ((a : ℝ) : ℂ).im := (Complex.ofReal_im a).ge
    refine Lp.ext ?_
    filter_upwards [step_apply hz (ray.step a f), step_apply ha f, step_apply ha (ray.step z f), step_apply hz f] with u h1 h2 h3 h4
    have h1 : (ray.step z (ray.step a f)) u = Line.turned z u * (ray.step a f) u := h1
    have h2 : (ray.step a f) u = Line.turned a u * f u := h2
    have h3 : (ray.step a (ray.step z f)) u = Line.turned a u * (ray.step z f) u := h3
    have h4 : (ray.step z f) u = Line.turned z u * f u := h4
    rw [h1, h2, h3, h4]
    ring
  -- move it until it stands at the edge
  let c : ℝ := -(r / (2 * Real.pi * E))
  have there := moved_content traveller ray steps_add (the_clock_reads_energy traveller ray inward all steps_add weighs reads (-c)) c
  have zero : r - 2 * Real.pi * -c * E = 0 := by simp only [c]; field_simp; ring
  rw [zero, add_neg_cancel] at there
  have w := stronger_weighs ray (moved_weighs ray steps_add commute weighs c) (Real.sqrt (e / E))
  have s := stronger_reads traveller ray there (Real.sqrt (e / E))
  rw [Real.mul_self_sqrt (by positivity), div_mul_cancel₀ _ hE.ne'] at w
  rw [mul_zero] at s
  exact ⟨⟨Marks, traveller, ray, inward, all, steps_add, _, w, s⟩⟩

end example_

/-! ## Along a ray of light -/

section light
open Balls Finset

/-- `l` is a direction of light: the interval along it is nothing. -/
def IsLight (l : Fin 4 → ℝ) : Prop := own g l = 0

theorem isLight_iff (l : Fin 4 → ℝ) : IsLight l ↔ -(l 0 * l 0) + l 1 * l 1 + l 2 * l 2 + l 3 * l 3 = 0 := by
  simp [IsLight, own, g, sg, Fin.sum_univ_four]

/-- **Between rays of light lie two ladders.** Someone looks along the light that goes the way of their own direction `1`. Neighbouring rays lie apart in the directions `2` and `3`. What the rungs of both ladders leave is what Ricci's table says along the light. Time and the way of the light itself drop out. -/
theorem between_rays_of_light {K : Loops} (h : Leaves K) : own (ric K) ![1, 1, 0, 0] = ∑ i ∈ ({0, 1} : Finset (Fin 4)), ∑ j ∈ ({0, 1} : Finset (Fin 4)), (K 2 i 2 j + K 3 i 3 j) := by
  have a : K 0 0 0 0 = 0 := by linarith [h.back 0 0 0 0]
  have b : K 1 1 1 1 = 0 := by linarith [h.back 1 1 1 1]
  have c : K 0 0 0 1 = 0 := by linarith [h.back 0 0 0 1]
  have d : K 1 0 1 1 = 0 := by linarith [h.turn 1 0 1 1]
  have e : K 0 1 0 0 = 0 := by linarith [h.turn 0 1 0 0]
  have f : K 1 1 1 0 = 0 := by linarith [h.back 1 1 1 0]
  have s : K 0 1 0 1 = K 1 0 1 0 := by rw [h.back 1 0 0 1, h.turn 1 0 1 0, neg_neg]
  simp [own, ric, sg, Fin.sum_univ_four, a, b, c, d, e, f, s]
  ring

/-- The same for whoever moves. `L` is their own frame. They look along the light that goes the way of their own direction `1`. The rungs are what the small loops leave as they see them. -/
theorem between_rays_for_whoever_moves {L : Fin 4 → Fin 4 → ℝ} (h : Own L) {K : Loops} (hK : Leaves K) :
    own (ric K) (fun b => L b 0 + L b 1) = ∑ i ∈ ({0, 1} : Finset (Fin 4)), ∑ j ∈ ({0, 1} : Finset (Fin 4)), (seenBy L K 2 i 2 j + seenBy L K 3 i 3 j) := by
  rw [← between_rays_of_light (hK.seenBy L)]
  simp only [own, ric_seenBy h, Fin.sum_univ_four]
  simp
  ring
/-- **Light tells all but one number.** A table that says nothing along any ray of light is a multiple of the table of the interval. -/
theorem light_tells_all_but_one {S : Fin 4 → Fin 4 → ℝ} (alike : ∀ i j, S i j = S j i) (none : ∀ l, IsLight l → own S l = 0) : ∀ i j, S i j = -S 0 0 * g i j := by
  have see : ∀ l : Fin 4 → ℝ, -(l 0 * l 0) + l 1 * l 1 + l 2 * l 2 + l 3 * l 3 = 0 → own S l = 0 := fun l h => none l ((isLight_iff l).mpr h)
  have a1 := see ![1, 1, 0, 0] (by simp)
  have a2 := see ![1, -1, 0, 0] (by simp)
  have b1 := see ![1, 0, 1, 0] (by simp)
  have b2 := see ![1, 0, -1, 0] (by simp)
  have c1 := see ![1, 0, 0, 1] (by simp)
  have c2 := see ![1, 0, 0, -1] (by simp)
  have d1 := see ![5, 3, 4, 0] (by simp; norm_num)
  have d2 := see ![5, 3, 0, 4] (by simp; norm_num)
  have d3 := see ![5, 0, 3, 4] (by simp; norm_num)
  simp [own, Fin.sum_univ_four] at a1 a2 b1 b2 c1 c2 d1 d2 d3
  have s01 := alike 1 0
  have s02 := alike 2 0
  have s03 := alike 3 0
  have s12 := alike 2 1
  have s13 := alike 3 1
  have s23 := alike 3 2
  intro i j
  fin_cases i <;> fin_cases j <;> simp [g, sg] <;> linarith

set_option maxHeartbeats 1000000 in
/-- **Nearly is enough.** Look along nine rays of light. If along each of them the table says no more than `ε`, it is a multiple of the table of the interval up to `3 ε`. No finite room has an exact edge (`no_exact_boost`), so this is what one can have there. -/
theorem nine_rays_nearly {S : Fin 4 → Fin 4 → ℝ} (alike : ∀ i j, S i j = S j i) {ε : ℝ}
    (none : ∀ l ∈ ({![1, 1, 0, 0], ![1, -1, 0, 0], ![1, 0, 1, 0], ![1, 0, -1, 0], ![1, 0, 0, 1], ![1, 0, 0, -1], ![1, 3 / 5, 4 / 5, 0], ![1, 3 / 5, 0, 4 / 5], ![1, 0, 3 / 5, 4 / 5]} : Set (Fin 4 → ℝ)), |own S l| ≤ ε) :
    ∀ i j, |S i j - -S 0 0 * g i j| ≤ 3 * ε := by
  have e0 : 0 ≤ ε := (abs_nonneg _).trans (none ![1, 1, 0, 0] (by simp))
  have s01 := alike 1 0
  have s02 := alike 2 0
  have s03 := alike 3 0
  have s12 := alike 2 1
  have s13 := alike 3 1
  have s23 := alike 3 2
  obtain ⟨p1, q1⟩ := abs_le.mp (none ![1, 1, 0, 0] (by simp))
  obtain ⟨p2, q2⟩ := abs_le.mp (none ![1, -1, 0, 0] (by simp))
  obtain ⟨p3, q3⟩ := abs_le.mp (none ![1, 0, 1, 0] (by simp))
  obtain ⟨p4, q4⟩ := abs_le.mp (none ![1, 0, -1, 0] (by simp))
  obtain ⟨p5, q5⟩ := abs_le.mp (none ![1, 0, 0, 1] (by simp))
  obtain ⟨p6, q6⟩ := abs_le.mp (none ![1, 0, 0, -1] (by simp))
  obtain ⟨p7, q7⟩ := abs_le.mp (none ![1, 3 / 5, 4 / 5, 0] (by simp))
  obtain ⟨p8, q8⟩ := abs_le.mp (none ![1, 3 / 5, 0, 4 / 5] (by simp))
  obtain ⟨p9, q9⟩ := abs_le.mp (none ![1, 0, 3 / 5, 4 / 5] (by simp))
  simp [own, Fin.sum_univ_four] at p1 q1 p2 q2 p3 q3 p4 q4 p5 q5 p6 q6 p7 q7 p8 q8 p9 q9
  have t00 : |S 0 0 - -S 0 0 * g 0 0| ≤ 3 * ε := by rw [show g 0 0 = -1 by simp [g, sg], abs_le]; constructor <;> linarith
  have t01 : |S 0 1 - -S 0 0 * g 0 1| ≤ 3 * ε := by rw [show g 0 1 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t02 : |S 0 2 - -S 0 0 * g 0 2| ≤ 3 * ε := by rw [show g 0 2 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t03 : |S 0 3 - -S 0 0 * g 0 3| ≤ 3 * ε := by rw [show g 0 3 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t10 : |S 1 0 - -S 0 0 * g 1 0| ≤ 3 * ε := by rw [show g 1 0 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t11 : |S 1 1 - -S 0 0 * g 1 1| ≤ 3 * ε := by rw [show g 1 1 = 1 by simp [g, sg], abs_le]; constructor <;> linarith
  have t12 : |S 1 2 - -S 0 0 * g 1 2| ≤ 3 * ε := by rw [show g 1 2 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t13 : |S 1 3 - -S 0 0 * g 1 3| ≤ 3 * ε := by rw [show g 1 3 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t20 : |S 2 0 - -S 0 0 * g 2 0| ≤ 3 * ε := by rw [show g 2 0 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t21 : |S 2 1 - -S 0 0 * g 2 1| ≤ 3 * ε := by rw [show g 2 1 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t22 : |S 2 2 - -S 0 0 * g 2 2| ≤ 3 * ε := by rw [show g 2 2 = 1 by simp [g, sg], abs_le]; constructor <;> linarith
  have t23 : |S 2 3 - -S 0 0 * g 2 3| ≤ 3 * ε := by rw [show g 2 3 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t30 : |S 3 0 - -S 0 0 * g 3 0| ≤ 3 * ε := by rw [show g 3 0 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t31 : |S 3 1 - -S 0 0 * g 3 1| ≤ 3 * ε := by rw [show g 3 1 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t32 : |S 3 2 - -S 0 0 * g 3 2| ≤ 3 * ε := by rw [show g 3 2 = 0 by simp [g, sg], abs_le]; constructor <;> linarith
  have t33 : |S 3 3 - -S 0 0 * g 3 3| ≤ 3 * ε := by rw [show g 3 3 = 1 by simp [g, sg], abs_le]; constructor <;> linarith
  intro i j
  fin_cases i <;> fin_cases j
  all_goals first | exact t00 | exact t01 | exact t02 | exact t03 | exact t10 | exact t11 | exact t12 | exact t13 | exact t20 | exact t21 | exact t22 | exact t23 | exact t30 | exact t31 | exact t32 | exact t33

/-- How much an edge has changed at `s`, if it is pushed along the ray `l`: its patches are gaps between neighbouring rays, and every rung of the ladders draws them together by what it leaves (`ladder_bends`, `between_rays_of_light`). -/
noncomputable def pushed (K : Loops) (l : Fin 4 → ℝ) (s : ℝ) : ℝ := ladder (-own (ric K) l) (fun _ => 1) s

/-- What the edge at `s` reads of content that is spread evenly along the ray from `0` to `1`, with the energy `e` for each unit of the way: how far times how heavy, added up. This is what the clocks of edges do read of it (`spread_along`). What lies behind the edge it does not read. -/
noncomputable def readsAlong (e s : ℝ) : ℝ := ∫ c in s..1, 2 * Real.pi * (c - s) * e

theorem readsAlong_eq (e s : ℝ) : readsAlong e s = 2 * Real.pi * e * ((1 - s) ^ 2 / 2) := by
  have h : ∀ c ∈ Set.uIcc s 1, HasDerivAt (fun c : ℝ => 2 * Real.pi * e * ((c - s) ^ 2 / 2)) (2 * Real.pi * (c - s) * e) c := fun c _ => by
    have := ((((hasDerivAt_id c).sub_const s).pow 2).div_const 2).const_mul (2 * Real.pi * e)
    refine this.congr_deriv ?_
    simp
    ring
  rw [readsAlong, intervalIntegral.integral_eq_sub_of_hasDerivAt h (by apply Continuous.intervalIntegrable; fun_prop)]
  ring

/-- **The bet at an edge of light.** Push a small edge along a ray. Its size by echoes, `η` to one, and what its clock reads make up the same whole all the way. Only a steady share may come in from what lies beyond the stretch: `u + v s`. -/
def EdgeCounts (η : ℝ) (K : Loops) (E : Fin 4 → Fin 4 → ℝ) (l : Fin 4 → ℝ) : Prop := ∃ u v : ℝ, ∀ s ∈ Icc (0 : ℝ) 1, η * pushed K l s + readsAlong (own E l) s = u + v * s

/-- **Pushed along light, an edge loses what it stops reading.** So the bet says that rays are drawn together by the energy that crosses them, `2 π / η` to one. -/
theorem edge_counts_iff (η : ℝ) (K : Loops) (E : Fin 4 → Fin 4 → ℝ) (l : Fin 4 → ℝ) : EdgeCounts η K E l ↔ η * own (ric K) l = 2 * Real.pi * own E l := by
  have form : ∀ s, η * pushed K l s + readsAlong (own E l) s = (2 * Real.pi * own E l - η * own (ric K) l) * (s ^ 2 / 2) + (Real.pi * own E l + -(2 * Real.pi * own E l) * s) := fun s => by
    rw [pushed, ladder_moments, readsAlong_eq]
    ring
  constructor
  · rintro ⟨u, v, h⟩
    have h0 := h 0 (by simp)
    have h1 := h 1 (by simp)
    have h2 := h (1 / 2) (by constructor <;> norm_num)
    rw [form] at h0 h1 h2
    linarith
  · intro h
    refine ⟨Real.pi * own E l, -(2 * Real.pi * own E l), fun s _ => ?_⟩
    rw [form, h]
    ring

/-- **The same bet, with the clock itself.** Lay the content out evenly along the ray. Push an edge through it. Its size by echoes, `η` to one, and what its own clock reads of every piece still ahead, make up the same whole all the way, up to a steady share. -/
def ClockCounts (η : ℝ) (K : Loops) (l : Fin 4 → ℝ) {e : ℝ} (C : Content e) : Prop :=
  ∃ read : ℝ → ℝ → ℝ, (∀ s c : ℝ, Reads C.M C.R s (C.R.step c C.mark) (read s c)) ∧ ∃ u v : ℝ, ∀ s ∈ Icc (0 : ℝ) 1, η * pushed K l s + ∫ c in s..1, read s c = u + v * s

/-- The clock itself says what the formula says. -/
theorem clock_counts_iff (η : ℝ) (K : Loops) (E : Fin 4 → Fin 4 → ℝ) (l : Fin 4 → ℝ) (C : Content (own E l)) : ClockCounts η K l C ↔ EdgeCounts η K E l := by
  constructor
  · rintro ⟨read, reads, u, v, h⟩
    refine ⟨u, v, fun s hs => ?_⟩
    rw [readsAlong, ← spread_along C.M C.R C.inward C.all C.steps_add C.weighs C.stands reads s]
    exact h s hs
  · rintro ⟨u, v, h⟩
    exact ⟨fun s c => 2 * Real.pi * (c - s) * own E l, C.reads, u, v, h⟩

/-- **Light is only gathered, never spread,** if the energy along the ray is what drives the steps of something. For then it is never less than nothing, and that is so because light goes one way. So gravity draws together. -/
theorem light_is_only_gathered {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (R : Ray H) {x : H} {η : ℝ} (hη : 0 < η) {K : Loops} {E : Fin 4 → Fin 4 → ℝ} {l : Fin 4 → ℝ}
    (counts : EdgeCounts η K E l) (weighs : Weighs R x (own E l)) : 0 ≤ own (ric K) l := by
  have h := (edge_counts_iff η K E l).mp counts
  have e := energy_is_never_less_than_nothing R weighs
  have : 0 ≤ η * own (ric K) l := by rw [h]; positivity
  exact nonneg_of_mul_nonneg_right this hη

end light

/-! ## Gravity -/

section gravity
open Balls Finset Reconstruction FromTheLaw Matrix

universe u v
variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ}

/-- The bet, for every small edge and every ray of light in the web. -/
def LightEdgesCount (D : Directions L W) (η : ℝ) (E : Place → Matrix (Fin 4) (Fin 4) ℝ) : Prop := ∀ x l, IsLight l → EdgeCounts η (D.leaves x) (fun i j => E x i j) l

theorem own_mix (A B : Fin 4 → Fin 4 → ℝ) (p q : ℝ) (l : Fin 4 → ℝ) : own (fun i j => p * A i j + q * B i j) l = p * own A l + q * own B l := by
  simp only [own, mul_sum, ← sum_add_distrib]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

/-- **No edge of light reads what is the same for everyone.** Add to the energy something that looks alike to all who move, as much as you like and as much at each place as you like. Not one edge notices, and not one ray bends. So what is called the weight of empty space never shows at an edge. (If it differs from place to place, it does show, but in another way: without it energy would not be kept.) -/
theorem no_edge_reads_the_empty (D : Directions L W) (η : ℝ) (E : Place → Matrix (Fin 4) (Fin 4) ℝ) (c : Place → ℝ) : LightEdgesCount D η (fun x => E x + c x • Matrix.of g) ↔ LightEdgesCount D η E := by
  refine forall_congr' fun x => forall_congr' fun l => imp_congr_right fun hl => ?_
  have same : own (fun i j => (E x + c x • Matrix.of g) i j) l = own (fun i j => E x i j) l := by
    have := own_mix (fun i j => E x i j) g 1 (c x) l
    rw [show own g l = 0 from hl, mul_zero, add_zero, one_mul] at this
    rw [← this]
    simp only [own, Matrix.add_apply, Matrix.smul_apply, Matrix.of_apply, smul_eq_mul, one_mul]
  refine (edge_counts_iff _ _ _ _).trans (Iff.trans ?_ (edge_counts_iff _ _ _ _).symm)
  beta_reduce
  rw [same]

variable (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W)
include law

/-- **Gravity at an edge of light.** Let `E` be the energy, and let it be kept. Then two things say the same, to first order beside rest:

* the echoes of every small edge, pushed along light, count what its clock reads, `η` to one,
* Einstein's equation holds for `E`, with the strength `1 / (4 η)` and one constant `Λ`.

The clock of an edge reads what drives the steps (`the_clock_reads_energy`). So what bends light is what moves things, and the `2 π` in the strength is the rate of the clock. `Λ` is what no edge of light can read (`no_edge_reads_the_empty`). Nothing is said here of balls, of their room, or of who moves. -/
theorem gravity_at_an_edge_of_light {η : ℝ} (hη : 0 < η) {E : Place → Matrix (Fin 4) (Fin 4) ℝ} (alike : ∀ x i j, E x i j = E x j i) (kept : ∀ x d, ∑ a, sg a * E (next x a) a d = ∑ a, sg a * E x a d) :
    LightEdgesCount D η E ↔ ∃ Λ : ℝ, ∀ x, Matrix.of (ein (D.leaves x)) + Λ • Matrix.of g = (8 * Real.pi * (1 / (4 * η))) • E x := by
  have hk : 8 * Real.pi * (1 / (4 * η)) = 2 * Real.pi / η := by field_simp; ring
  rw [hk]
  have pi := Real.pi_pos
  have ricIs : ∀ x i j, ric (D.leaves x) i j = ein (D.leaves x) i j + all (D.leaves x) / 2 * g i j := fun x i j => by rw [ein]; ring
  constructor
  · intro h
    have flat : ∀ x, ∃ f : ℝ, ∀ i j, η * ric (D.leaves x) i j + -(2 * Real.pi) * E x i j = f * g i j := fun x => by
      refine ⟨_, light_tells_all_but_one (S := fun i j => η * ric (D.leaves x) i j + -(2 * Real.pi) * E x i j) (fun i j => ?_) fun l hl => ?_⟩
      · have e := ein_alike law D x i j
        have gs : g i j = g j i := by
          by_cases p : i = j
          · rw [p]
          · rw [g, g, ite_eq_right p, ite_eq_right (Ne.symm p)]
        rw [ricIs, ricIs, e, gs, alike x i j]
      · have e := (edge_counts_iff _ _ _ _).mp (h x l hl)
        refine (own_mix (ric (D.leaves x)) (fun i j => E x i j) η (-(2 * Real.pi)) l).trans ?_
        rw [e]
        ring
    choose f hf using flat
    have eq : ∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • (E x + ((f x / η - all (D.leaves x) / 2) * (η / (2 * Real.pi))) • Matrix.of g) := fun x => by
      rw [hk]
      ext i j
      have := hf x i j
      rw [ricIs] at this
      simp only [Matrix.of_apply, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul]
      field_simp
      linear_combination 2 * this
    obtain ⟨Λ, hΛ⟩ := an_extra_is_only_a_constant law D hη eq kept
    exact ⟨Λ, fun x => by rw [← hk]; exact hΛ x⟩
  · rintro ⟨Λ, h⟩ x l hl
    refine (edge_counts_iff _ _ _ _).mpr ?_
    have each : ∀ i j, ric (D.leaves x) i j = 2 * Real.pi / η * E x i j + (all (D.leaves x) / 2 - Λ) * g i j := fun i j => by
      have := congrFun (congrFun (h x) i) j
      simp only [Matrix.of_apply, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul] at this
      rw [ricIs]
      linear_combination this
    have o : own (ric (D.leaves x)) l = 2 * Real.pi / η * own (fun i j => E x i j) l := by
      have m := own_mix (fun i j => E x i j) g (2 * Real.pi / η) (all (D.leaves x) / 2 - Λ) l
      rw [show own g l = 0 from hl, mul_zero, add_zero] at m
      rw [← m]
      simp only [own, each]
    rw [o]
    field_simp

/-- **Gravity, read off the clocks.** At every place and along every ray of light stands content, and what drives its steps is `E`. Then two things say the same:

* the echoes of every small edge, pushed along light, count what the edge's own clock reads,
* Einstein's equation holds for `E`, with one constant.

No formula for the reading is put in, and no `2 π`: the clock has them from the inward steps. -/
theorem gravity_by_the_clocks {η : ℝ} (hη : 0 < η) {E : Place → Matrix (Fin 4) (Fin 4) ℝ} (alike : ∀ x i j, E x i j = E x j i) (kept : ∀ x d, ∑ a, sg a * E (next x a) a d = ∑ a, sg a * E x a d)
    (content : ∀ x l, IsLight l → Content (own (fun i j => E x i j) l)) :
    (∀ x l hl, ClockCounts η (D.leaves x) l (content x l hl)) ↔ ∃ Λ : ℝ, ∀ x, Matrix.of (ein (D.leaves x)) + Λ • Matrix.of g = (8 * Real.pi * (1 / (4 * η))) • E x :=
  (forall_congr' fun x => forall_congr' fun l => forall_congr' fun hl => clock_counts_iff η (D.leaves x) (fun i j => E x i j) l (content x l hl)).trans (gravity_at_an_edge_of_light law D hη alike kept)

/-- **What the clocks in small balls read is the energy,** up to one constant that is the same everywhere. `gravity_in_a_lawful_web` speaks of whatever table `T` the clocks in balls read, and does not say what it is. If edges of light count as well, it is what drives the steps. -/
theorem balls_weigh_energy (B : Edges D) {η : ℝ} (hη : 0 < η) (balls : TwoRulersAgree B η) {E : Place → Matrix (Fin 4) (Fin 4) ℝ} (alike : ∀ x i j, E x i j = E x j i) (kept : ∀ x d, ∑ a, sg a * E (next x a) a d = ∑ a, sg a * E x a d)
    (light : LightEdgesCount D η E) : ∃ T, ClocksRead B T ∧ ∃ c : ℝ, ∀ x, T x = E x + c • Matrix.of g := by
  obtain ⟨T, reads, eq, -⟩ := (gravity_in_a_lawful_web law B hη).mp balls
  obtain ⟨Λ, h⟩ := (gravity_at_an_edge_of_light law D hη alike kept).mp light
  have k0 : 8 * Real.pi * (1 / (4 * η)) ≠ 0 := by have := Real.pi_pos; positivity
  refine ⟨T, reads, -(Λ / (8 * Real.pi * (1 / (4 * η)))), fun x => ?_⟩
  have e := h x
  rw [eq x] at e
  ext i j
  have := congrFun (congrFun e i) j
  simp only [Matrix.of_apply, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul] at this ⊢
  refine mul_left_cancel₀ k0 ?_
  field_simp at this ⊢
  linear_combination this

end gravity
end InsideKernel.LightEdge