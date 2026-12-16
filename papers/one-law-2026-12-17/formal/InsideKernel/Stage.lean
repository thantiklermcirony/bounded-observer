import InsideKernel.Bets

/-!
# Both ways, and there is such a cut

`Bets.lean` shows that the clock of a cut has no choice: if steps along a ray of light lead inward, it stretches them, and the rate is
`2 π`. Here is the way back. Take a clock that stretches steps at the rate `2 π`, and a mirror that turns every step into its opposite. Call
*here* whatever half a round turns into its own mirror image. Then this is one side of a cut, and steps lead into it (`inward_iff_two_pi`).
So *inward* and `2 π` say the same.

In short, of three things any two give the third: steps turn one way only (`Ray`), they lead inward, and the clock keeps the pace `2 π`. Two of the
three ways are here. The third, from *inward* and `2 π` to *one way only*, is Wiesbrock's (1992). It is not checked here.

And all this is about something. One traveller on a ray of light has such a clock, such a mirror and such steps. The marks of this side build
everything, the steps lead inward, and they do something (`Line.there_is_such_a_cut`). In a finite room there is no such thing
(`no_exact_boost`). A finite room can only come near it.

Both facts are known. The example is in Neeb and Olafsson (2017), example 3.16. What is ours is the wording from inside. That inward steps force the pace was also
checked by machine by Davis and by Basa, both in 2026.
-/

open Complex Set Filter Topology MeasureTheory
open scoped InnerProductSpace ComplexConjugate ENNReal

namespace InsideKernel.Bets

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- **A clock and a mirror.** The clock loses nothing, and its times add. The mirror reads everything the other way round: going out and coming
back change places. Looked at twice, everything is as before. The two get along. -/
structure Mirror (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  clock : ℝ → H ≃ₗᵢ[ℂ] H
  start : ∀ x, clock 0 x = x
  adds : ∀ s t x, clock (s + t) x = clock s (clock t x)
  flip : H →ₗᵢ⋆[ℂ] H
  twice : ∀ x, flip (flip x) = x
  turned : ∀ x y, ⟪flip x, flip y⟫_ℂ = ⟪y, x⟫_ℂ
  in_step : ∀ t x, flip (clock t x) = clock t (flip x)

namespace Mirror

variable (M : Mirror H)

/-- **This side** is whatever half a round of the clock turns into its own mirror image. -/
def side : Set H := {x | HalfRound M.clock x (M.flip x)}

/-- Read in the mirror, and backwards, a smooth path is a smooth path. -/
theorem seen_in_the_mirror {p : ℂ → H} {z : ℂ} (h : DifferentiableAt ℂ p (-conj z)) :
    DifferentiableAt ℂ (fun w => M.flip (p (-conj w))) z := by
  have hp := h.hasDerivAt
  set p' := deriv p (-conj z)
  have : HasDerivAt (fun w => M.flip (p (-conj w))) (M.flip (-p')) z := by
    rw [hasDerivAt_iff_isLittleO] at hp ⊢
    have c : Tendsto (fun w : ℂ => -conj w) (𝓝 z) (𝓝 (-conj z)) := continuous_conj.neg.tendsto z
    have l := (hp.comp_tendsto c).norm_norm
    refine Asymptotics.IsLittleO.of_norm_norm (l.congr (fun w => ?_) fun w => ?_)
    · have e : M.flip (p (-conj w)) - M.flip (p (-conj z)) - (w - z) • M.flip (-p')
          = M.flip (p (-conj w) - p (-conj z) - (-conj w - -conj z) • p') := by
        rw [map_sub, map_sub, map_neg, M.flip.map_smulₛₗ]
        simp only [map_sub, map_neg, Complex.conj_conj, smul_neg]
        rw [← neg_smul]
        congr 2
        ring
      rw [e, M.flip.norm_map]
      rfl
    · simp only [Function.comp_apply]
      rw [show -conj w - -conj z = -conj (w - z) by simp [sub_eq_add_neg, add_comm], norm_neg, Complex.norm_conj]
  exact this.differentiableAt

/-- What this side compares with the mirror image of itself is the same, whichever of the two one looks at in the mirror. -/
theorem meets {w x : H} (hw : w ∈ M.side) (hx : x ∈ M.side) : ⟪M.flip w, x⟫_ℂ = ⟪w, M.flip x⟫_ℂ := by
  obtain ⟨q, hq, ⟨Q, hQ⟩, q0, q1⟩ := hw
  obtain ⟨p, hp, ⟨P, hP⟩, p0, p1⟩ := hx
  let r : ℂ → H := fun z => q (-z - I / 2)
  let G : ℂ → ℂ := fun z => ⟪r (-conj z), p z⟫_ℂ
  have low : ∀ z : ℂ, (-z - I / 2).im = -z.im - 1 / 2 := fun z => by simp
  have flat : ∀ z : ℂ, (-conj z).im = z.im := fun z => by simp
  have to_half : ∀ z ∈ Half, -z - I / 2 ∈ Half := fun z hz => by
    simp only [Half, mem_preimage, mem_Ioo, low] at hz ⊢
    constructor <;> linarith [hz.1, hz.2]
  have to_half' : ∀ z ∈ closure Half, -z - I / 2 ∈ closure Half := fun z hz => by
    rw [closure_half] at hz ⊢
    simp only [mem_preimage, mem_Icc, low] at hz ⊢
    constructor <;> linarith [hz.1, hz.2]
  have turn : ∀ z ∈ Half, -conj z ∈ Half := fun z hz => by
    simpa only [Half, mem_preimage, flat] using hz
  have turn' : ∀ z ∈ closure Half, -conj z ∈ closure Half := fun z hz => by
    rw [closure_half] at hz ⊢
    simpa only [mem_preimage, flat] using hz
  have hG : DiffContOnCl ℂ G Half := by
    refine ⟨fun z hz => ?_, ?_⟩
    · have inner : DifferentiableAt ℂ r (-conj z) :=
        (hq.differentiableAt isOpen_half (to_half _ (turn z hz))).comp (-conj z) (by fun_prop)
      exact ((mirror inner).clm_apply (hp.differentiableAt isOpen_half hz)).differentiableWithinAt
    · have h1 : ContinuousOn (fun z => r (-conj z)) (closure Half) :=
        hq.continuousOn.comp (by fun_prop) fun z hz => to_half' _ (turn' z hz)
      exact h1.inner hp.continuousOn
  have bound : ∀ z ∈ Half, ‖G z‖ ≤ Q * P := fun z hz =>
    (norm_inner_le_norm _ _).trans (mul_le_mul (hQ _ (to_half _ (turn z hz))) (hP z hz) (norm_nonneg _)
      ((norm_nonneg _).trans (hQ _ (to_half _ (turn z hz)))))
  have G_top : ∀ s : ℝ, G s = ⟪M.flip w, x⟫_ℂ := fun s => by
    have e : r (-conj (s : ℂ)) = M.clock s (M.flip w) := by
      rw [← q1 s]
      simp only [r, Complex.conj_ofReal, neg_neg]
    simp only [G]
    rw [e, p0, LinearIsometryEquiv.inner_map_map]
  have G_bottom : ∀ s : ℝ, G (s - I / 2) = ⟪w, M.flip x⟫_ℂ := fun s => by
    have e : r (-conj ((s : ℂ) - I / 2)) = M.clock s w := by
      rw [← q0 s]
      simp only [r, map_sub, map_div₀, Complex.conj_ofReal, Complex.conj_I, map_ofNat]
      congr 1
      ring
    simp only [G]
    rw [e, p1, LinearIsometryEquiv.inner_map_map]
  by_contra ne
  set c := ⟪M.flip w, x⟫_ℂ
  set d := ⟪w, M.flip x⟫_ℂ
  have dc : d - c ≠ 0 := sub_ne_zero.mpr (Ne.symm ne)
  have hf : DiffContOnCl ℂ (fun z => (d - c)⁻¹ * (G z - c)) Half := by
    have h := (hG.sub_const c).const_smul (d - c)⁻¹
    exact h
  have fb : ∀ z ∈ Half, ‖(d - c)⁻¹ * (G z - c)‖ ≤ ‖(d - c)⁻¹‖ * (Q * P + ‖c‖) := fun z hz => by
    rw [norm_mul]
    exact mul_le_mul_of_nonneg_left ((norm_sub_le _ _).trans (by linarith [bound z hz])) (norm_nonneg _)
  have top : ∀ z : ℂ, z.im = 0 → ((d - c)⁻¹ * (G z - c)).im = 0 := fun z hz => by
    obtain ⟨s, rfl⟩ : ∃ s : ℝ, z = s := ⟨z.re, Complex.ext (by simp) (by simp [hz])⟩
    rw [G_top]
    simp
  have bottom : ∀ z : ℂ, z.im = -(1 / 2) → ((d - c)⁻¹ * (G z - c)).im = 0 := fun z hz => by
    obtain ⟨s, rfl⟩ : ∃ s : ℝ, z = s - I / 2 := ⟨z.re, Complex.ext (by simp) (by simp [hz])⟩
    rw [G_bottom, inv_mul_cancel₀ dc]
    simp
  have same := still_between_two_edges hf fb top bottom (z := ((0 : ℝ) : ℂ)) (w := ((0 : ℝ) : ℂ) - I / 2)
    (by rw [closure_half]; simp) (by rw [closure_half]; simp)
  simp only [G_top, G_bottom, sub_self, mul_zero] at same
  rw [inv_mul_cancel₀ dc] at same
  exact zero_ne_one same

/-- **A clock and a mirror make a cut.** On the other side stands whatever is seen in the mirror as something on this side. -/
def cut : Cut H where
  here := M.side
  there := {y | M.flip y ∈ M.side}
  clock := M.clock
  start := M.start
  stays_here := by
    rintro s x ⟨p, hp, ⟨P, hP⟩, p0, p1⟩
    have im : ∀ z : ℂ, (z + s).im = z.im := fun z => by simp
    have into : ∀ z ∈ Half, z + s ∈ Half := fun z hz => by simpa only [Half, mem_preimage, im] using hz
    have into' : ∀ z ∈ closure Half, z + s ∈ closure Half := fun z hz => by
      rw [closure_half] at hz ⊢
      simpa only [mem_preimage, im] using hz
    refine ⟨fun z => p (z + s), ⟨fun z hz => ?_, ?_⟩, ⟨P, fun z hz => hP _ (into z hz)⟩, fun t => ?_, fun t => ?_⟩
    · exact ((hp.differentiableAt isOpen_half (into z hz)).comp z (by fun_prop)).differentiableWithinAt
    · exact hp.continuousOn.comp (by fun_prop) into'
    · change p ((t : ℂ) + s) = M.clock t _
      rw [show (t : ℂ) + s = ((t + s : ℝ) : ℂ) by push_cast; rfl, p0, ← M.adds]
    · change p ((t : ℂ) - I / 2 + s) = M.clock t (M.flip _)
      rw [show (t : ℂ) - I / 2 + s = ((t + s : ℝ) : ℂ) - I / 2 by push_cast; ring, p1, M.in_step, ← M.adds]
  stays_there := by
    intro s y hy
    change M.flip (M.clock s y) ∈ M.side
    rw [M.in_step]
    obtain ⟨p, hp, ⟨P, hP⟩, p0, p1⟩ := hy
    have im : ∀ z : ℂ, (z + s).im = z.im := fun z => by simp
    have into : ∀ z ∈ Half, z + s ∈ Half := fun z hz => by simpa only [Half, mem_preimage, im] using hz
    have into' : ∀ z ∈ closure Half, z + s ∈ closure Half := fun z hz => by
      rw [closure_half] at hz ⊢
      simpa only [mem_preimage, im] using hz
    refine ⟨fun z => p (z + s), ⟨fun z hz => ?_, ?_⟩, ⟨P, fun z hz => hP _ (into z hz)⟩, fun t => ?_, fun t => ?_⟩
    · exact ((hp.differentiableAt isOpen_half (into z hz)).comp z (by fun_prop)).differentiableWithinAt
    · exact hp.continuousOn.comp (by fun_prop) into'
    · change p ((t : ℂ) + s) = M.clock t _
      rw [show (t : ℂ) + s = ((t + s : ℝ) : ℂ) by push_cast; rfl, p0, ← M.adds]
    · change p ((t : ℂ) - I / 2 + s) = M.clock t (M.flip _)
      rw [show (t : ℂ) - I / 2 + s = ((t + s : ℝ) : ℂ) - I / 2 by push_cast; ring, p1, M.in_step, ← M.adds]
  apart := by
    intro x hx y hy
    have e := M.meets hy hx
    rw [M.twice, M.turned] at e
    rw [← inner_conj_symm] at e ⊢
    rw [Complex.conj_im, neg_eq_zero]
    exact Complex.conj_eq_iff_im.mp e
  half_here := fun x hx => ⟨M.flip x, by
    change M.flip (M.flip x) ∈ M.side
    rwa [M.twice], hx⟩
  half_there := by
    intro y hy
    refine ⟨M.flip y, hy, ?_⟩
    obtain ⟨p, hp, ⟨P, hP⟩, p0, p1⟩ := hy
    have flat : ∀ z : ℂ, (-conj z).im = z.im := fun z => by simp
    have turn : ∀ z ∈ Half, -conj z ∈ Half := fun z hz => by
      simpa only [Half, mem_preimage, flat] using hz
    have turn' : ∀ z ∈ closure Half, -conj z ∈ closure Half := fun z hz => by
      rw [closure_half] at hz ⊢
      simpa only [mem_preimage, flat] using hz
    refine ⟨fun z => M.flip (p (-conj z)), ⟨fun z hz => ?_, ?_⟩, ⟨P, fun z hz => ?_⟩, fun t => ?_, fun t => ?_⟩
    · exact (M.seen_in_the_mirror (hp.differentiableAt isOpen_half (turn z hz))).differentiableWithinAt
    · exact M.flip.continuous.comp_continuousOn (hp.continuousOn.comp (by fun_prop) turn')
    · rw [M.flip.norm_map]
      exact hP _ (turn z hz)
    · have := p0 (-t)
      push_cast at this
      change M.flip (p (-conj (t : ℂ))) = M.clock (-t) y
      rw [Complex.conj_ofReal, this, M.in_step, M.twice]
    · have := p1 (-t)
      push_cast at this
      change M.flip (p (-conj ((t : ℂ) - I / 2))) = M.clock (-t) (M.flip y)
      rw [map_sub, map_div₀, Complex.conj_ofReal, Complex.conj_I, map_ofNat,
        show -((t : ℂ) - -I / 2) = -t - I / 2 by ring, this, M.twice, M.in_step]

/-- **At the rate two pi, steps lead inward.** Let the mirror turn every step into its opposite, and let the clock draw steps in by
`exp (-2 π t)`. Then a step forward leads this side into itself. -/
theorem two_pi_leads_inward (R : Ray H) (opposite : ∀ (a : ℝ) x, M.flip (R.step a x) = R.step ((-a : ℝ) : ℂ) (M.flip x))
    (stretch : ∀ t a : ℝ, 0 ≤ a → ∀ x, M.clock t (R.step a x) = R.step ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ) (M.clock t x))
    {a : ℝ} (ha : 0 ≤ a) {x : H} (hx : x ∈ M.side) : R.step a x ∈ M.side := by
  rcases ha.eq_or_lt with rfl | ha
  · simpa [R.stay] using hx
  obtain ⟨p, hp, ⟨P, hP⟩, p0, p1⟩ := hx
  let b : ℂ → ℂ := fun z => cexp (-(2 * Real.pi * z)) * a
  have b_im : ∀ z : ℂ, (b z).im = Real.exp (-(2 * Real.pi * z.re)) * Real.sin (-(2 * Real.pi * z.im)) * a := fun z => by
    simp only [b, im_mul_ofReal, Complex.exp_im]
    congr 3 <;> simp
  have b_up : ∀ z ∈ closure Half, 0 ≤ (b z).im := fun z hz => by
    rw [closure_half] at hz
    rw [b_im]
    have h1 : 0 ≤ Real.sin (-(2 * Real.pi * z.im)) :=
      Real.sin_nonneg_of_nonneg_of_le_pi (by nlinarith [Real.pi_pos, hz.2]) (by nlinarith [Real.pi_pos, hz.1])
    positivity
  have b_in : ∀ z ∈ Half, 0 < (b z).im := fun z hz => by
    rw [b_im]
    have h1 : 0 < Real.sin (-(2 * Real.pi * z.im)) :=
      Real.sin_pos_of_pos_of_lt_pi (by nlinarith [Real.pi_pos, hz.2]) (by nlinarith [Real.pi_pos, hz.1])
    positivity
  have b_diff : Differentiable ℂ b := by fun_prop
  refine ⟨fun z => R.step (b z) (p z), ⟨fun z hz => ?_, R.together b_diff.continuous.continuousOn b_up hp.continuousOn⟩,
    ⟨P, fun z hz => ?_⟩, fun t => ?_, fun t => ?_⟩
  · have h2 : DifferentiableAt ℂ (fun w => R.step (b w)) z :=
      ((R.smooth.differentiableAt ((isOpen_lt continuous_const continuous_im).mem_nhds (b_in z hz)))).comp z (b_diff z)
    exact (h2.clm_apply (hp.differentiableAt isOpen_half hz)).differentiableWithinAt
  · refine ((R.step (b z)).le_opNorm _).trans ?_
    have := R.never_more _ (b_in z hz).le
    nlinarith [norm_nonneg (p z), hP z hz]
  · have e : b t = ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ) := by
      simp only [b]
      push_cast
      rfl
    simp only [e]
    rw [p0, stretch t a ha.le]
  · have e : b (t - I / 2) = ((-(Real.exp (-(2 * Real.pi * t)) * a) : ℝ) : ℂ) := by
      simp only [b]
      rw [show -(2 * (Real.pi : ℂ) * (t - I / 2)) = -(2 * Real.pi * t) + Real.pi * I by ring, Complex.exp_add, Complex.exp_pi_mul_I]
      push_cast
      ring
    simp only [e]
    rw [p1, ← M.in_step, ← opposite, ← stretch t a ha.le, M.in_step]

/-- **Inward and two pi say the same.** A clock and a mirror are given, and steps along a ray of light that the mirror turns round. Let the marks
of this side be enough to build everything. Then steps lead inward exactly if the clock draws them in by `exp (-2 π t)`. -/
theorem inward_iff_two_pi (R : Ray H) (opposite : ∀ (a : ℝ) x, M.flip (R.step a x) = R.step ((-a : ℝ) : ℂ) (M.flip x))
    (all : Dense (Submodule.span ℂ M.side : Set H)) :
    (∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) ↔
      ∀ t a : ℝ, 0 ≤ a → ∀ x, M.clock t (R.step a x) = R.step ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ) (M.clock t x) := by
  refine ⟨fun inward t a ha x => clock_stretches_steps M.cut R inward all ?_ ha t x, fun stretch a ha x hx =>
    M.two_pi_leads_inward R opposite stretch ha hx⟩
  have onto : DenseRange M.flip := (Function.RightInverse.surjective M.twice).denseRange
  refine (onto.dense_image M.flip.continuous all).mono ?_
  rintro _ ⟨x, hx, rfl⟩
  induction hx using Submodule.span_induction with
  | mem x hx => exact Submodule.subset_span (by change M.flip (M.flip x) ∈ M.side; rwa [M.twice])
  | zero => simp
  | add u v _ _ hu hv => rw [map_add]; exact Submodule.add_mem _ hu hv
  | smul c v _ hv => rw [M.flip.map_smulₛₗ]; exact Submodule.smul_mem _ _ hv

end Mirror

/-! ### One traveller on a ray of light -/

namespace Line

/-- What one traveller on a ray of light can leave: one number for every rate `exp u` at which it can turn. -/
noncomputable abbrev Marks := Lp ℂ 2 (volume : Measure ℝ)

noncomputable def shift (c : ℝ) : Marks →ₗᵢ[ℂ] Marks :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun u => u - c) (measurePreserving_sub_right volume c)

theorem shift_apply (c : ℝ) (f : Marks) : shift c f =ᵐ[volume] fun u => f (u - c) :=
  Lp.coeFn_compMeasurePreserving f (measurePreserving_sub_right volume c)

theorem shift_add (a b : ℝ) (f : Marks) : shift (a + b) f = shift a (shift b f) := by
  refine Lp.ext ?_
  have h := (measurePreserving_sub_right (volume : Measure ℝ) a).quasiMeasurePreserving.ae (shift_apply b f)
  filter_upwards [shift_apply (a + b) f, shift_apply a (shift b f), h] with u h1 h2 h3
  rw [h1, h2, h3]
  congr 1
  ring

theorem shift_zero (f : Marks) : shift 0 f = f := by
  refine Lp.ext ?_
  filter_upwards [shift_apply 0 f] with u h
  rw [h, sub_zero]

/-- The clock: in a time `t` every rate is drawn in by `exp (-2 π t)`. -/
noncomputable def clock (t : ℝ) : Marks ≃ₗᵢ[ℂ] Marks :=
  LinearIsometryEquiv.ofSurjective (shift (2 * Real.pi * t)) fun f =>
    ⟨shift (-(2 * Real.pi * t)) f, by rw [← shift_add, add_neg_cancel, shift_zero]⟩

theorem clock_eq (t : ℝ) (f : Marks) : clock t f = shift (2 * Real.pi * t) f := rfl

theorem star_apply (f : Marks) : (star f : Marks) =ᵐ[volume] fun u => conj (f u) := Lp.coeFn_star f

/-- The mirror. -/
noncomputable def flip : Marks →ₗᵢ⋆[ℂ] Marks where
  toFun f := star f
  map_add' f g := by
    refine Lp.ext ?_
    filter_upwards [star_apply (f + g), Lp.coeFn_add f g, Lp.coeFn_add (star f) (star g), star_apply f, star_apply g] with u h1 h2 h3 h4 h5
    rw [h1, h3, h2, Pi.add_apply, Pi.add_apply, h4, h5, map_add]
  map_smul' c f := by
    refine Lp.ext ?_
    filter_upwards [star_apply (c • f), Lp.coeFn_smul c f, Lp.coeFn_smul (conj c) (star f), star_apply f] with u h1 h2 h3 h4
    rw [h1, h3, h2, Pi.smul_apply, Pi.smul_apply, h4, smul_eq_mul, smul_eq_mul, map_mul]
  norm_map' f := by
    refine le_antisymm (Lp.norm_le_norm_of_ae_le ?_) (Lp.norm_le_norm_of_ae_le ?_)
    · filter_upwards [star_apply f] with u h
      change ‖(star f : Marks) u‖ ≤ ‖f u‖
      rw [h, RCLike.norm_conj]
    · filter_upwards [star_apply f] with u h
      change ‖f u‖ ≤ ‖(star f : Marks) u‖
      rw [h, RCLike.norm_conj]

theorem flip_apply (f : Marks) : flip f =ᵐ[volume] fun u => conj (f u) := star_apply f

/-- One traveller on a ray of light has a clock and a mirror. -/
noncomputable def traveller : Mirror Marks where
  clock := clock
  start x := by rw [clock_eq, mul_zero, shift_zero]
  adds s t x := by rw [clock_eq, clock_eq, clock_eq, ← shift_add]; congr 2; ring
  flip := flip
  twice f := star_star f
  turned f g := by
    rw [L2.inner_def, L2.inner_def]
    refine integral_congr_ae ?_
    filter_upwards [flip_apply f, flip_apply g] with u h1 h2
    rw [h1, h2]
    simp [RCLike.inner_apply, mul_comm]
  in_step t f := by
    refine Lp.ext ?_
    have h := (measurePreserving_sub_right (volume : Measure ℝ) (2 * Real.pi * t)).quasiMeasurePreserving.ae (flip_apply f)
    filter_upwards [flip_apply (clock t f), shift_apply (2 * Real.pi * t) f, shift_apply (2 * Real.pi * t) (flip f), h] with u h1 h2 h3 h4
    rw [h1, clock_eq, clock_eq, h2, h3, h4]

/-! steps -/

/-- How far a traveller with the rate `exp u` has turned when it is moved on by `b`. -/
noncomputable def turned (b : ℂ) (u : ℝ) : ℂ := cexp (I * b * Real.exp u)

theorem turned_norm (b : ℂ) (u : ℝ) : ‖turned b u‖ = Real.exp (-(b.im * Real.exp u)) := by
  rw [turned, Complex.norm_exp]
  congr 1
  simp [mul_re, mul_im, -Complex.ofReal_exp]

theorem turned_le {b : ℂ} (hb : 0 ≤ b.im) (u : ℝ) : ‖turned b u‖ ≤ 1 := by
  rw [turned_norm, Real.exp_le_one_iff, neg_nonpos]
  positivity

theorem turned_continuous (b : ℂ) : Continuous (turned b) := by
  unfold turned
  fun_prop

theorem turned_mem {b : ℂ} (hb : 0 ≤ b.im) : MemLp (turned b) ∞ (volume : Measure ℝ) :=
  memLp_top_of_bound (turned_continuous b).aestronglyMeasurable 1 (ae_of_all _ (turned_le hb))

/-- Multiply, rate by rate. -/
noncomputable def times : Lp ℂ ∞ (volume : Measure ℝ) →L[ℂ] Marks →L[ℂ] Marks :=
  (ContinuousLinearMap.mul ℂ ℂ).holderL volume ∞ 2 2

theorem times_apply {g : ℝ → ℂ} (hg : MemLp g ∞ (volume : Measure ℝ)) (f : Marks) :
    times (hg.toLp g) f =ᵐ[volume] fun u => g u * f u := by
  have h := (ContinuousLinearMap.mul ℂ ℂ).coeFn_holder (r := 2) (hg.toLp g) f
  filter_upwards [h, hg.coeFn_toLp] with u h1 h2
  rw [times, ContinuousLinearMap.holderL_apply_apply, h1, ContinuousLinearMap.mul_apply', h2]

theorem times_norm (g : Lp ℂ ∞ (volume : Measure ℝ)) : ‖times g‖ ≤ ‖g‖ := by
  refine (ContinuousLinearMap.le_opNorm _ _).trans ?_
  have h : ‖times‖ ≤ 1 := ((ContinuousLinearMap.mul ℂ ℂ).norm_holderL_le).trans (ContinuousLinearMap.opNorm_mul_le ℂ ℂ)
  nlinarith [norm_nonneg g]

/-- The table of turns, as one thing. -/
noncomputable def turns (b : ℂ) : Lp ℂ ∞ (volume : Measure ℝ) := if h : 0 ≤ b.im then (turned_mem h).toLp _ else 0

/-- A step along the ray. -/
noncomputable def step (b : ℂ) : Marks →L[ℂ] Marks := times (turns b)

theorem step_apply {b : ℂ} (hb : 0 ≤ b.im) (f : Marks) : step b f =ᵐ[volume] fun u => turned b u * f u := by
  rw [step, turns, dite_eq_left hb]
  exact times_apply _ f

theorem turns_norm (b : ℂ) : ‖turns b‖ ≤ 1 := by
  unfold turns
  split_ifs with hb
  · refine Lp.norm_le_of_ae_bound_top zero_le_one ?_
    filter_upwards [(turned_mem hb).coeFn_toLp] with u h
    rw [h]
    exact turned_le hb u
  · simp

/-- How fast a turn changes with the step. -/
theorem slope_le {b : ℂ} (hb : 0 < b.im) (u : ℝ) : ‖I * Real.exp u * turned b u‖ ≤ 1 / b.im := by
  rw [norm_mul, norm_mul, Complex.norm_I, one_mul, turned_norm, Complex.norm_real, Real.norm_of_nonneg (Real.exp_pos u).le,
    Real.exp_neg, le_div_iff₀ hb, ← div_eq_mul_inv, div_mul_eq_mul_div, div_le_one (Real.exp_pos _)]
  have := Real.add_one_le_exp (b.im * Real.exp u)
  nlinarith

theorem slope_mem {b : ℂ} (hb : 0 < b.im) : MemLp (fun u : ℝ => I * Real.exp u * turned b u) ∞ (volume : Measure ℝ) :=
  memLp_top_of_bound (by have := turned_continuous b; fun_prop) (1 / b.im) (ae_of_all _ (slope_le hb))

/-- What is left of a small change, once its first part is taken off, is as small as the square of the change. -/
theorem rest_le {b h : ℂ} (hb : 0 < b.im) (hh : ‖h‖ ≤ b.im / 2) (u : ℝ) :
    ‖turned (b + h) u - turned b u - h * (I * Real.exp u * turned b u)‖ ≤ 8 / b.im ^ 2 * ‖h‖ ^ 2 := by
  set p := Real.exp u
  have p0 : 0 < p := Real.exp_pos u
  have e : turned (b + h) u - turned b u - h * (I * p * turned b u) = turned b u * (cexp (I * h * p) - 1 - I * h * p) := by
    simp only [turned]
    rw [show I * (b + h) * (Real.exp u : ℂ) = I * b * Real.exp u + I * h * Real.exp u by ring, Complex.exp_add]
    ring
  have n : ‖I * h * (p : ℂ)‖ = ‖h‖ * p := by
    rw [norm_mul, norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Real.norm_of_nonneg p0.le]
  have r := Complex.norm_exp_sub_sum_le_norm_mul_exp (I * h * p) 2
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, pow_zero, Nat.factorial_zero, Nat.cast_one, div_one, zero_add, pow_one,
    Nat.factorial_one, n] at r
  rw [e, norm_mul, turned_norm, show cexp (I * h * p) - 1 - I * h * p = cexp (I * h * p) - (1 + I * h * p) by ring]
  have small : ‖h‖ * p ≤ b.im * p / 2 := by nlinarith
  have grow : Real.exp (‖h‖ * p) ≤ Real.exp (b.im * p / 2) := Real.exp_le_exp.mpr small
  have quad : (b.im * p / 2) ^ 2 / 2 ≤ Real.exp (b.im * p / 2) := by
    have := Real.quadratic_le_exp_of_nonneg (x := b.im * p / 2) (by positivity)
    nlinarith [mul_pos hb p0]
  have split : Real.exp (-(b.im * p)) * (Real.exp (b.im * p / 2) * Real.exp (b.im * p / 2)) = 1 := by
    rw [← Real.exp_add, ← Real.exp_add, ← Real.exp_zero]
    congr 1
    ring
  have E := Real.exp_pos (-(b.im * p))
  have X := Real.exp_pos (b.im * p / 2)
  calc Real.exp (-(b.im * p)) * ‖cexp (I * h * p) - (1 + I * h * p)‖
      ≤ Real.exp (-(b.im * p)) * ((‖h‖ * p) ^ 2 * Real.exp (b.im * p / 2)) :=
        mul_le_mul_of_nonneg_left (r.trans (mul_le_mul_of_nonneg_left grow (by positivity))) E.le
    _ = 8 / b.im ^ 2 * ‖h‖ ^ 2 * (Real.exp (-(b.im * p)) * ((b.im * p / 2) ^ 2 / 2 * Real.exp (b.im * p / 2))) := by
        field_simp
        ring
    _ ≤ 8 / b.im ^ 2 * ‖h‖ ^ 2 * (Real.exp (-(b.im * p)) * (Real.exp (b.im * p / 2) * Real.exp (b.im * p / 2))) := by
        gcongr
    _ = 8 / b.im ^ 2 * ‖h‖ ^ 2 := by rw [split, mul_one]

theorem turns_smooth {b : ℂ} (hb : 0 < b.im) : DifferentiableAt ℂ turns b := by
  have : HasDerivAt turns ((slope_mem hb).toLp _) b := by
    rw [hasDerivAt_iff_isLittleO_nhds_zero]
    refine Asymptotics.IsBigO.trans_isLittleO (g := fun h : ℂ => h ^ 2) ?_ (Asymptotics.isLittleO_pow_id one_lt_two)
    refine Asymptotics.IsBigO.of_bound (8 / b.im ^ 2) ?_
    have near : ∀ᶠ h : ℂ in 𝓝 0, ‖h‖ < b.im / 2 := by
      have : Tendsto (fun h : ℂ => ‖h‖) (𝓝 0) (𝓝 0) := by simpa using (continuous_norm (E := ℂ)).tendsto 0
      exact this.eventually (gt_mem_nhds (by positivity))
    filter_upwards [near] with h hh
    have up : 0 ≤ (b + h).im := by
      have := (abs_le.mp (Complex.abs_im_le_norm h)).1
      rw [Complex.add_im]
      linarith
    rw [turns, turns, dite_eq_left up, dite_eq_left hb.le]
    refine Lp.norm_le_of_ae_bound_top (by positivity) ?_
    filter_upwards [Lp.coeFn_sub ((turned_mem up).toLp _ - (turned_mem hb.le).toLp _) (h • (slope_mem hb).toLp _),
      Lp.coeFn_sub ((turned_mem up).toLp _) ((turned_mem hb.le).toLp _), Lp.coeFn_smul h ((slope_mem hb).toLp _),
      (turned_mem up).coeFn_toLp, (turned_mem hb.le).coeFn_toLp, (slope_mem hb).coeFn_toLp] with u h1 h2 h3 h4 h5 h6
    rw [h1, Pi.sub_apply, h2, Pi.sub_apply, h3, Pi.smul_apply, h4, h5, h6, smul_eq_mul, norm_pow]
    exact rest_le hb hh.le u
  exact this.differentiableAt

theorem size_is_a_sum (f : Marks) : ‖f‖ ^ 2 = ∫ u, ‖f u‖ ^ 2 := by
  have h : ((‖f‖ : ℂ)) ^ 2 = ((∫ u, ‖f u‖ ^ 2 : ℝ) : ℂ) := by
    have e := inner_self_eq_norm_sq_to_K (𝕜 := ℂ) f
    rw [L2.inner_def] at e
    rw [← integral_complex_ofReal]
    refine Eq.trans e.symm (integral_congr_ae (ae_of_all _ fun u => ?_))
    simp
  exact_mod_cast h

/-- Small changes of the step make small changes. -/
theorem step_steady (f : Marks) : ContinuousOn (fun b => step b f) {b | 0 ≤ b.im} := by
  intro b hb
  have hb : 0 ≤ b.im := hb
  rw [ContinuousWithinAt, tendsto_iff_norm_sub_tendsto_zero]
  have sq : Tendsto (fun c => ‖step c f - step b f‖ ^ 2) (𝓝[{b | 0 ≤ b.im}] b) (𝓝 0) := by
    have whole : Integrable (fun u => 4 * ‖f u‖ ^ 2) (volume : Measure ℝ) :=
      ((memLp_two_iff_integrable_sq_norm (Lp.aestronglyMeasurable f)).mp (Lp.memLp f)).const_mul 4
    have lim : Tendsto (fun c => ∫ u, ‖(turned c u - turned b u) * f u‖ ^ 2) (𝓝[{b | 0 ≤ b.im}] b)
        (𝓝 (∫ u : ℝ, (0 : ℝ))) := by
      refine tendsto_integral_filter_of_dominated_convergence (fun u => 4 * ‖f u‖ ^ 2) ?_ ?_ whole ?_
      · refine Eventually.of_forall fun c => ?_
        exact ((((turned_continuous c).sub (turned_continuous b)).aestronglyMeasurable.mul (Lp.aestronglyMeasurable f)).norm).pow 2
      · filter_upwards [self_mem_nhdsWithin] with c hc
        refine ae_of_all _ fun u => ?_
        rw [Real.norm_of_nonneg (by positivity), norm_mul, mul_pow]
        have : ‖turned c u - turned b u‖ ≤ 2 := (norm_sub_le _ _).trans (by linarith [turned_le hc u, turned_le hb u])
        have q : ‖turned c u - turned b u‖ ^ 2 ≤ 4 := by nlinarith [norm_nonneg (turned c u - turned b u)]
        exact mul_le_mul_of_nonneg_right q (by positivity)
      · refine ae_of_all _ fun u => ?_
        have c1 : Continuous fun c : ℂ => ‖(turned c u - turned b u) * f u‖ ^ 2 := by unfold turned; fun_prop
        have := c1.tendsto b
        simp only [sub_self, zero_mul, norm_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow] at this
        exact this.mono_left nhdsWithin_le_nhds
    rw [integral_zero] at lim
    refine lim.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with c hc
    rw [size_is_a_sum]
    refine integral_congr_ae ?_
    filter_upwards [Lp.coeFn_sub (step c f) (step b f), step_apply hc f, step_apply hb f] with u h1 h2 h3
    rw [h1, Pi.sub_apply, h2, h3, sub_mul]
  have root := sq.sqrt
  simpa [Real.sqrt_sq (norm_nonneg _)] using root

/-- **One traveller on a ray of light.** Steps turn it one way only. -/
noncomputable def ray : Ray Marks where
  step := step
  stay := by
    refine ContinuousLinearMap.ext fun f => Lp.ext ?_
    filter_upwards [step_apply (b := 0) (by simp) f] with u h
    rw [h]
    simp [turned]
  never_more b _ := (times_norm _).trans (turns_norm b)
  smooth := fun b hb => ((times.differentiableAt).comp b (turns_smooth hb)).differentiableWithinAt
  steady := step_steady
  back a x y := by
    rw [L2.inner_def, L2.inner_def]
    refine integral_congr_ae ?_
    filter_upwards [step_apply (b := -(a : ℂ)) (by simp) y, step_apply (b := (a : ℂ)) (by simp) x] with u h1 h2
    rw [h1, h2]
    have e : conj (turned (-(a : ℂ)) u) = turned a u := by
      simp only [turned]
      rw [← Complex.exp_conj]
      congr 1
      simp only [map_mul, map_neg, Complex.conj_I, Complex.conj_ofReal]
      ring
    simp only [RCLike.inner_apply, map_mul, e]
    ring

/-! a mark on this side -/

theorem quick : MemLp (fun u : ℝ => Real.exp (-(u ^ 2) / 4)) 2 (volume : Measure ℝ) := by
  rw [memLp_two_iff_integrable_sq (by fun_prop)]
  refine (integrable_exp_neg_mul_sq (b := 1 / 2) (by norm_num)).congr (ae_of_all _ fun u => ?_)
  simp only
  rw [← Real.exp_natCast_mul]
  congr 1
  push_cast
  ring

/-- What dies out fast enough can be a mark. -/
theorem tame {f : ℝ → ℂ} (hf : Continuous f) (C : ℝ) (h : ∀ u, ‖f u‖ ≤ C * Real.exp (-(u ^ 2) / 4)) : MemLp f 2 (volume : Measure ℝ) :=
  quick.of_le_mul hf.aestronglyMeasurable (ae_of_all _ fun u => by rw [Real.norm_of_nonneg (Real.exp_pos _).le]; exact h u)

/-- A hump, leaning by `w`. -/
noncomputable def lean (w : ℂ) (u : ℝ) : ℂ := cexp (-(u : ℂ) ^ 2 / 2 + u * w)

theorem lean_continuous (w : ℂ) : Continuous (lean w) := by unfold lean; fun_prop

theorem lean_norm (w : ℂ) (u : ℝ) : ‖lean w u‖ = Real.exp (-(u ^ 2) / 2 + u * w.re) := by
  rw [lean, Complex.norm_exp]
  congr 1
  simp [← Complex.ofReal_pow]

/-- However steeply a hump leans, it dies out fast. -/
theorem hump_le (c u : ℝ) :
    u ^ 2 * Real.exp (-(u ^ 2) / 2 + |u| * c) ≤ 8 * Real.exp (2 * c ^ 2) * Real.exp (-(u ^ 2) / 4) := by
  have a : u ^ 2 / 8 ≤ Real.exp (u ^ 2 / 8) := by linarith [Real.add_one_le_exp (u ^ 2 / 8)]
  have b : |u| * c ≤ u ^ 2 / 8 + 2 * c ^ 2 := by nlinarith [sq_nonneg (|u| - 4 * c), sq_abs u]
  have e : Real.exp (-(u ^ 2) / 2 + |u| * c) ≤ Real.exp (2 * c ^ 2) * Real.exp (-(u ^ 2) / 4) * Real.exp (-(u ^ 2 / 8)) := by
    rw [← Real.exp_add, ← Real.exp_add]
    exact Real.exp_le_exp.mpr (by linarith)
  have g : Real.exp (u ^ 2 / 8) * Real.exp (-(u ^ 2 / 8)) = 1 := by rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
  calc u ^ 2 * Real.exp (-(u ^ 2) / 2 + |u| * c)
      ≤ (8 * Real.exp (u ^ 2 / 8)) * (Real.exp (2 * c ^ 2) * Real.exp (-(u ^ 2) / 4) * Real.exp (-(u ^ 2 / 8))) :=
        mul_le_mul (by linarith) e (Real.exp_pos _).le (by positivity)
    _ = 8 * Real.exp (2 * c ^ 2) * Real.exp (-(u ^ 2) / 4) * (Real.exp (u ^ 2 / 8) * Real.exp (-(u ^ 2 / 8))) := by ring
    _ = _ := by rw [g, mul_one]

theorem hump_le_one (c u : ℝ) :
    Real.exp (-(u ^ 2) / 2 + |u| * c) ≤ Real.exp (2 * c ^ 2) * Real.exp (-(u ^ 2) / 4) := by
  rw [← Real.exp_add]
  exact Real.exp_le_exp.mpr (by nlinarith [sq_nonneg (|u| - 4 * c), sq_abs u, sq_nonneg u])

theorem lean_le (w : ℂ) (u : ℝ) : ‖lean w u‖ ≤ Real.exp (-(u ^ 2) / 2 + |u| * ‖w‖) := by
  rw [lean_norm]
  refine Real.exp_le_exp.mpr (add_le_add_right ((le_abs_self _).trans ?_) _)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (Complex.abs_re_le_norm w) (abs_nonneg u)

theorem lean_mem (w : ℂ) : MemLp (lean w) 2 (volume : Measure ℝ) :=
  tame (lean_continuous w) (Real.exp (2 * ‖w‖ ^ 2)) fun u => (lean_le w u).trans (hump_le_one ‖w‖ u)

theorem lean_slope_mem (w : ℂ) : MemLp (fun u : ℝ => (u : ℂ) * lean w u) 2 (volume : Measure ℝ) := by
  refine tame (by have := lean_continuous w; fun_prop) (Real.exp (2 * (‖w‖ + 1) ^ 2)) fun u => ?_
  rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
  refine le_trans ?_ (hump_le_one (‖w‖ + 1) u)
  rw [show -(u ^ 2) / 2 + |u| * (‖w‖ + 1) = |u| + (-(u ^ 2) / 2 + |u| * ‖w‖) by ring, Real.exp_add]
  exact mul_le_mul (by linarith [Real.add_one_le_exp |u|]) (lean_le w u) (norm_nonneg _) (Real.exp_pos _).le

noncomputable def hump (w : ℂ) : Marks := (lean_mem w).toLp _

theorem hump_smooth : Differentiable ℂ hump := by
  intro w
  have : HasDerivAt hump ((lean_slope_mem w).toLp _) w := by
    rw [hasDerivAt_iff_isLittleO_nhds_zero]
    refine Asymptotics.IsBigO.trans_isLittleO (g := fun h : ℂ => h ^ 2) ?_ (Asymptotics.isLittleO_pow_id one_lt_two)
    have big : MemLp (fun u : ℝ => ((u ^ 2 * Real.exp (-(u ^ 2) / 2 + |u| * (‖w‖ + 1)) : ℝ) : ℂ)) 2 (volume : Measure ℝ) := by
      refine tame (by fun_prop) (8 * Real.exp (2 * (‖w‖ + 1) ^ 2)) fun u => ?_
      rw [Complex.norm_real, Real.norm_of_nonneg (by positivity)]
      exact hump_le (‖w‖ + 1) u
    refine Asymptotics.IsBigO.of_bound ‖big.toLp _‖ ?_
    have near : ∀ᶠ h : ℂ in 𝓝 0, ‖h‖ < 1 := by
      have : Tendsto (fun h : ℂ => ‖h‖) (𝓝 0) (𝓝 0) := by simpa using (continuous_norm (E := ℂ)).tendsto 0
      exact this.eventually (gt_mem_nhds one_pos)
    filter_upwards [near] with h hh
    rw [norm_pow, mul_comm]
    refine Lp.norm_le_mul_norm_of_ae_le_mul ?_
    filter_upwards [Lp.coeFn_sub (hump (w + h) - hump w) (h • (lean_slope_mem w).toLp _), Lp.coeFn_sub (hump (w + h)) (hump w),
      Lp.coeFn_smul h ((lean_slope_mem w).toLp _), (lean_mem (w + h)).coeFn_toLp, (lean_mem w).coeFn_toLp,
      (lean_slope_mem w).coeFn_toLp, big.coeFn_toLp] with u h1 h2 h3 h4 h5 h6 h7
    rw [h1, Pi.sub_apply, h2, Pi.sub_apply, h3, Pi.smul_apply, hump, hump, h4, h5, h6, h7, smul_eq_mul, Complex.norm_real,
      Real.norm_of_nonneg (by positivity)]
    have e : lean (w + h) u - lean w u - h * (u * lean w u) = lean w u * (cexp (u * h) - (1 + u * h)) := by
      simp only [lean]
      rw [show -(u : ℂ) ^ 2 / 2 + u * (w + h) = -(u : ℂ) ^ 2 / 2 + u * w + u * h by ring, Complex.exp_add]
      ring
    have n : ‖(u : ℂ) * h‖ = |u| * ‖h‖ := by rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
    have r := Complex.norm_exp_sub_sum_le_norm_mul_exp ((u : ℂ) * h) 2
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, pow_zero, Nat.factorial_zero, Nat.cast_one, div_one, zero_add, pow_one,
      Nat.factorial_one, n] at r
    have g : Real.exp (|u| * ‖h‖) ≤ Real.exp |u| :=
      Real.exp_le_exp.mpr (by nlinarith [abs_nonneg u])
    rw [e, norm_mul]
    calc ‖lean w u‖ * ‖cexp (u * h) - (1 + u * h)‖
        ≤ Real.exp (-(u ^ 2) / 2 + |u| * ‖w‖) * ((|u| * ‖h‖) ^ 2 * Real.exp |u|) :=
          mul_le_mul (lean_le w u) (r.trans (mul_le_mul_of_nonneg_left g (by positivity))) (norm_nonneg _) (Real.exp_pos _).le
      _ = ‖h‖ ^ 2 * (u ^ 2 * Real.exp (-(u ^ 2) / 2 + |u| * (‖w‖ + 1))) := by
          rw [show -(u ^ 2) / 2 + |u| * (‖w‖ + 1) = (-(u ^ 2) / 2 + |u| * ‖w‖) + |u| by ring,
            Real.exp_add (-(u ^ 2) / 2 + |u| * ‖w‖) |u|, mul_pow, sq_abs]
          ring
  exact this.differentiableAt

/-- A wave that the clock moves along. -/
noncomputable def wave (z : ℂ) : Marks :=
  cexp (-(2 * Real.pi * z + Real.pi / 2 * I) ^ 2 / 2) • hump (2 * Real.pi * z + Real.pi / 2 * I)

theorem wave_apply (z : ℂ) : wave z =ᵐ[volume] fun u : ℝ => cexp (-((u : ℂ) - (2 * Real.pi * z + Real.pi / 2 * I)) ^ 2 / 2) := by
  filter_upwards [Lp.coeFn_smul (cexp (-(2 * Real.pi * z + Real.pi / 2 * I) ^ 2 / 2)) (hump (2 * Real.pi * z + Real.pi / 2 * I)),
    (lean_mem (2 * Real.pi * z + Real.pi / 2 * I)).coeFn_toLp] with u h1 h2
  rw [wave, h1, Pi.smul_apply, hump, h2, lean, smul_eq_mul, ← Complex.exp_add]
  congr 1
  ring

theorem wave_smooth : Differentiable ℂ wave := by
  intro z
  have a : DifferentiableAt ℂ (fun z : ℂ => cexp (-(2 * Real.pi * z + Real.pi / 2 * I) ^ 2 / 2)) z := by fun_prop
  have b : DifferentiableAt ℂ (fun z : ℂ => hump (2 * Real.pi * z + Real.pi / 2 * I)) z :=
    (hump_smooth _).comp z (by fun_prop)
  exact a.smul b

theorem wave_moves (t : ℝ) (z : ℂ) : wave (t + z) = clock t (wave z) := by
  refine Lp.ext ?_
  have h := (measurePreserving_sub_right (volume : Measure ℝ) (2 * Real.pi * t)).quasiMeasurePreserving.ae (wave_apply z)
  filter_upwards [wave_apply (t + z), shift_apply (2 * Real.pi * t) (wave z), h] with u h1 h2 h3
  rw [h1, clock_eq, h2, h3]
  congr 1
  push_cast
  ring

theorem wave_turned_round : wave (-(I / 2)) = flip (wave 0) := by
  refine Lp.ext ?_
  filter_upwards [wave_apply (-(I / 2)), flip_apply (wave 0), wave_apply 0] with u h1 h2 h3
  rw [h1, h2, h3, ← Complex.exp_conj]
  congr 1
  simp only [map_div₀, map_neg, map_pow, map_sub, map_add, map_mul, Complex.conj_ofReal, Complex.conj_I, map_ofNat, map_zero]
  ring

/-- **The wave is a mark of this side.** -/
theorem wave_is_here : wave 0 ∈ traveller.side := by
  obtain ⟨C, hC⟩ := (isCompact_Icc (a := (-(1 / 2) : ℝ)) (b := 0)).exists_bound_of_continuousOn
    (f := fun s : ℝ => wave (s * I)) ((wave_smooth.continuous.comp (by fun_prop)).continuousOn)
  refine ⟨wave, wave_smooth.diffContOnCl, ⟨C, fun z hz => ?_⟩, fun t => ?_, fun t => ?_⟩
  · have e : wave z = clock z.re (wave (z.im * I)) := by rw [← wave_moves, Complex.re_add_im]
    rw [e, LinearIsometryEquiv.norm_map]
    exact hC _ ⟨hz.1.le, hz.2.le⟩
  · have := wave_moves t 0
    rwa [add_zero] at this
  · rw [sub_eq_add_neg, wave_moves, wave_turned_round]
    rfl

/-- A step changes it. -/
theorem wave_is_changed : ray.step (1 : ℝ) (wave 0) ≠ wave 0 := by
  intro same
  have ae : (fun u : ℝ => turned ((1 : ℝ) : ℂ) u * cexp (-((u : ℂ) - (2 * Real.pi * 0 + Real.pi / 2 * I)) ^ 2 / 2))
      =ᵐ[volume] fun u : ℝ => cexp (-((u : ℂ) - (2 * Real.pi * 0 + Real.pi / 2 * I)) ^ 2 / 2) := by
    have s := step_apply (b := ((1 : ℝ) : ℂ)) (by simp) (wave 0)
    rw [show step ((1 : ℝ) : ℂ) (wave 0) = wave 0 from same] at s
    filter_upwards [s, wave_apply 0] with u h1 h2
    rw [← h2, ← h1]
  have all := (Continuous.ae_eq_iff_eq (volume : Measure ℝ) ((turned_continuous _).mul (by fun_prop)) (by fun_prop)).mp ae
  have at0 := mul_right_cancel₀ (Complex.exp_ne_zero _) ((congrFun all 0).trans (one_mul _).symm)
  simp only [turned, Real.exp_zero, Complex.ofReal_one, mul_one] at at0
  have im := congrArg Complex.im at0
  rw [show (I : ℂ) = ((1 : ℝ) : ℂ) * I by simp, Complex.exp_ofReal_mul_I_im, Complex.one_im] at im
  exact (Real.sin_pos_of_pos_of_lt_pi one_pos (by linarith [Real.pi_gt_three])).ne' im

/-- **The marks of this side are enough to build everything.** -/
theorem side_builds_all : Dense (Submodule.span ℂ traveller.side : Set Marks) := by
  rw [Submodule.dense_iff_topologicalClosure_eq_top, Submodule.topologicalClosure_eq_top_iff, Submodule.eq_bot_iff]
  intro f hf
  have real : ∀ t : ℝ, ⟪f, wave t⟫_ℂ = 0 := fun t => by
    have m : wave t ∈ traveller.side := by
      have := traveller.cut.stays_here t _ wave_is_here
      have e := wave_moves t 0
      rw [add_zero] at e
      rw [e]
      exact this
    exact Submodule.inner_left_of_mem_orthogonal (Submodule.subset_span m) hf
  have smooth : Differentiable ℂ fun z => ⟪f, wave z⟫_ℂ := fun z => (innerSL ℂ f).differentiableAt.comp z (wave_smooth z)
  have none : ∀ z : ℂ, ⟪f, wave z⟫_ℂ = 0 := by
    have an : AnalyticOnNhd ℂ (fun z => ⟪f, wave z⟫_ℂ) univ := fun z _ => smooth.analyticAt z
    have often : ∃ᶠ z in 𝓝[≠] (0 : ℂ), ⟪f, wave z⟫_ℂ = 0 := by
      have seq : Tendsto (fun n : ℕ => (((1 / ((n : ℝ) + 1) : ℝ)) : ℂ)) atTop (𝓝[≠] 0) := by
        refine tendsto_nhdsWithin_iff.mpr ⟨?_, Eventually.of_forall fun n => ?_⟩
        · have := (Complex.continuous_ofReal.tendsto 0).comp tendsto_one_div_add_atTop_nhds_zero_nat
          rw [Complex.ofReal_zero] at this
          exact this
        · have : (1 / ((n : ℝ) + 1)) ≠ 0 := by positivity
          exact Complex.ofReal_ne_zero.mpr this
      exact seq.frequently (Frequently.of_forall fun n => real _)
    have z := an.eqOn_zero_of_preconnected_of_frequently_eq_zero isPreconnected_univ (mem_univ 0) often
    exact fun w => z (mem_univ w)
  have plain : ∀ ξ : ℝ, ∫ u : ℝ, cexp (u * (ξ * I)) * (conj (f u) * Real.exp (-(u ^ 2) / 2)) = 0 := fun ξ => by
    have h := none ((ξ * I - Real.pi / 2 * I) / (2 * Real.pi))
    have w : 2 * Real.pi * ((ξ * I - Real.pi / 2 * I) / (2 * Real.pi)) + Real.pi / 2 * I = ξ * I := by
      have : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast Real.pi_ne_zero
      field_simp
      ring
    rw [wave, w, inner_smul_right] at h
    have h := (mul_eq_zero.mp h).resolve_left (Complex.exp_ne_zero _)
    rw [L2.inner_def] at h
    rw [← h]
    refine integral_congr_ae ?_
    filter_upwards [(lean_mem (ξ * I)).coeFn_toLp] with u hu
    rw [hump, hu, lean, Complex.exp_add, RCLike.inner_apply]
    push_cast
    ring
  let h : ℝ → ℂ := fun u => conj (f u) * Real.exp (-(u ^ 2) / 2)
  have hi : Integrable h := by
    refine (L2.integrable_inner (𝕜 := ℂ) f (hump 0)).congr ?_
    filter_upwards [(lean_mem 0).coeFn_toLp] with u hu
    rw [hump, hu, lean, RCLike.inner_apply, mul_comm]
    simp [h]
  have zero : ∀ v : ℝ, VectorFourier.fourierIntegral Real.fourierChar volume (innerₗ ℝ).flip h v = 0 := fun v => by
    rw [VectorFourier.fourierIntegral, ← plain (-(2 * Real.pi * v))]
    refine integral_congr_ae (ae_of_all _ fun u => ?_)
    simp only [h, Circle.smul_def, Real.fourierChar_apply, smul_eq_mul, LinearMap.flip_apply, innerₗ_apply_apply, RCLike.inner_apply,
      conj_trivial]
    congr 2
    push_cast
    ring
  have nothing : ∀ᵐ u, h u = 0 := by
    refine ae_eq_zero_of_integral_contDiff_smul_eq_zero hi.locallyIntegrable fun g g1 g2 => ?_
    have c1 : ContDiff ℝ ((⊤ : ℕ∞) : WithTop ℕ∞) (fun u => (g u : ℂ)) := Complex.ofRealCLM.contDiff.comp g1
    have c2 : HasCompactSupport (fun u => (g u : ℂ)) := g2.comp_left Complex.ofReal_zero
    let φ : SchwartzMap ℝ ℂ := c2.toSchwartzMap c1
    let ψ : SchwartzMap ℝ ℂ := FourierTransformInv.fourierInv φ
    have e : ∀ u, VectorFourier.fourierIntegral Real.fourierChar volume (innerₗ ℝ) ψ u = g u := fun u => by
      have a : FourierTransform.fourier ψ = φ := FourierTransform.fourier_fourierInv_eq φ
      have b := congrArg (fun k : SchwartzMap ℝ ℂ => k u) a
      rw [SchwartzMap.fourier_coe] at b
      exact b
    have s := VectorFourier.integral_fourierIntegral_smul_eq_flip (L := innerₗ ℝ) Real.continuous_fourierChar continuous_inner (ψ.integrable (μ := volume)) hi
    simp only [e, zero, smul_zero, integral_zero] at s
    simpa using s
  rw [Lp.eq_zero_iff_ae_eq_zero]
  filter_upwards [nothing] with u hu
  have := (mul_eq_zero.mp hu).resolve_right (by exact_mod_cast (Real.exp_pos _).ne')
  simpa using this

/-- Steps add. -/
theorem steps_add (a b : ℝ) (f : Marks) : ray.step ((a + b : ℝ) : ℂ) f = ray.step a (ray.step b f) := by
  change step _ f = step _ (step _ f)
  refine Lp.ext ?_
  filter_upwards [step_apply (b := ((a + b : ℝ) : ℂ)) (by simp) f, step_apply (b := (a : ℂ)) (by simp) (step (b : ℂ) f),
    step_apply (b := (b : ℂ)) (by simp) f] with u h1 h2 h3
  rw [h1, h2, h3, ← mul_assoc, turned, turned, turned, ← Complex.exp_add]
  congr 2
  push_cast
  ring

/-- The mirror turns every step into its opposite. -/
theorem mirror_turns_steps (a : ℝ) (f : Marks) : traveller.flip (ray.step a f) = ray.step ((-a : ℝ) : ℂ) (traveller.flip f) := by
  refine Lp.ext ?_
  filter_upwards [flip_apply (step a f), step_apply (b := (a : ℂ)) (by simp) f, step_apply (b := ((-a : ℝ) : ℂ)) (by simp) (flip f),
    flip_apply f] with u h1 h2 h3 h4
  change (flip (step a f)) u = (step ((-a : ℝ) : ℂ) (flip f)) u
  rw [h1, h2, h3, h4, map_mul]
  congr 1
  simp only [turned]
  rw [← Complex.exp_conj]
  congr 1
  simp only [map_mul, Complex.conj_I, Complex.conj_ofReal]
  push_cast
  ring

theorem turned_moves (c a u : ℝ) : turned (a : ℂ) (u - c) = turned ((Real.exp (-c) * a : ℝ) : ℂ) u := by
  simp only [turned]
  congr 1
  rw [show u - c = -c + u by ring, Real.exp_add]
  push_cast
  ring

theorem shift_draws_steps_in (c a : ℝ) (f : Marks) : shift c (step (a : ℂ) f) = step ((Real.exp (-c) * a : ℝ) : ℂ) (shift c f) := by
  refine Lp.ext ?_
  have real : ∀ r : ℝ, 0 ≤ ((r : ℂ)).im := fun r => (Complex.ofReal_im r).ge
  have h := (measurePreserving_sub_right (volume : Measure ℝ) c).quasiMeasurePreserving.ae (step_apply (real a) f)
  filter_upwards [shift_apply c (step (a : ℂ) f), h, step_apply (real (Real.exp (-c) * a)) (shift c f), shift_apply c f] with u h1 h2 h3 h4
  rw [h1, h2, h3, h4, turned_moves]

/-- The clock draws every step in by `exp (-2 π t)`. -/
theorem clock_draws_steps_in (t a : ℝ) (f : Marks) :
    traveller.clock t (ray.step a f) = ray.step ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ) (traveller.clock t f) :=
  shift_draws_steps_in (2 * Real.pi * t) a f

/-- **There is such a cut.** One traveller on a ray of light has a clock, a mirror and steps that turn one way only. Steps add, the marks of this
side build everything, the steps lead inward, and they do something. So the theorems above are about something, and here the rate is `2 π`
indeed. -/
theorem there_is_such_a_cut :
    (∀ (a b : ℝ) x, ray.step ((a + b : ℝ) : ℂ) x = ray.step a (ray.step b x)) ∧
      (∀ (a : ℝ) x, traveller.flip (ray.step a x) = ray.step ((-a : ℝ) : ℂ) (traveller.flip x)) ∧
      Dense (Submodule.span ℂ traveller.cut.here : Set Marks) ∧ (∀ a : ℝ, 0 ≤ a → ∀ x ∈ traveller.cut.here, ray.step a x ∈ traveller.cut.here) ∧
      ∃ x ∈ traveller.cut.here, ray.step (1 : ℝ) x ≠ x :=
  ⟨steps_add, mirror_turns_steps, side_builds_all,
    fun _ ha _ hx => traveller.two_pi_leads_inward ray mirror_turns_steps (fun t a _ f => clock_draws_steps_in t a f) ha hx,
    wave 0, wave_is_here, wave_is_changed⟩

end Line
end InsideKernel.Bets
