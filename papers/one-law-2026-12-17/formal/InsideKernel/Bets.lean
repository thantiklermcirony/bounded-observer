import InsideKernel.Outside

/-!
# What the bets about gravity come down to

Gravity needs bets about nature. Here three of them are taken apart, until what is left is about something that an observer has in hand.

1. *The clock of a small ball reads what is inside, `2 π` to one, and it fits one table.* The number and the table follow (`why_two_pi`,
   `rate_is_two_pi`, `one_table`). What stays a bet: the clock runs along the rays of light, where steps turn one way only and lead inward.
2. *The account balances.* That is what *empty* means: in an empty ball one is as unsure as its room allows (`empty_iff_balance`).
3. *Two rulers agree.* One of them counts doubt, the other listens for echoes, link by link. They agree for every region exactly if sharing adds
   and links are of one kind (`two_rulers_agree_iff`).
4. *It is so for everyone who moves.* At a cut, moving is letting the clock run (`moving_is_the_clock`), and the clock leaves the whole as it was
   (`the_cut`). So an empty world looks the same to everyone who moves.

That the first, the second and most of the third are one sentence is in `Empty.lean`: what is empty gives nothing.

## Why two pi

The clock of a cut is tied to the steps of light by the number `2 π`. Books explain this number by a circle: time is turned into a
direction of space, and round a circle it is `2 π`. Nobody inside has ever walked round that circle. So here it is left out.

What is put in is said about the two sides of a cut, `here` and `there`:

* what is done here and what is done there can be asked in any order (`Cut.apart`),
* follow the clock for half a round, and what was done here has become something done there, and the other way round
  (`Cut.half_here`, `Cut.half_there`). This is no new premise. Every finite cut does it: `half_a_round_swaps`, `cutOf`,
* steps along a ray of light turn one way only, so they never bring back more than went out (`Ray`),
* a step forward leads this side into itself (`inward`).

Then the clock has no choice. It stretches the steps, at a steady rate, and the rate is `2 π` (`why_two_pi`, `clock_stretches_steps`,
`rate_is_two_pi`). The reason in one line: half a round swaps the sides, and inward here is outward there. So in half a round a step
has to turn into its opposite, and in a whole round into itself.

That a clock of this kind has no choice is a theorem of Borchers (1992). The way to it is close to Florig's (1998). Brunetti, Guido and
Longo (2002) and Longo (2008) said it with the marks alone. What is ours is the wording from inside and the check by machine.

The way back, and a cut with steps that do something, are in `Stage.lean`. In a finite room there is none (`no_exact_boost`).

Two cuts that lie one step apart have two clocks, and the difference between them, divided by `2 π`, is that step (`two_clocks_differ_by_a_step`).
The way back says that not even the steps have to be put in. Take a cut inside a cut. If the clock of the larger part only ever takes what is in
the smaller one further in, then the difference between the two clocks, divided by `2 π`, makes steps. They turn one way only, and they lead
inward. That is a theorem of Wiesbrock (1993), with the gap in its proof closed by Araki and Zsido (2005). It is not checked here.

That what steps cost fits one table is Cauchy's thought, of 1822.
-/

open Complex Set Filter Topology
open scoped InnerProductSpace ComplexConjugate

namespace InsideKernel.Bets

/-! ### Between two edges -/

/-- Half a round of the clock: the times between `0` and half a unit of the other kind of time, the kind that stretches. -/
noncomputable def Half : Set ℂ := im ⁻¹' Ioo (-(1 / 2)) 0

theorem isOpen_half : IsOpen Half := isOpen_Ioo.preimage continuous_im

theorem closure_half : closure Half = im ⁻¹' Icc (-(1 / 2)) 0 := by
  rw [Half, closure_preimage_im, closure_Ioo (by norm_num)]

theorem isConnected_half : IsConnected Half := by
  refine ⟨⟨-(I / 4), ?_⟩, ((convex_Ioo (-(1 / 2) : ℝ) 0).linear_preimage Complex.imLm).isPreconnected⟩
  simp only [Half, mem_preimage, neg_im, div_ofNat_im, I_im, mem_Ioo]
  norm_num

/-- **Nothing can change between two honest edges.** Something is followed through half a round. It stays bounded, and at both edges
it is a plain number, with nothing imaginary in it. Then it has not changed at all. -/
theorem still_between_two_edges {f : ℂ → ℂ} (hf : DiffContOnCl ℂ f Half) {C : ℝ} (hC : ∀ z ∈ Half, ‖f z‖ ≤ C)
    (top : ∀ z : ℂ, z.im = 0 → (f z).im = 0) (bottom : ∀ z : ℂ, z.im = -(1 / 2) → (f z).im = 0)
    {z w : ℂ} (hz : z ∈ closure Half) (hw : w ∈ closure Half) : f z = f w := by
  have size : ∀ ε v : ℂ, ‖cexp (ε * v)‖ = Real.exp (ε * v).re := fun ε v => Complex.norm_exp _
  have key : ∀ ε : ℂ, (ε = I ∨ ε = -I) → ∀ z ∈ closure Half, ‖cexp (ε * f z)‖ ≤ 1 := by
    intro ε hε z hz
    have hd : DiffContOnCl ℂ (fun z => cexp (ε * f z)) Half := by
      have := Complex.differentiable_exp.comp_diffContOnCl (hf.const_smul ε)
      simpa [Function.comp_def, smul_eq_mul] using this
    have one : ‖ε‖ = 1 := by rcases hε with rfl | rfl <;> simp
    have edge : ∀ z : ℂ, (f z).im = 0 → ‖cexp (ε * f z)‖ ≤ 1 := fun z h => by
      rw [size]
      rcases hε with rfl | rfl <;> simp [h]
    rw [closure_half] at hz
    refine PhragmenLindelof.horizontal_strip (f := fun z => cexp (ε * f z)) (C := 1) (a := -(1 / 2)) (b := 0) hd
      ⟨0, div_pos Real.pi_pos (by norm_num), C, ?_⟩ (fun z h => edge z (bottom z h)) (fun z h => edge z (top z h)) hz.1 hz.2
    refine Asymptotics.IsBigO.of_bound 1 (eventually_inf_principal.mpr (Eventually.of_forall fun z hz => ?_))
    rw [size, one_mul, zero_mul, Real.exp_zero, mul_one, Real.norm_eq_abs, Real.abs_exp]
    refine Real.exp_le_exp.mpr ((Complex.re_le_norm _).trans ?_)
    rw [norm_mul, one, one_mul]
    exact hC z hz
  have plain : ∀ z ∈ closure Half, (f z).im = 0 := fun z hz => by
    have up := key I (Or.inl rfl) z hz
    have down := key (-I) (Or.inr rfl) z hz
    rw [size, Real.exp_le_one_iff] at up down
    simp only [mul_re, I_re, I_im, neg_re, zero_mul, one_mul, neg_mul] at up down
    linarith
  obtain ⟨c, hc⟩ := (hf.differentiableOn.analyticOnNhd isOpen_half).eq_const_of_im_eq_const
    (fun z hz => plain z (subset_closure hz)) isOpen_half isConnected_half
  have all : EqOn f (fun _ => c) (closure Half) :=
    EqOn.of_subset_closure hc hf.continuousOn continuousOn_const subset_closure subset_rfl
  rw [all hz, all hw]

/-! ### The two sides of a cut, and steps along a ray of light -/

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- **Half a round.** Follow the clock from the mark `x` through half a round. On the way nothing breaks and nothing grows without
bound, and at the end stands the mark `x'`. -/
def HalfRound (clock : ℝ → H ≃ₗᵢ[ℂ] H) (x x' : H) : Prop :=
  ∃ p : ℂ → H, DiffContOnCl ℂ p Half ∧ (∃ C, ∀ z ∈ Half, ‖p z‖ ≤ C) ∧ (∀ t : ℝ, p t = clock t x) ∧
    ∀ t : ℝ, p (t - I / 2) = clock t x'

/-- **A cut**, told by the marks that things done on its two sides can leave. Only what can be compared goes in: the overlap of two
marks is what comes back if one goes out by the one and returns by the other. -/
structure Cut (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  /-- the marks of what can be done on this side -/
  here : Set H
  /-- the marks of what can be done on the other side -/
  there : Set H
  /-- the clock that the cut gives. It loses nothing. -/
  clock : ℝ → H ≃ₗᵢ[ℂ] H
  start : ∀ x, clock 0 x = x
  /-- the clock leaves each side to itself -/
  stays_here : ∀ t, ∀ x ∈ here, clock t x ∈ here
  stays_there : ∀ t, ∀ y ∈ there, clock t y ∈ there
  /-- what is done here and what is done there can be asked in any order -/
  apart : ∀ x ∈ here, ∀ y ∈ there, (⟪y, x⟫_ℂ).im = 0
  /-- half a round turns what is done here into something done there -/
  half_here : ∀ x ∈ here, ∃ x' ∈ there, HalfRound clock x x'
  /-- and the other way round. The clock of the other side runs against the clock of this one. -/
  half_there : ∀ y ∈ there, ∃ y' ∈ here, HalfRound (fun t => clock (-t)) y y'

/-- **Steps along a ray of light** that turn one way only. So they can be followed to one side, and there they never bring back more
than went out. Whoever starts from a space says that energy is never negative. -/
structure Ray (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  step : ℂ → H →L[ℂ] H
  stay : step 0 = 1
  /-- never more comes back than went out -/
  never_more : ∀ b : ℂ, 0 ≤ b.im → ‖step b‖ ≤ 1
  smooth : DifferentiableOn ℂ step {b | 0 < b.im}
  steady : ∀ x, ContinuousOn (fun b => step b x) {b | 0 ≤ b.im}
  /-- a step undone is a step back -/
  back : ∀ (a : ℝ) (x y : H), ⟪step (-a) y, x⟫_ℂ = ⟪y, step a x⟫_ℂ

/-- Small changes of the step and of the mark make a small change. -/
theorem Ray.together (R : Ray H) {b : ℂ → ℂ} {v : ℂ → H} {s : Set ℂ} (hb : ContinuousOn b s) (up : ∀ z ∈ s, 0 ≤ (b z).im)
    (hv : ContinuousOn v s) : ContinuousOn (fun z => R.step (b z) (v z)) s := by
  intro z hz
  have first : Tendsto (fun w => R.step (b w) (v w - v z)) (𝓝[s] z) (𝓝 0) := by
    have small : Tendsto (fun w => ‖v w - v z‖) (𝓝[s] z) (𝓝 0) := by
      simpa using ((hv z hz).sub_const (v z)).norm
    refine squeeze_zero_norm' (eventually_mem_nhdsWithin.mono fun w hw => ?_) small
    have l := (R.step (b w)).le_opNorm (v w - v z)
    have m := mul_le_mul_of_nonneg_right (R.never_more _ (up w hw)) (norm_nonneg (v w - v z))
    rw [one_mul] at m
    exact l.trans m
  have second : Tendsto (fun w => R.step (b w) (v z)) (𝓝[s] z) (𝓝 (R.step (b z) (v z))) :=
    ((R.steady (v z)) (b z) (up z hz)).comp (hb z hz) up
  have both := first.add second
  simp only [map_sub, sub_add_cancel, zero_add] at both
  exact both

/-- The other side is read backwards, and read that way its path is as smooth as it was. -/
theorem mirror {p : ℂ → H} {z : ℂ} (h : DifferentiableAt ℂ p (-conj z)) :
    DifferentiableAt ℂ (fun w => innerSL ℂ (p (-conj w))) z := by
  have hp := h.hasDerivAt
  set p' := deriv p (-conj z)
  have : HasDerivAt (fun w => innerSL ℂ (p (-conj w))) (innerSL ℂ (-p')) z := by
    rw [hasDerivAt_iff_isLittleO] at hp ⊢
    have c : Tendsto (fun w : ℂ => -conj w) (𝓝 z) (𝓝 (-conj z)) := continuous_conj.neg.tendsto z
    have l := (hp.comp_tendsto c).norm_norm
    refine Asymptotics.IsLittleO.of_norm_norm (l.congr (fun w => ?_) fun w => ?_)
    · have e : innerSL ℂ (p (-conj w)) - innerSL ℂ (p (-conj z)) - (w - z) • innerSL ℂ (-p')
          = innerSL ℂ (p (-conj w) - p (-conj z) - (-conj w - -conj z) • p') := by
        rw [map_sub, map_sub, map_neg, (innerSL ℂ).map_smulₛₗ]
        simp only [map_sub, map_neg, Complex.conj_conj, smul_neg]
        rw [← neg_smul]
        congr 2
        ring
      rw [e, innerSL_apply_norm]
      rfl
    · simp only [Function.comp_apply]
      rw [show -conj w - -conj z = -conj (w - z) by simp [sub_eq_add_neg, add_comm], norm_neg, Complex.norm_conj]
  exact this.differentiableAt

/-- **Why two pi.** Something is done here and read there, with a step of light in between. Let the clock run on both sides. Then the same
comes back exactly if meanwhile the step is drawn in by `exp (-2 π t)`. Nothing about a rate was put in, and no circle was drawn. -/
theorem why_two_pi (C : Cut H) (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ C.here, R.step a x ∈ C.here)
    {x y : H} (hx : x ∈ C.here) (hy : y ∈ C.there) {a : ℝ} (ha : 0 ≤ a) (t : ℝ) :
    ⟪C.clock t y, R.step ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ) (C.clock t x)⟫_ℂ = ⟪y, R.step a x⟫_ℂ := by
  rcases ha.eq_or_lt with rfl | ha
  · simp [R.stay]
  obtain ⟨x', hx', p, hp, ⟨P, hP⟩, p0, p1⟩ := C.half_here x hx
  obtain ⟨y', hy', q, hq, ⟨Q, hQ⟩, q0, q1⟩ := C.half_there y hy
  let b : ℂ → ℂ := fun z => cexp (-(2 * Real.pi * z)) * a
  let F : ℂ → ℂ := fun z => ⟪q (-conj z), R.step (b z) (p z)⟫_ℂ
  have flip : ∀ z : ℂ, (-conj z).im = z.im := fun z => by simp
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
  have turn : ∀ z ∈ Half, -conj z ∈ Half := fun z hz => by
    simpa only [Half, mem_preimage, flip] using hz
  have turn' : ∀ z ∈ closure Half, -conj z ∈ closure Half := fun z hz => by
    rw [closure_half] at hz ⊢
    simpa only [mem_preimage, flip] using hz
  have hF : DiffContOnCl ℂ F Half := by
    refine ⟨fun z hz => ?_, ?_⟩
    · have h1 := mirror (hq.differentiableAt isOpen_half (turn z hz))
      have h2 : DifferentiableAt ℂ (fun w => R.step (b w)) z :=
        ((R.smooth.differentiableAt ((isOpen_lt continuous_const continuous_im).mem_nhds (b_in z hz)))).comp z (b_diff z)
      exact (h1.clm_apply (h2.clm_apply (hp.differentiableAt isOpen_half hz))).differentiableWithinAt
    · have h1 : ContinuousOn (fun z => q (-conj z)) (closure Half) :=
        hq.continuousOn.comp continuous_conj.neg.continuousOn turn'
      exact h1.inner (R.together b_diff.continuous.continuousOn b_up hp.continuousOn)
  have bound : ∀ z ∈ Half, ‖F z‖ ≤ Q * P := fun z hz => by
    refine (norm_inner_le_norm _ _).trans (mul_le_mul (hQ _ (turn z hz)) ?_ (norm_nonneg _) ((norm_nonneg _).trans (hQ _ (turn z hz))))
    refine ((R.step (b z)).le_opNorm _).trans ?_
    have := R.never_more _ (b_in z hz).le
    nlinarith [norm_nonneg (p z), hP z hz]
  have b_top : ∀ s : ℝ, b s = ((Real.exp (-(2 * Real.pi * s)) * a : ℝ) : ℂ) := fun s => by
    simp only [b]
    push_cast
    rfl
  have b_bottom : ∀ s : ℝ, b (s - I / 2) = -((Real.exp (-(2 * Real.pi * s)) * a : ℝ) : ℂ) := fun s => by
    simp only [b]
    rw [show -(2 * (Real.pi : ℂ) * (s - I / 2)) = -(2 * Real.pi * s) + Real.pi * I by ring, Complex.exp_add, Complex.exp_pi_mul_I]
    push_cast
    ring
  have F_top : ∀ s : ℝ, F s = ⟪C.clock s y, R.step ((Real.exp (-(2 * Real.pi * s)) * a : ℝ) : ℂ) (C.clock s x)⟫_ℂ := fun s => by
    have e : q (-conj (s : ℂ)) = C.clock s y := by
      have := q0 (-s)
      simpa using this
    simp only [F]
    rw [e, p0, b_top]
  have F_bottom : ∀ s : ℝ, F (s - I / 2)
      = ⟪C.clock s y', R.step (-((Real.exp (-(2 * Real.pi * s)) * a : ℝ) : ℂ)) (C.clock s x')⟫_ℂ := fun s => by
    have e : q (-conj ((s : ℂ) - I / 2)) = C.clock s y' := by
      have := q1 (-s)
      simp only [neg_neg] at this
      rw [← this, map_sub, map_div₀, Complex.conj_ofReal, Complex.conj_I, map_ofNat]
      congr 1
      push_cast
      ring
    simp only [F]
    rw [e, p1, b_bottom]
  have pos : ∀ s : ℝ, 0 ≤ Real.exp (-(2 * Real.pi * s)) * a := fun s => by positivity
  have honest_top : ∀ z : ℂ, z.im = 0 → (F z).im = 0 := fun z hz => by
    obtain ⟨s, rfl⟩ : ∃ s : ℝ, z = s := ⟨z.re, Complex.ext (by simp) (by simp [hz])⟩
    rw [F_top]
    exact C.apart _ (inward _ (pos s) _ (C.stays_here s x hx)) _ (C.stays_there s y hy)
  have honest_bottom : ∀ z : ℂ, z.im = -(1 / 2) → (F z).im = 0 := fun z hz => by
    obtain ⟨s, rfl⟩ : ∃ s : ℝ, z = s - I / 2 := ⟨z.re, Complex.ext (by simp) (by simp [hz])⟩
    rw [F_bottom]
    have e := R.back (-(Real.exp (-(2 * Real.pi * s)) * a)) (C.clock s x') (C.clock s y')
    push_cast at e ⊢
    rw [← e, neg_neg, ← inner_conj_symm, conj_im, neg_eq_zero]
    have h := C.apart _ (inward _ (pos s) _ (C.stays_here s y' hy')) _ (C.stays_there s x' hx')
    push_cast at h
    exact h
  have edge : ∀ s : ℝ, (s : ℂ) ∈ closure Half := fun s => by
    rw [closure_half]
    simp
  have same := still_between_two_edges hF bound honest_top honest_bottom (edge t) (edge 0)
  rw [F_top, F_top] at same
  simpa [C.start] using same

/-! ### The clock has no choice -/

/-- **The clock stretches the steps.** If the marks of either side are enough to build everything, the clock does the same to every step,
whatever it is taken from: in a time `t` it draws the step in by `exp (-2 π t)`. -/
theorem clock_stretches_steps (C : Cut H) (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ C.here, R.step a x ∈ C.here)
    (all_here : Dense (Submodule.span ℂ C.here : Set H)) (all_there : Dense (Submodule.span ℂ C.there : Set H))
    {a : ℝ} (ha : 0 ≤ a) (t : ℝ) (x : H) :
    C.clock t (R.step a x) = R.step ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ) (C.clock t x) := by
  let late : H →L[ℂ] H := (R.step ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ)).comp (C.clock t : H →L[ℂ] H)
  let early : H →L[ℂ] H := (C.clock t : H →L[ℂ] H).comp (R.step a)
  have same : early = late := by
    refine ContinuousLinearMap.ext_on all_here fun x hx => ?_
    have d : R.step a x = (C.clock t).symm (late x) := by
      refine all_there.eq_of_inner_right ℂ fun v hv => ?_
      induction hv using Submodule.span_induction with
      | mem y hy =>
        rw [← why_two_pi C R inward hx hy ha t, ← (C.clock t).inner_map_map y, LinearIsometryEquiv.apply_symm_apply]
        rfl
      | zero => simp
      | add u v _ _ hu hv => rw [inner_add_left, inner_add_left, hu, hv]
      | smul c v _ hv => rw [inner_smul_left, inner_smul_left, hv]
    change C.clock t (R.step a x) = late x
    rw [d, LinearIsometryEquiv.apply_symm_apply]
  exact congrArg (fun T : H →L[ℂ] H => T x) same

/-- **The rate is two pi.** Suppose that the clock of a cut stretches the steps along a ray at some steady rate. Then the rate is `2 π`, or
the steps do nothing at all. -/
theorem rate_is_two_pi (C : Cut H) (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ C.here, R.step a x ∈ C.here)
    (all_here : Dense (Submodule.span ℂ C.here : Set H)) (all_there : Dense (Submodule.span ℂ C.there : Set H)) {rate : ℝ}
    (steady : ∀ t a : ℝ, 0 ≤ a → ∀ x, C.clock t (R.step a x) = R.step ((Real.exp (-(rate * t)) * a : ℝ) : ℂ) (C.clock t x)) :
    rate = 2 * Real.pi ∨ ∀ (a : ℝ) (x : H), R.step a x = x := by
  refine or_iff_not_imp_left.mpr fun ne => ?_
  have d : rate - 2 * Real.pi ≠ 0 := sub_ne_zero.mpr ne
  have forward : ∀ a : ℝ, 0 ≤ a → ∀ x, R.step a x = x := fun a ha x => by
    have same : ∀ s : ℝ, R.step ((Real.exp (-s) * a : ℝ) : ℂ) x = R.step a x := fun s => by
      set t := s / (rate - 2 * Real.pi)
      have ts : s = (rate - 2 * Real.pi) * t := by simp only [t]; field_simp
      have big : 0 ≤ Real.exp (2 * Real.pi * t) * a := by positivity
      have one := steady t _ big ((C.clock t).symm x)
      rw [clock_stretches_steps C R inward all_here all_there big, LinearIsometryEquiv.apply_symm_apply, ← mul_assoc, ← mul_assoc,
        ← Real.exp_add, ← Real.exp_add, neg_add_cancel, Real.exp_zero, one_mul] at one
      rw [one, ts]
      congr 5
      ring
    have shrink : Tendsto (fun s : ℝ => ((Real.exp (-s) * a : ℝ) : ℂ)) atTop (𝓝[{b : ℂ | 0 ≤ b.im}] 0) := by
      refine tendsto_nhdsWithin_iff.mpr ⟨?_, Eventually.of_forall fun s => by rw [Set.mem_ofPred_eq, Complex.ofReal_im]⟩
      have l : Tendsto (fun s : ℝ => Real.exp (-s) * a) atTop (𝓝 0) := by
        simpa using (Real.tendsto_exp_neg_atTop_nhds_zero).mul_const a
      have c : Tendsto (fun r : ℝ => (r : ℂ)) (𝓝 0) (𝓝 0) := by simpa using Complex.continuous_ofReal.tendsto 0
      exact c.comp l
    have lim := ((R.steady x) 0 (by simp)).tendsto.comp shrink
    have still : Tendsto (fun _ : ℝ => R.step a x) atTop (𝓝 (R.step 0 x)) :=
      lim.congr fun s => same s
    have := tendsto_nhds_unique tendsto_const_nhds still
    rw [this, R.stay]
    rfl
  intro a x
  rcases le_total 0 a with h | h
  · exact forward a h x
  · refine ext_inner_right ℂ fun z => ?_
    have e := R.back (-a) z x
    have f := forward (-a) (by linarith) z
    push_cast at e f
    rw [neg_neg] at e
    rw [e, f]

/-- **At a cut, moving is letting the clock run.** Whoever moves sees the steps along a ray of light stretched by a factor. For every factor there is a
time at which the clock of the cut does just that, to every step at once. Exact relativity needs a cut (`boosts_need_a_cut`), and here a cut
gives it. -/
theorem moving_is_the_clock (C : Cut H) (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ C.here, R.step a x ∈ C.here)
    (all_here : Dense (Submodule.span ℂ C.here : Set H)) (all_there : Dense (Submodule.span ℂ C.there : Set H))
    {factor : ℝ} (hf : 0 < factor) :
    ∃ t : ℝ, ∀ a : ℝ, 0 ≤ a → ∀ x, C.clock t (R.step a x) = R.step ((factor * a : ℝ) : ℂ) (C.clock t x) := by
  refine ⟨-Real.log factor / (2 * Real.pi), fun a ha x => ?_⟩
  have e : Real.exp (-(2 * Real.pi * (-Real.log factor / (2 * Real.pi)))) = factor := by
    rw [mul_div_cancel₀ _ (by positivity : (2 * Real.pi) ≠ 0), neg_neg, Real.exp_log hf]
  have h := clock_stretches_steps C R inward all_here all_there ha (-Real.log factor / (2 * Real.pi)) x
  rwa [e] at h

/-- **Two clocks leave a step.** Let steps add. Move a cut by one step `a`, and its clock moves along. Let the clock of the moved cut run for a
time `t`, and the clock of the first cut run back for as long. What is left is a step, by `(1 - exp (-2 π t)) a`. At first it grows by `2 π a` for
each unit of time. So the difference between the two clocks, divided by `2 π`, is the step from the one cut to the other. -/
theorem two_clocks_differ_by_a_step (C : Cut H) (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ C.here, R.step a x ∈ C.here)
    (all_here : Dense (Submodule.span ℂ C.here : Set H)) (all_there : Dense (Submodule.span ℂ C.there : Set H))
    (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) {a : ℝ} (ha : 0 ≤ a) :
    (∀ (t : ℝ) (x : H), R.step a (C.clock t (R.step ((-a : ℝ) : ℂ) ((C.clock t).symm x)))
        = R.step (((1 - Real.exp (-(2 * Real.pi * t))) * a : ℝ) : ℂ) x) ∧
      HasDerivAt (fun t : ℝ => (1 - Real.exp (-(2 * Real.pi * t))) * a) (2 * Real.pi * a) 0 := by
  refine ⟨fun t x => ?_, ?_⟩
  · have there : ∀ (b : ℝ) y, R.step ((-b : ℝ) : ℂ) (R.step b y) = y := fun b y => by
      rw [← steps_add, neg_add_cancel, Complex.ofReal_zero, R.stay]
      rfl
    have here : ∀ (b : ℝ) y, R.step b (R.step ((-b : ℝ) : ℂ) y) = y := fun b y => by
      rw [← steps_add, add_neg_cancel, Complex.ofReal_zero, R.stay]
      rfl
    have e := clock_stretches_steps C R inward all_here all_there ha t (R.step ((-a : ℝ) : ℂ) ((C.clock t).symm x))
    rw [here, LinearIsometryEquiv.apply_symm_apply] at e
    have f := there (Real.exp (-(2 * Real.pi * t)) * a) (C.clock t (R.step ((-a : ℝ) : ℂ) ((C.clock t).symm x)))
    rw [← e] at f
    rw [← f, ← steps_add, show a + -(Real.exp (-(2 * Real.pi * t)) * a) = (1 - Real.exp (-(2 * Real.pi * t))) * a by ring]
  · have h := (((hasDerivAt_id (0 : ℝ)).const_mul (2 * Real.pi)).neg.exp.const_sub 1).mul_const a
    refine h.congr_deriv ?_
    simp

/-- **How hot an edge is.** Stay at the distance `x` from a cut. The inner clock takes you along both rays of light at once, out along the one by
`exp (2 π t)` and in along the other by `exp (-2 π t)`. What a clock that you carry reads is the root of the product of the two steps. So it reads
`2 x sinh (π t)`, and at first `2 π x` for each unit of the inner clock. The temperature is the rate between the two clocks
(`wall_clock_iff_balance`), so here it is `1 / (2 π x)`. -/
theorem how_hot_an_edge_is {x t : ℝ} (hx : 0 < x) (ht : 0 ≤ t) :
    √((x * Real.exp (2 * Real.pi * t) - x) * (x - x * Real.exp (-(2 * Real.pi * t)))) = 2 * x * Real.sinh (Real.pi * t) ∧
      HasDerivAt (fun s : ℝ => 2 * x * Real.sinh (Real.pi * s)) (2 * Real.pi * x) 0 := by
  constructor
  · have up : Real.exp (2 * Real.pi * t) = Real.exp (Real.pi * t) ^ 2 := by
      rw [← Real.exp_natCast_mul]
      congr 1
      push_cast
      ring
    have down : Real.exp (-(2 * Real.pi * t)) = Real.exp (-(Real.pi * t)) ^ 2 := by
      rw [← Real.exp_natCast_mul]
      congr 1
      push_cast
      ring
    have one : Real.exp (Real.pi * t) * Real.exp (-(Real.pi * t)) = 1 := by rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
    have e : (x * Real.exp (2 * Real.pi * t) - x) * (x - x * Real.exp (-(2 * Real.pi * t))) = (2 * x * Real.sinh (Real.pi * t)) ^ 2 := by
      rw [up, down, Real.sinh_eq]
      linear_combination (-x ^ 2 * (Real.exp (Real.pi * t) * Real.exp (-(Real.pi * t)) - 1)) * one
    rw [e]
    exact Real.sqrt_sq (mul_nonneg (by positivity) (Real.sinh_nonneg_iff.mpr (by positivity)))
  · have h := (((hasDerivAt_id (0 : ℝ)).const_mul Real.pi).sinh).const_mul (2 * x)
    refine h.congr_deriv ?_
    simp
    ring

/-! ### Every finite cut does it -/

section Finite

open Matrix InsideKernel.Reconstruction

variable {n : ℕ}

/-- Turning by an angle. -/
noncomputable def turnBy (θ : ℝ) : ℂ ≃ₗᵢ[ℂ] ℂ where
  toLinearEquiv := LinearEquiv.smulOfNeZero ℂ ℂ (cexp (θ * I)) (Complex.exp_ne_zero _)
  norm_map' x := by
    change ‖cexp (θ * I) • x‖ = ‖x‖
    rw [norm_smul, Complex.norm_exp_ofReal_mul_I, one_mul]

/-- What a thing `a` leaves when it is done on this side of a cut, and the sides are weighed by `p`. -/
noncomputable def markHere (p : Fin n → ℝ) (a : Matrix (Fin n) (Fin n) ℂ) : EuclideanSpace ℂ (Fin n × Fin n) :=
  WithLp.toLp 2 fun w => a w.1 w.2 * (√(p w.2) : ℝ)

/-- What the same thing leaves when it is done on the other side. -/
noncomputable def markThere (p : Fin n → ℝ) (a : Matrix (Fin n) (Fin n) ℂ) : EuclideanSpace ℂ (Fin n × Fin n) :=
  WithLp.toLp 2 fun w => (√(p w.1) : ℝ) * a w.1 w.2

/-- The clock of the cut. Each way from `j` to `i` turns by the evidence for `i` against `j`. -/
noncomputable def clockOf (p : Fin n → ℝ) (t : ℝ) : EuclideanSpace ℂ (Fin n × Fin n) ≃ₗᵢ[ℂ] EuclideanSpace ℂ (Fin n × Fin n) :=
  LinearIsometryEquiv.piLpCongrRight 2 fun w => turnBy (Real.log (p w.1 / p w.2) * t)

theorem clockOf_apply (p : Fin n → ℝ) (t : ℝ) (x : EuclideanSpace ℂ (Fin n × Fin n)) (w : Fin n × Fin n) :
    clockOf p t x w = cexp ((Real.log (p w.1 / p w.2) * t : ℝ) * I) * x w := rfl

/-- It is the clock of section 5: the turning half of the twist (`tick`). -/
theorem clock_here (p : Fin n → ℝ) (t : ℝ) (a : Matrix (Fin n) (Fin n) ℂ) :
    clockOf p t (markHere p a) = markHere p (tick p t a) := by
  ext w
  rw [clockOf_apply]
  simp only [markHere, tick, Matrix.of_apply]
  push_cast
  ring

theorem clock_there (p : Fin n → ℝ) (t : ℝ) (a : Matrix (Fin n) (Fin n) ℂ) :
    clockOf p t (markThere p a) = markThere p (tick p t a) := by
  ext w
  rw [clockOf_apply]
  simp only [markThere, tick, Matrix.of_apply]
  push_cast
  ring

/-- Where each way only turns and stretches, half a round can be followed without a break. -/
theorem path_is_smooth (l : Fin n × Fin n → ℝ) (v : EuclideanSpace ℂ (Fin n × Fin n)) :
    DiffContOnCl ℂ (fun z : ℂ => (WithLp.toLp 2 fun w => cexp (l w * z * I) * v w : EuclideanSpace ℂ (Fin n × Fin n))) Half ∧
      ∃ C, ∀ z ∈ Half, ‖(WithLp.toLp 2 fun w => cexp (l w * z * I) * v w : EuclideanSpace ℂ (Fin n × Fin n))‖ ≤ C := by
  refine ⟨(differentiable_euclidean.mpr fun w => ?_).diffContOnCl, √(∑ w, (Real.exp |l w| * ‖v w‖) ^ 2), fun z hz => ?_⟩
  · simp only
    fun_prop
  · rw [EuclideanSpace.norm_eq]
    refine Real.sqrt_le_sqrt (Finset.sum_le_sum fun w _ => ?_)
    refine pow_le_pow_left₀ (norm_nonneg _) ?_ 2
    simp only [norm_mul]
    refine mul_le_mul_of_nonneg_right ?_ (norm_nonneg _)
    rw [Complex.norm_exp]
    refine Real.exp_le_exp.mpr ?_
    have e : ((l w : ℂ) * z * I).re = -(l w * z.im) := by simp
    rw [e]
    have hz' : -(1 / 2) < z.im ∧ z.im < 0 := hz
    have small : |z.im| ≤ 1 := abs_le.mpr ⟨by linarith [hz'.1], by linarith [hz'.2]⟩
    calc -(l w * z.im) ≤ |l w * z.im| := neg_le_abs _
      _ = |l w| * |z.im| := abs_mul _ _
      _ ≤ |l w| * 1 := mul_le_mul_of_nonneg_left small (abs_nonneg _)
      _ = |l w| := mul_one _

/-- **Half a round swaps the sides.** Do something on this side of a cut and follow the clock for half a round. Then it is the same thing, done
on the other side. And from there the way back goes against the clock. So what `Cut` asks of the clock is what every cut gives. -/
theorem half_a_round_swaps (p : Fin n → ℝ) (hp : ∀ i, 0 < p i) (a : Matrix (Fin n) (Fin n) ℂ) :
    HalfRound (clockOf p) (markHere p a) (markThere p a) ∧ HalfRound (fun t => clockOf p (-t)) (markThere p a) (markHere p a) := by
  have root : ∀ i j, Real.exp (Real.log (p i / p j) / 2) * √(p j) = √(p i) := fun i j => by
    rw [Real.exp_half, Real.exp_log (div_pos (hp i) (hp j)), Real.sqrt_div (hp i).le, div_mul_cancel₀ _ (Real.sqrt_pos.mpr (hp j)).ne']
  constructor
  · obtain ⟨h1, h2⟩ := path_is_smooth (fun w => Real.log (p w.1 / p w.2)) (markHere p a)
    refine ⟨_, h1, h2, fun t => ?_, fun t => ?_⟩
    · ext w
      rw [clockOf_apply]
      push_cast
      rfl
    · ext w
      rw [clockOf_apply]
      simp only [markHere, markThere]
      rw [← root w.1 w.2, show ((Real.log (p w.1 / p w.2) : ℝ) : ℂ) * (t - I / 2) * I
        = (Real.log (p w.1 / p w.2) * t : ℝ) * I + (Real.log (p w.1 / p w.2) / 2 : ℝ) by
          push_cast
          linear_combination (-(Real.log (p w.1 / p w.2) : ℂ) / 2) * Complex.I_sq, Complex.exp_add]
      push_cast
      ring
  · obtain ⟨h1, h2⟩ := path_is_smooth (fun w => -Real.log (p w.1 / p w.2)) (markThere p a)
    refine ⟨_, h1, h2, fun t => ?_, fun t => ?_⟩
    · ext w
      rw [clockOf_apply]
      push_cast
      simp
    · ext w
      rw [clockOf_apply]
      simp only [markHere, markThere]
      rw [← root w.1 w.2, show (((-Real.log (p w.1 / p w.2) : ℝ) : ℂ)) * (t - I / 2) * I
        = (Real.log (p w.1 / p w.2) * -t : ℝ) * I + -((Real.log (p w.1 / p w.2) / 2 : ℝ) : ℂ) by
          push_cast
          linear_combination ((Real.log (p w.1 / p w.2) : ℂ) / 2) * Complex.I_sq, Complex.exp_add, Complex.exp_neg]
      push_cast
      field_simp

/-- What is done here and what is done there can be asked in any order. -/
theorem marks_apart (p : Fin n → ℝ) {a b : Matrix (Fin n) (Fin n) ℂ} (ha : a.IsHermitian) (hb : b.IsHermitian) :
    (⟪markThere p b, markHere p a⟫_ℂ).im = 0 := by
  refine Complex.conj_eq_iff_im.mp ?_
  rw [PiLp.inner_apply, map_sum, ← Equiv.sum_comp (Equiv.prodComm (Fin n) (Fin n))]
  refine Finset.sum_congr rfl fun w _ => ?_
  have h1 : conj (a w.2 w.1) = a w.1 w.2 := ha.apply w.1 w.2
  have h2 : conj (b w.1 w.2) = b w.2 w.1 := hb.apply w.2 w.1
  simp only [RCLike.inner_apply, markHere, markThere, Equiv.prodComm_apply, Prod.fst_swap, Prod.snd_swap, map_mul, Complex.conj_conj,
    Complex.conj_ofReal, h1, h2]
  ring

/-- **Every finite cut is a cut in this sense.** The marks here and there are what honest questions leave, those that are their own echo. -/
noncomputable def cutOf (p : Fin n → ℝ) (hp : ∀ i, 0 < p i) : Cut (EuclideanSpace ℂ (Fin n × Fin n)) where
  here := markHere p '' {a | a.IsHermitian}
  there := markThere p '' {a | a.IsHermitian}
  clock := clockOf p
  start x := by
    ext w
    rw [clockOf_apply]
    simp
  stays_here := by
    rintro t _ ⟨a, ha, rfl⟩
    exact ⟨tick p t a, by have := (part_has_a_clock p hp).2.2.2.1 t a; rw [ha.eq] at this; exact this.symm, (clock_here p t a).symm⟩
  stays_there := by
    rintro t _ ⟨a, ha, rfl⟩
    exact ⟨tick p t a, by have := (part_has_a_clock p hp).2.2.2.1 t a; rw [ha.eq] at this; exact this.symm, (clock_there p t a).symm⟩
  apart := by
    rintro _ ⟨a, ha, rfl⟩ _ ⟨b, hb, rfl⟩
    exact marks_apart p ha hb
  half_here := by
    rintro _ ⟨a, ha, rfl⟩
    exact ⟨_, ⟨a, ha, rfl⟩, (half_a_round_swaps p hp a).1⟩
  half_there := by
    rintro _ ⟨a, ha, rfl⟩
    exact ⟨_, ⟨a, ha, rfl⟩, (half_a_round_swaps p hp a).2⟩

/-- The marks of either side are enough to build everything. -/
theorem marks_reach_all (p : Fin n → ℝ) (hp : ∀ i, 0 < p i) :
    Submodule.span ℂ (cutOf p hp).here = ⊤ ∧ Submodule.span ℂ (cutOf p hp).there = ⊤ := by
  have root : ∀ i, ((√(p i) : ℝ) : ℂ) ≠ 0 := fun i => by exact_mod_cast (Real.sqrt_pos.mpr (hp i)).ne'
  have all : ∀ m : Matrix (Fin n) (Fin n) ℂ →ₗ[ℂ] EuclideanSpace ℂ (Fin n × Fin n), Function.Surjective m →
      Submodule.span ℂ (m '' {a | a.IsHermitian}) = ⊤ := fun m hm => by
    rw [← Submodule.map_span, show Submodule.span ℂ {a : Matrix (Fin n) (Fin n) ℂ | a.IsHermitian} = ⊤ from
      span_selfAdjoint (A := Matrix (Fin n) (Fin n) ℂ), Submodule.map_top, LinearMap.range_eq_top.mpr hm]
  constructor
  · let m : Matrix (Fin n) (Fin n) ℂ →ₗ[ℂ] EuclideanSpace ℂ (Fin n × Fin n) :=
      { toFun := markHere p
        map_add' := fun a b => by ext w; simp [markHere, add_mul]
        map_smul' := fun c a => by ext w; simp [markHere, mul_assoc] }
    refine all m fun v => ⟨Matrix.of fun i j => v (i, j) / (√(p j) : ℝ), ?_⟩
    ext w
    simp [m, markHere, div_mul_cancel₀ _ (root w.2)]
  · let m : Matrix (Fin n) (Fin n) ℂ →ₗ[ℂ] EuclideanSpace ℂ (Fin n × Fin n) :=
      { toFun := markThere p
        map_add' := fun a b => by ext w; simp [markThere, mul_add]
        map_smul' := fun c a => by ext w; simp [markThere, mul_left_comm] }
    refine all m fun v => ⟨Matrix.of fun i j => v (i, j) / (√(p i) : ℝ), ?_⟩
    ext w
    simp [m, markThere, mul_div_cancel₀ _ (root w.1)]

end Finite

/-! ### The road of a small ball's clock -/

/-- **The road is the Universal Hyperbolic Law.** A small ball has only one clock (`Balls.only_one_clock_for_a_ball`). Let it turn round the
edge at the rate `2 π`, as it has to (`rate_is_two_pi`). Follow it along a ray of light, from the middle of the echo. At the time `t` one
is at `tanh (π t)`. The ends of the ray are never reached. -/
theorem road_of_the_ball (t : ℝ) :
    HasDerivAt (fun s => Real.tanh (Real.pi * s)) (2 * Real.pi * ((1 - Real.tanh (Real.pi * t) ^ 2) / 2)) t ∧
      Real.tanh (Real.pi * 0) = 0 ∧ |Real.tanh (Real.pi * t)| < 1 := by
  refine ⟨?_, by simp, Real.abs_tanh_lt_one _⟩
  have h := (InsideKernel.Reconstruction.uhl_law (Real.pi * t)).comp t ((hasDerivAt_id t).const_mul Real.pi)
  refine h.congr_deriv ?_
  ring

/-- **Half a round turns inside out.** Follow the road of a ball's clock for half a round, at any steady rate. It takes the place `u` inside the
ball to the place `1 / u` outside, exactly if the rate is `2 π`, or three, five, seven times that. Steps that turn one way only leave the
first (`rate_is_two_pi`). -/
theorem half_a_round_inverts (rate : ℝ) :
    (∀ t : ℝ, t ≠ 0 → Complex.tanh (rate / 2 * (t - I / 2)) * Complex.tanh (rate / 2 * t) = 1) ↔
      ∃ k : ℤ, rate = 2 * Real.pi * (2 * k + 1) := by
  have split : ∀ t : ℝ, (rate / 2 * (t - I / 2) : ℂ) = ((rate / 2 * t : ℝ) : ℂ) - ((rate / 4 : ℝ) : ℂ) * I := fun t => by
    push_cast
    ring
  have whole : ∀ t : ℝ, (rate / 2 * t : ℂ) = ((rate / 2 * t : ℝ) : ℂ) := fun t => by push_cast; ring
  have apart : ∀ x θ : ℝ, Complex.cosh (x - θ * I) * Complex.cosh x - Complex.sinh (x - θ * I) * Complex.sinh x
      = (Real.cos θ : ℂ) := fun x θ => by
    rw [← Complex.cosh_sub, show (x - θ * I - x : ℂ) = -(θ * I) by ring, Complex.cosh_neg, Complex.cosh_mul_I, Complex.ofReal_cos]
  constructor
  · intro h
    have one := h 1 one_ne_zero
    rw [split, whole] at one
    have c1 : Complex.cosh (((rate / 2 * 1 : ℝ) : ℂ) - ((rate / 4 : ℝ) : ℂ) * I) ≠ 0 := fun z => by
      rw [Complex.tanh_eq_sinh_div_cosh, z, div_zero, zero_mul] at one
      exact zero_ne_one one
    have c2 : Complex.cosh ((rate / 2 * 1 : ℝ) : ℂ) ≠ 0 := by
      rw [← Complex.ofReal_cosh]
      exact_mod_cast (Real.cosh_pos _).ne'
    rw [Complex.tanh_eq_sinh_div_cosh, Complex.tanh_eq_sinh_div_cosh, div_mul_div_comm, div_eq_one_iff_eq (mul_ne_zero c1 c2)] at one
    have z := apart (rate / 2 * 1) (rate / 4)
    rw [one, sub_self] at z
    obtain ⟨k, hk⟩ := Real.cos_eq_zero_iff.mp (by exact_mod_cast z.symm)
    exact ⟨k, by linarith⟩
  · rintro ⟨k, hk⟩ t ht
    have right : Real.cos (rate / 4) = 0 := Real.cos_eq_zero_iff.mpr ⟨k, by rw [hk]; ring⟩
    have r0 : rate ≠ 0 := by
      rintro rfl
      simp at right
    have s0 : Real.sin (rate / 4) ≠ 0 := fun z => by
      have := Real.sin_sq_add_cos_sq (rate / 4)
      rw [z, right] at this
      norm_num at this
    rw [split, whole]
    set x := rate / 2 * t
    have x0 : x ≠ 0 := mul_ne_zero (div_ne_zero r0 two_ne_zero) ht
    have c1 : Complex.cosh ((x : ℂ) - ((rate / 4 : ℝ) : ℂ) * I) ≠ 0 := by
      rw [Complex.cosh_sub, Complex.cosh_mul_I, Complex.sinh_mul_I, ← Complex.ofReal_cos, right, ← Complex.ofReal_sin,
        ← Complex.ofReal_sinh, Complex.ofReal_zero, mul_zero, zero_sub, neg_ne_zero]
      exact mul_ne_zero (by exact_mod_cast Real.sinh_ne_zero.mpr x0) (mul_ne_zero (by exact_mod_cast s0) Complex.I_ne_zero)
    have c2 : Complex.cosh (x : ℂ) ≠ 0 := by
      rw [← Complex.ofReal_cosh]
      exact_mod_cast (Real.cosh_pos _).ne'
    rw [Complex.tanh_eq_sinh_div_cosh, Complex.tanh_eq_sinh_div_cosh, div_mul_div_comm, div_eq_one_iff_eq (mul_ne_zero c1 c2)]
    have z := apart x (rate / 4)
    rw [right, Complex.ofReal_zero] at z
    exact (sub_eq_zero.mp z).symm

/-! ### What a clock reads fits one table -/

/-- **One table.** Let `cost a N` be what a step `a` costs, counted through a small face `N`. The face is told by the way it looks and by how
large it is. Steps add. Small changes change little. A face twice as large counts twice. And no small box makes more than its room is worth:
put together faces that close up, shrink them all, and what is left over shrinks as fast as the room of the box, one order faster than its faces.
Then all the costs fit one table, and only one. (The thought is Cauchy's, 1822.) Nothing here says that what goes in comes out. A box may
make something. It only may not make too much. -/
theorem one_table {n : ℕ} (cost : (Fin n → ℝ) → (Fin n → ℝ) → ℝ) (steps_add : ∀ a b N, cost (a + b) N = cost a N + cost b N)
    (steps_steady : ∀ N, Continuous fun a => cost a N) (faces_steady : ∀ a, Continuous (cost a))
    (more_face : ∀ a N (s : ℝ), 0 ≤ s → cost a (s • N) = s * cost a N)
    (small_box : ∀ a N M, ∃ C, ∀ l : ℝ, 0 < l → l < 1 →
      |cost a (l ^ 3 • N) + cost a (l ^ 3 • M) + cost a (l ^ 3 • -(N + M))| ≤ C * l ^ 4) :
    ∃! T : Matrix (Fin n) (Fin n) ℝ, ∀ a N, cost a N = ∑ i, ∑ j, T i j * a i * N j := by
  have closes : ∀ a N M, cost a N + cost a M + cost a (-(N + M)) = 0 := fun a N M => by
    obtain ⟨C, hC⟩ := small_box a N M
    have bound : ∀ l : ℝ, 0 < l → l < 1 → |cost a N + cost a M + cost a (-(N + M))| ≤ C * l := fun l h0 h1 => by
      have h := hC l h0 h1
      have p : 0 < l ^ 3 := by positivity
      rw [more_face _ _ _ p.le, more_face _ _ _ p.le, more_face _ _ _ p.le, ← mul_add, ← mul_add, abs_mul, abs_of_pos p] at h
      refine le_of_mul_le_mul_left (h.trans_eq ?_) p
      ring
    have small : Tendsto (fun l : ℝ => C * l) (𝓝[>] 0) (𝓝 0) := by
      have : Tendsto (fun l : ℝ => C * l) (𝓝 0) (𝓝 (C * 0)) := tendsto_id.const_mul C
      rw [mul_zero] at this
      exact this.mono_left nhdsWithin_le_nhds
    have le := ge_of_tendsto small (Filter.mem_of_superset (Ioo_mem_nhdsGT one_pos) fun l hl => bound l hl.1 hl.2)
    exact abs_nonpos_iff.mp le
  have none : ∀ a, cost a 0 = 0 := fun a => by simpa using more_face a 0 0 le_rfl
  have turned : ∀ a N, cost a (-N) = -cost a N := fun a N => by
    have := closes a N 0
    rw [none, add_zero, add_zero] at this
    linarith
  have faces_add : ∀ a N M, cost a (N + M) = cost a N + cost a M := fun a N M => by
    have := closes a N M
    rw [turned] at this
    linarith
  let face : (Fin n → ℝ) → (Fin n → ℝ) →L[ℝ] ℝ := fun a =>
    (AddMonoidHom.mk' (cost a) (faces_add a)).toRealLinearMap (faces_steady a)
  let way : (Fin n → ℝ) → (Fin n → ℝ) →L[ℝ] ℝ := fun N =>
    (AddMonoidHom.mk' (fun a => cost a N) fun a b => steps_add a b N).toRealLinearMap (steps_steady N)
  have faces : ∀ a N, cost a N = ∑ j, N j * cost a (fun i => if j = i then 1 else 0) := fun a N => by
    have := LinearMap.pi_apply_eq_sum_univ (face a).toLinearMap N
    simp only [smul_eq_mul] at this
    exact this
  have ways : ∀ a N, cost a N = ∑ i, a i * cost (fun k => if i = k then 1 else 0) N := fun a N => by
    have := LinearMap.pi_apply_eq_sum_univ (way N).toLinearMap a
    simp only [smul_eq_mul] at this
    exact this
  refine ⟨Matrix.of fun i j => cost (fun k => if i = k then 1 else 0) (fun k => if j = k then 1 else 0), fun a N => ?_, fun T hT => ?_⟩
  · rw [ways]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [faces, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [Matrix.of_apply]
    ring
  · ext i j
    simp only [Matrix.of_apply]
    rw [hT]
    simp

/-! ### What empty means -/

/-- **Empty means: as unsure as the room allows.** A small ball is weighed by `p`, and a little content changes the weights in the direction `d`.
Meanwhile its edge changes by `e` for each unit of content, at the same room. Add up what is unsure on both sides, inside and at the edge. At rest
this sum is as large as it can be nearby, exactly if to first order what content adds to one side it takes from the other. One half is that
nothing slopes at a peak. The other half is the bound of the clock (`clock_bounds_the_news`): doubt never grows by more than the clock reads. -/
theorem empty_iff_balance {n : ℕ} (p d : Fin n → ℝ) (hp : ∀ i, 0 < p i) (same : ∑ i, d i = 0) (e : ℝ) :
    IsLocalMax (fun t : ℝ => t * e + ∑ i, Real.negMulLog (p i + t * d i)) 0 ↔ e + ∑ i, d i * -Real.log (p i) = 0 := by
  have slope : HasDerivAt (fun t : ℝ => t * e + ∑ i, Real.negMulLog (p i + t * d i)) (e + ∑ i, d i * -Real.log (p i)) 0 := by
    have edge : HasDerivAt (fun t : ℝ => t * e) e 0 := by simpa using (hasDerivAt_id (0 : ℝ)).mul_const e
    exact edge.add (Reconstruction.first_law_of_the_cut p d hp same)
  refine ⟨fun h => h.hasDerivAt_eq_zero slope, fun h => ?_⟩
  have near : ∀ᶠ t : ℝ in 𝓝 0, ∀ i, 0 ≤ p i + t * d i := by
    refine Filter.eventually_all.mpr fun i => ?_
    have c : ContinuousAt (fun t : ℝ => p i + t * d i) 0 := by fun_prop
    exact (c.eventually (lt_mem_nhds (by simpa using hp i))).mono fun t ht => le_of_lt ht
  filter_upwards [near] with t ht
  have bound := Reconstruction.clock_bounds_the_news p (fun i => p i + t * d i) hp ht
    (by rw [Finset.sum_add_distrib, ← Finset.mul_sum, same, mul_zero, add_zero])
  have s : ∑ i, (p i + t * d i - p i) * -Real.log (p i) = t * ∑ i, d i * -Real.log (p i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [s, show ∑ i, d i * -Real.log (p i) = -e by linarith] at bound
  simp only [zero_mul, add_zero, zero_add]
  linarith

/-! ### Two rulers on links -/

section Links

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- What a ruler reads of a region if it sits on links: the sum over all the links that the edge of the region cuts. -/
def onEdge (link : V → V → ℝ) (A : Finset V) : ℝ := ∑ i ∈ A, ∑ j ∈ Aᶜ, link i j

/-- What two places have of each other, if a ruler sits on links: the link between them, counted from both ends. -/
theorem onEdge_pair (f : V → V → ℝ) {i j : V} (ij : i ≠ j) : onEdge f {i} + onEdge f {j} - onEdge f {i, j} = f i j + f j i := by
  have single : ∀ k, onEdge f {k} = ∑ l ∈ ({k} : Finset V)ᶜ, f k l := fun k => by simp [onEdge]
  have pair : onEdge f {i, j} = ∑ l ∈ ({i, j} : Finset V)ᶜ, f i l + ∑ l ∈ ({i, j} : Finset V)ᶜ, f j l := by
    rw [onEdge, Finset.sum_pair ij]
  have out1 : ({i} : Finset V)ᶜ = insert j ({i, j} : Finset V)ᶜ := by
    ext l
    by_cases lj : l = j
    · simp [lj, ij.symm]
    · simp [lj]
  have out2 : ({j} : Finset V)ᶜ = insert i ({i, j} : Finset V)ᶜ := by
    ext l
    by_cases li : l = i
    · simp [li, ij]
    · simp [li]
  rw [single, single, pair, out1, out2, Finset.sum_insert (by simp), Finset.sum_insert (by simp)]
  ring

/-- **Two rulers on links.** One ruler says how unsure each link makes, the other how large it is by echoes. They agree for every region, `η` to one,
exactly if they agree on every single link. So it is enough that all links are of one kind, and then `η` is what one link brings of the first
for each unit of the second. -/
theorem agree_on_every_link {doubt size : V → V → ℝ} (hd : ∀ i j, doubt i j = doubt j i) (hs : ∀ i j, size i j = size j i) (η : ℝ) :
    (∀ A, onEdge doubt A = η * onEdge size A) ↔ ∀ i j, i ≠ j → doubt i j = η * size i j := by
  constructor
  · intro h i j ij
    have a := onEdge_pair doubt ij
    have b := onEdge_pair size ij
    rw [h, h, h, hd j i] at a
    rw [hs j i] at b
    linear_combination (η * b - a) / 2
  · intro h A
    rw [onEdge, onEdge, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j hj => h i j ?_
    rintro rfl
    exact (Finset.mem_compl.mp hj) hi

/-- **One kind of link.** `S A` says how unsure the part `A` is. Let sharing add, as in `sharing_adds_iff_edge`. The other ruler measures an edge
link by link, by echoes. Then the two rulers agree for every part, `η` to one, exactly if any two places share `2 η` for each unit that echoes
find between them. -/
theorem one_kind_of_link (S : Finset V → ℝ) (nothing : S ∅ = 0) (whole : ∀ A, S Aᶜ = S A)
    (adds : ∀ A B C, Disjoint A B → Disjoint A C → Disjoint B C →
      Reconstruction.shared S A (B ∪ C) = Reconstruction.shared S A B + Reconstruction.shared S A C)
    {size : V → V → ℝ} (hs : ∀ i j, size i j = size j i) (η : ℝ) :
    (∀ A, S A = η * onEdge size A) ↔ ∀ i j, i ≠ j → Reconstruction.shared S {i} {j} = 2 * η * size i j := by
  have edge := (Reconstruction.sharing_adds_iff_edge S nothing whole).mp adds
  have same : ∀ A, S A = onEdge (fun a b => Reconstruction.shared S {a} {b} / 2) A := fun A => edge A
  have links := agree_on_every_link (doubt := fun a b => Reconstruction.shared S {a} {b} / 2) (size := size)
    (fun a b => by simp only [Reconstruction.shared_comm]) hs η
  constructor
  · intro h i j ij
    have := links.mp (fun A => by rw [← same A, h A]) i j ij
    linarith
  · intro h A
    rw [same A]
    exact links.mpr (fun i j ij => by rw [h i j ij]; ring) A

/-- **The bet on two rulers, neither more nor less.** `S A` says how unsure the part `A` is. The other ruler measures the edge of `A` link by link, by
echoes. The two agree for every part, `η` to one, exactly if four things hold. Where there is nothing there is no doubt. A cut leaves both of its
sides equally unsure. Sharing adds. And any two places share `2 η` for each unit that echoes find between them. The first two hold in every
whole (`the_cut`). So the bet says: sharing adds, and links are of one kind. -/
theorem two_rulers_agree_iff (S : Finset V → ℝ) {size : V → V → ℝ} (hs : ∀ i j, size i j = size j i) (η : ℝ) :
    (∀ A, S A = η * onEdge size A) ↔ S ∅ = 0 ∧ (∀ A, S Aᶜ = S A) ∧
      (∀ A B C, Disjoint A B → Disjoint A C → Disjoint B C →
        Reconstruction.shared S A (B ∪ C) = Reconstruction.shared S A B + Reconstruction.shared S A C) ∧
      ∀ i j, i ≠ j → Reconstruction.shared S {i} {j} = 2 * η * size i j := by
  refine ⟨fun h => ?_, fun ⟨nothing, whole, adds, links⟩ => (one_kind_of_link S nothing whole adds hs η).mpr links⟩
  have nothing : S ∅ = 0 := by
    rw [h]
    simp [onEdge]
  have whole : ∀ A, S Aᶜ = S A := fun A => by
    rw [h, h, onEdge, onEdge, compl_compl, Finset.sum_comm]
    exact congrArg (η * ·) (Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => hs j i)
  have pairs : ∀ i j, i ≠ j → Reconstruction.shared S {i} {j} = 2 * η * size i j := fun i j ij => by
    rw [Reconstruction.shared, ← Finset.insert_eq, h, h, h]
    have e := onEdge_pair size ij
    rw [hs j i] at e
    linear_combination η * e
  refine ⟨nothing, whole, (Reconstruction.sharing_adds_iff_edge S nothing whole).mpr fun A => ?_, pairs⟩
  rw [h, onEdge, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j hj => ?_
  have ij : i ≠ j := by
    rintro rfl
    exact (Finset.mem_compl.mp hj) hi
  rw [pairs i j ij]
  ring

end Links

end InsideKernel.Bets
