import InsideKernel
/-!
# What the other pairs say

The shape of the library, left to settle, put eleven more pairs side by side that no proof joined. They are three hints.

1. Seven pairs stand between the mirror of a cut and the steps of light. We had *assumed* that a step seen in the mirror is a step back (`inward_iff_two_pi` takes it as given). It follows (`in_the_mirror_a_step_is_a_step_back`). So two mirrors make a step (`two_mirrors_make_a_step`).
2. Three pairs stand between *one number crosses where loops close* and the road of a ball. Loops do close on that road. The number that crosses is the time of the clock (`the_number_of_the_road_is_the_time`), and its sign says on which side of the edge one is (`from_above_only_the_sign_changes`).
3. One pair stands between the view from outside and the twisted ring. A ring has a view from outside exactly if nothing is left over once round (`a_ring_can_be_filled_in_iff`), and for signs the twist is the only obstacle (`the_twist_is_the_only_obstacle`).
-/
open Complex Set Filter Topology MeasureTheory
open scoped InnerProductSpace ComplexConjugate ENNReal

namespace InsideKernel.Pairs
open InsideKernel.Bets

/-! ## A step seen in the mirror -/

section mirror
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (M : Mirror H)

/-- A step forward on this side, met from the other side, is met just as well if both are seen in the mirror and the step goes back. -/
theorem met_in_the_mirror (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) {w x : H} (hw : w ∈ M.side) (hx : x ∈ M.side) {a : ℝ} (ha : 0 ≤ a) :
    ⟪M.flip w, R.step a x⟫_ℂ = ⟪w, R.step ((-a : ℝ) : ℂ) (M.flip x)⟫_ℂ := by
  rcases ha.eq_or_lt with rfl | ha
  · simpa [R.stay] using M.meets hw hx
  have wt : M.flip w ∈ M.cut.there := by change M.flip (M.flip w) ∈ M.side; rwa [M.twice]
  have xt : M.flip x ∈ M.cut.there := by change M.flip (M.flip x) ∈ M.side; rwa [M.twice]
  have hw' := hw
  have hx' := hx
  obtain ⟨q, hq, ⟨Q, hQ⟩, q0, q1⟩ := hw'
  obtain ⟨p, hp, ⟨P, hP⟩, p0, p1⟩ := hx'
  let r : ℂ → H := fun z => q (-z - I / 2)
  let b : ℂ → ℂ := fun z => cexp (-(2 * Real.pi * z)) * a
  let F : ℂ → ℂ := fun z => ⟪r (-conj z), R.step (b z) (p z)⟫_ℂ
  have low : ∀ z : ℂ, (-z - I / 2).im = -z.im - 1 / 2 := fun z => by simp
  have flat : ∀ z : ℂ, (-conj z).im = z.im := fun z => by simp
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
  have hF : DiffContOnCl ℂ F Half := by
    refine ⟨fun z hz => ?_, ?_⟩
    · have inner : DifferentiableAt ℂ r (-conj z) :=
        (hq.differentiableAt isOpen_half (to_half _ (turn z hz))).comp (-conj z) (by fun_prop)
      have h2 : DifferentiableAt ℂ (fun w => R.step (b w)) z :=
        ((R.smooth.differentiableAt ((isOpen_lt continuous_const continuous_im).mem_nhds (b_in z hz)))).comp z (b_diff z)
      exact ((InsideKernel.Bets.mirror inner).clm_apply (h2.clm_apply (hp.differentiableAt isOpen_half hz))).differentiableWithinAt
    · have h1 : ContinuousOn (fun z => r (-conj z)) (closure Half) :=
        hq.continuousOn.comp (by fun_prop) fun z hz => to_half' _ (turn' z hz)
      exact h1.inner (R.together b_diff.continuous.continuousOn b_up hp.continuousOn)
  have bound : ∀ z ∈ Half, ‖F z‖ ≤ Q * P := fun z hz => by
    refine (norm_inner_le_norm _ _).trans (mul_le_mul (hQ _ (to_half _ (turn z hz))) ?_ (norm_nonneg _) ((norm_nonneg _).trans (hQ _ (to_half _ (turn z hz)))))
    refine ((R.step (b z)).le_opNorm _).trans ?_
    have := R.never_more _ (b_in z hz).le
    nlinarith [norm_nonneg (p z), hP z hz]
  have F_top : ∀ s : ℝ, F s = ⟪M.clock s (M.flip w), R.step ((Real.exp (-(2 * Real.pi * s)) * a : ℝ) : ℂ) (M.clock s x)⟫_ℂ := fun s => by
    have e : r (-conj (s : ℂ)) = M.clock s (M.flip w) := by
      rw [← q1 s]
      simp only [r, Complex.conj_ofReal, neg_neg]
    have eb : b s = ((Real.exp (-(2 * Real.pi * s)) * a : ℝ) : ℂ) := by
      simp only [b]
      push_cast
      rfl
    simp only [F]
    rw [e, p0, eb]
  have F_bottom : ∀ s : ℝ, F (s - I / 2) = ⟪M.clock s w, R.step ((-(Real.exp (-(2 * Real.pi * s)) * a) : ℝ) : ℂ) (M.clock s (M.flip x))⟫_ℂ := fun s => by
    have e : r (-conj ((s : ℂ) - I / 2)) = M.clock s w := by
      rw [← q0 s]
      simp only [r, map_sub, map_div₀, Complex.conj_ofReal, Complex.conj_I, map_ofNat]
      congr 1
      ring
    have eb : b (s - I / 2) = ((-(Real.exp (-(2 * Real.pi * s)) * a) : ℝ) : ℂ) := by
      simp only [b]
      rw [show -(2 * (Real.pi : ℂ) * (s - I / 2)) = -(2 * Real.pi * s) + Real.pi * I by ring, Complex.exp_add, Complex.exp_pi_mul_I]
      push_cast
      ring
    simp only [F]
    rw [e, p1, eb]
  have pos : ∀ s : ℝ, 0 ≤ Real.exp (-(2 * Real.pi * s)) * a := fun s => by positivity
  have top : ∀ z : ℂ, z.im = 0 → (F z).im = 0 := fun z hz => by
    obtain ⟨s, rfl⟩ : ∃ s : ℝ, z = s := ⟨z.re, Complex.ext (by simp) (by simp [hz])⟩
    rw [F_top]
    exact M.cut.apart _ (inward _ (pos s) _ (M.cut.stays_here s x hx)) _ (M.cut.stays_there s _ wt)
  have bottom : ∀ z : ℂ, z.im = -(1 / 2) → (F z).im = 0 := fun z hz => by
    obtain ⟨s, rfl⟩ : ∃ s : ℝ, z = s - I / 2 := ⟨z.re, Complex.ext (by simp) (by simp [hz])⟩
    rw [F_bottom]
    have e := R.back (-(Real.exp (-(2 * Real.pi * s)) * a)) (M.clock s (M.flip x)) (M.clock s w)
    rw [← e, ← inner_conj_symm, conj_im, neg_eq_zero]
    have h := M.cut.apart _ (inward _ (pos s) _ (M.cut.stays_here s w hw)) _ (M.cut.stays_there s _ xt)
    have c : -((-(Real.exp (-(2 * Real.pi * s)) * a) : ℝ) : ℂ) = ((Real.exp (-(2 * Real.pi * s)) * a : ℝ) : ℂ) := by push_cast; ring
    rw [c]
    exact h
  have same := still_between_two_edges hF bound top bottom (z := ((0 : ℝ) : ℂ)) (w := ((0 : ℝ) : ℂ) - I / 2)
    (by rw [closure_half]; simp) (by rw [closure_half]; simp)
  rw [F_top, F_bottom] at same
  simpa [M.start] using same

/-- **In the mirror, a step is a step back.** A clock and a mirror are given, and steps along a ray of light that turn one way only. Let steps lead inward, and let the marks of this side be enough to build everything. Then the mirror turns every step into its opposite. So this need not be put in. (Borchers showed it in 1992.) -/
theorem in_the_mirror_a_step_is_a_step_back (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H)) (a : ℝ) (x : H) :
    M.flip (R.step a x) = R.step ((-a : ℝ) : ℂ) (M.flip x) := by
  have all_there : Dense (Submodule.span ℂ M.cut.there : Set H) := by
    have onto : DenseRange M.flip := (Function.RightInverse.surjective M.twice).denseRange
    refine (onto.dense_image M.flip.continuous all).mono ?_
    rintro _ ⟨x, hx, rfl⟩
    induction hx using Submodule.span_induction with
    | mem x hx => exact Submodule.subset_span (by change M.flip (M.flip x) ∈ M.side; rwa [M.twice])
    | zero => simp
    | add u v _ _ hu hv => rw [map_add]; exact Submodule.add_mem _ hu hv
    | smul c v _ hv => rw [M.flip.map_smulₛₗ]; exact Submodule.smul_mem _ _ hv
  let J : H →L⋆[ℂ] H := M.flip.toContinuousLinearMap
  have forward : ∀ a : ℝ, 0 ≤ a → ∀ x, R.step a x = M.flip (R.step ((-a : ℝ) : ℂ) (M.flip x)) := fun a ha => by
    let L : H →L[ℂ] H := J.comp ((R.step ((-a : ℝ) : ℂ)).comp J)
    have same : R.step a = L := by
      refine ContinuousLinearMap.ext_on all fun x hx => ?_
      refine all_there.eq_of_inner_right ℂ fun v hv => ?_
      induction hv using Submodule.span_induction with
      | mem y hy =>
        have hy' : M.flip y ∈ M.side := hy
        have m := met_in_the_mirror M R inward hy' hx ha
        rw [M.twice] at m
        have real := M.cut.apart _ (inward a ha x hx) y hy
        have c : ⟪y, R.step a x⟫_ℂ = conj ⟪y, R.step a x⟫_ℂ := (Complex.conj_eq_iff_im.mpr real).symm
        rw [c, m, ← M.turned (R.step ((-a : ℝ) : ℂ) (M.flip x)) (M.flip y), M.twice, inner_conj_symm]
        rfl
      | zero => simp
      | add u v _ _ hu hv => rw [inner_add_left, inner_add_left, hu, hv]
      | smul c v _ hv => rw [inner_smul_left, inner_smul_left, hv]
    exact fun x => congrArg (fun T : H →L[ℂ] H => T x) same
  rcases le_total 0 a with ha | ha
  · rw [forward a ha x, M.twice]
  · have := forward (-a) (by linarith) (M.flip x)
    rw [this, M.twice, neg_neg]

/-- **Inward says it all.** With nothing put in about the mirror: steps lead inward exactly if two things hold together. The clock draws them in by `exp (-2 π t)`, and the mirror turns them into their opposites. (`inward_iff_two_pi` had to take the second as given.) -/
theorem inward_iff_pace_and_mirror (R : Ray H) (all : Dense (Submodule.span ℂ M.side : Set H)) : (∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) ↔
    (∀ t a : ℝ, 0 ≤ a → ∀ x, M.clock t (R.step a x) = R.step ((Real.exp (-(2 * Real.pi * t)) * a : ℝ) : ℂ) (M.clock t x)) ∧ ∀ (a : ℝ) x, M.flip (R.step a x) = R.step ((-a : ℝ) : ℂ) (M.flip x) :=
  ⟨fun inward => have o := in_the_mirror_a_step_is_a_step_back M R inward all; ⟨(M.inward_iff_two_pi R o all).mp inward, o⟩, fun h => (M.inward_iff_two_pi R h.2 all).mpr h.1⟩

/-- What one sees in the mirror of a cut that has been moved by the step `a`: step back, look, step forward. -/
noncomputable def mirrorAt (R : Ray H) (a : ℝ) (x : H) : H := R.step a (M.flip (R.step ((-a : ℝ) : ℂ) x))

/-- **Two mirrors make a step.** Look into the mirror of one cut, and then into the mirror of the same cut moved by `a`. What you see has been moved by `2 a`, and is mirrored no more. The other way round it has been moved back. So whoever has edges to look across has steps as well. -/
theorem two_mirrors_make_a_step (R : Ray H) (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H))
    (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) (a c : ℝ) (x : H) : mirrorAt M R a (mirrorAt M R c x) = R.step ((2 * (a - c) : ℝ) : ℂ) x := by
  have o := in_the_mirror_a_step_is_a_step_back M R inward all
  simp only [mirrorAt, o, M.twice, neg_neg]
  rw [← steps_add, ← steps_add, ← steps_add]
  refine congrArg (fun z : ℝ => R.step (z : ℂ) x) ?_
  ring

end mirror

/-! ## The number that crosses an edge -/

section number

/-- How two places on the road of a ball come together: first as far as to `u`, and from there as far as to `v`. The middle is `0`, the edge is at `1` and at `-1`, and what lies beyond is outside. Speeds come together in the same way. -/
noncomputable def meet (u v : ℝ) : ℝ := (u + v) / (1 + u * v)

/-- The one number of a place. -/
noncomputable def worth (u : ℝ) : ℝ := (1 + u) / (1 - u)

/-- **One number crosses,** inside, outside and from the one to the other: numbers multiply where places come together. -/
theorem worths_multiply {u v : ℝ} (hu : u ≠ 1) (hv : v ≠ 1) (h : 1 + u * v ≠ 0) : worth (meet u v) = worth u * worth v := by
  have a : 1 - u ≠ 0 := sub_ne_zero.mpr hu.symm
  have b : 1 - v ≠ 0 := sub_ne_zero.mpr hv.symm
  have e1 : 1 + meet u v = (1 + u) * (1 + v) / (1 + u * v) := by rw [meet]; field_simp; ring
  have e2 : 1 - meet u v = (1 - u) * (1 - v) / (1 + u * v) := by rw [meet]; field_simp; ring
  rw [worth, worth, worth, e1, e2]
  field_simp

/-- **Its sign says on which side of the edge one is.** -/
theorem inside_iff_positive {u : ℝ} (hu : u ≠ 1) : |u| < 1 ↔ 0 < worth u := by
  rw [worth, abs_lt, div_pos_iff]
  constructor
  · rintro ⟨a, b⟩
    exact Or.inl ⟨by linarith, by linarith⟩
  · rintro (⟨a, b⟩ | ⟨a, b⟩)
    · exact ⟨by linarith, by linarith⟩
    · linarith

/-- **Upside down is the other side.** Turn a place inside out, and only the sign of its number changes. -/
theorem upside_down_is_the_other_side {u : ℝ} (h0 : u ≠ 0) (h1 : u ≠ 1) : worth (1 / u) = -worth u := by
  have a : 1 - u ≠ 0 := sub_ne_zero.mpr h1.symm
  have b : u - 1 ≠ 0 := sub_ne_zero.mpr h1
  have c : 1 - 1 / u ≠ 0 := by
    rw [one_sub_div h0]
    exact div_ne_zero b h0
  rw [worth, worth, div_eq_iff c]
  field_simp
  ring

/-- **Its size is the time on the clock.** At the time `t` the road is at `tanh (π t)` (`road_of_the_ball`), and the number is `exp (2 π t)`. -/
theorem its_size_is_the_time (t : ℝ) : worth (Real.tanh (Real.pi * t)) = Real.exp (2 * Real.pi * t) := by
  have c := (Real.cosh_pos (Real.pi * t)).ne'
  have e := Real.exp_pos (-(Real.pi * t))
  have s : 1 - Real.tanh (Real.pi * t) = Real.exp (-(Real.pi * t)) / Real.cosh (Real.pi * t) := by
    rw [Real.tanh_eq_sinh_div_cosh, ← Real.cosh_sub_sinh]
    field_simp
  have p : 1 + Real.tanh (Real.pi * t) = Real.exp (Real.pi * t) / Real.cosh (Real.pi * t) := by
    rw [Real.tanh_eq_sinh_div_cosh, ← Real.cosh_add_sinh]
    field_simp
  rw [worth, s, p, div_div_div_cancel_right₀ c, ← Real.exp_sub]
  congr 1
  ring

/-- Two that are outside come together inside. -/
theorem two_outsides_make_an_inside {u v : ℝ} (hu : 1 < |u|) (hv : 1 < |v|) (h : 1 + u * v ≠ 0) : |meet u v| < 1 := by
  have su : 1 < u ^ 2 := by rw [← sq_abs]; nlinarith
  have sv : 1 < v ^ 2 := by rw [← sq_abs]; nlinarith
  rw [meet, abs_div, div_lt_one (abs_pos.mpr h), ← sq_lt_sq]
  nlinarith [mul_pos (sub_pos.mpr su) (sub_pos.mpr sv)]

/-- **Whatever number crosses, it is the time.** Let some number of the places add where places come together, and let it change without jumps along the road. Then it is the time of the clock, in some unit. -/
theorem whatever_number_crosses_is_the_time {w : ℝ → ℝ} (no_jumps : Continuous fun t : ℝ => w (Real.tanh (Real.pi * t))) (adds : ∀ u v, |u| < 1 → |v| < 1 → w (meet u v) = w u + w v) (t : ℝ) :
    w (Real.tanh (Real.pi * t)) = t * w (Real.tanh Real.pi) := by
  have small : ∀ x : ℝ, |Real.tanh x| < 1 := fun x => Real.abs_tanh_lt_one x
  have join : ∀ s t : ℝ, meet (Real.tanh (Real.pi * s)) (Real.tanh (Real.pi * t)) = Real.tanh (Real.pi * (s + t)) := fun s t => by
    have a := (Real.cosh_pos (Real.pi * s)).ne'
    have b := (Real.cosh_pos (Real.pi * t)).ne'
    have c := (Real.cosh_pos (Real.pi * (s + t))).ne'
    have d : 1 + Real.tanh (Real.pi * s) * Real.tanh (Real.pi * t) = Real.cosh (Real.pi * (s + t)) / (Real.cosh (Real.pi * s) * Real.cosh (Real.pi * t)) := by
      rw [mul_add, Real.cosh_add, Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh]
      field_simp
    rw [meet, d, div_eq_iff (by positivity), Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh, mul_add, Real.sinh_add]
    rw [mul_add] at c
    field_simp
  let f : ℝ →+ ℝ := AddMonoidHom.mk' (fun t => w (Real.tanh (Real.pi * t))) fun s t => by rw [← join, adds _ _ (small _) (small _)]
  have h := map_real_smul f no_jumps t 1
  simpa [f] using h

/-- At the road of the ball, times add where places come together. -/
theorem times_add (s t : ℝ) : meet (Real.tanh (Real.pi * s)) (Real.tanh (Real.pi * t)) = Real.tanh (Real.pi * (s + t)) := by
  have a := (Real.cosh_pos (Real.pi * s)).ne'
  have b := (Real.cosh_pos (Real.pi * t)).ne'
  have c := (Real.cosh_pos (Real.pi * (s + t))).ne'
  have d : 1 + Real.tanh (Real.pi * s) * Real.tanh (Real.pi * t) = Real.cosh (Real.pi * (s + t)) / (Real.cosh (Real.pi * s) * Real.cosh (Real.pi * t)) := by
    rw [mul_add, Real.cosh_add, Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh]
    field_simp
  rw [meet, d, div_eq_iff (by positivity), Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh, mul_add, Real.sinh_add]
  rw [mul_add] at c
  field_simp

/-- The places inside the edge. -/
def Inside : Type := {u : ℝ // |u| < 1}

/-- Where the road of the ball is at the time `t`. -/
noncomputable def atTime (t : ℝ) : Inside := ⟨Real.tanh (Real.pi * t), (road_of_the_ball t).2.2⟩

/-- Each place inside has its time, and only one. -/
theorem each_place_has_its_time : Function.Bijective atTime := by
  constructor
  · intro s t h
    exact mul_left_cancel₀ Real.pi_ne_zero (Real.tanh_injective (congrArg Subtype.val h))
  · rintro ⟨u, hu⟩
    refine ⟨Real.artanh u / Real.pi, Subtype.ext ?_⟩
    change Real.tanh (Real.pi * (Real.artanh u / Real.pi)) = u
    rw [mul_div_cancel₀ _ Real.pi_ne_zero, Real.tanh_artanh (abs_lt.mp hu)]

/-- Two places inside come together inside. -/
theorem stay_inside {u v : ℝ} (hu : |u| < 1) (hv : |v| < 1) : |meet u v| < 1 := by
  obtain ⟨s, hs⟩ := each_place_has_its_time.2 ⟨u, hu⟩
  obtain ⟨t, ht⟩ := each_place_has_its_time.2 ⟨v, hv⟩
  have hs' : Real.tanh (Real.pi * s) = u := congrArg Subtype.val hs
  have ht' : Real.tanh (Real.pi * t) = v := congrArg Subtype.val ht
  rw [← hs', ← ht', times_add]
  exact (road_of_the_ball _).2.2

/-- Two places inside, come together. -/
noncomputable def together (a b : Inside) : Inside := ⟨meet a.1 b.1, stay_inside a.2 b.2⟩

theorem together_at (s t : ℝ) : together (atTime s) (atTime t) = atTime (s + t) := Subtype.ext (times_add s t)

/-- **On the road of the ball every small loop closes.** -/
theorem on_the_road_loops_close : Reconstruction.Closes together := by
  let e := Equiv.ofBijective atTime each_place_has_its_time
  have h := Reconstruction.one_number_closes (w := e.symm) (v := e.symm) (f := atTime) each_place_has_its_time.1
  have same : together = fun a b => atTime (e.symm a + e.symm b) := by
    funext a b
    obtain ⟨s, rfl⟩ := each_place_has_its_time.2 a
    obtain ⟨t, rfl⟩ := each_place_has_its_time.2 b
    rw [together_at, show e.symm (atTime s) = s from e.symm_apply_apply s, show e.symm (atTime t) = t from e.symm_apply_apply t]
  rw [same]
  exact h

/-- **So a number is born there, and it is the time.** Nothing is put in but how places come together. Loops close on the road, so the places can be added like numbers (`loops_make_a_number`). And whichever number of this kind one takes, if it has no jumps it is the time of the clock, in some unit. -/
theorem the_number_of_the_road_is_the_time : (∃ (_ : AddCommGroup Inside) (w v : Inside ≃ Inside), ∀ a b, together a b = w a + v b) ∧
    ∀ w : ℝ → ℝ, (Continuous fun t : ℝ => w (Real.tanh (Real.pi * t))) → (∀ u v, |u| < 1 → |v| < 1 → w (meet u v) = w u + w v) → ∀ t, w (Real.tanh (Real.pi * t)) = t * w (Real.tanh Real.pi) := by
  refine ⟨?_, fun w c h t => whatever_number_crosses_is_the_time c h t⟩
  have swap : ∀ a b, together a b = together b a := fun a b => by
    obtain ⟨s, rfl⟩ := each_place_has_its_time.2 a
    obtain ⟨t, rfl⟩ := each_place_has_its_time.2 b
    rw [together_at, together_at, add_comm]
  have hB : ∀ a, Function.Bijective (together a) := fun a => by
    obtain ⟨s, rfl⟩ := each_place_has_its_time.2 a
    constructor
    · intro b c h
      obtain ⟨t, rfl⟩ := each_place_has_its_time.2 b
      obtain ⟨r, rfl⟩ := each_place_has_its_time.2 c
      rw [together_at, together_at] at h
      rw [add_left_cancel (each_place_has_its_time.1 h)]
    · intro c
      obtain ⟨r, rfl⟩ := each_place_has_its_time.2 c
      exact ⟨atTime (r - s), by rw [together_at]; congr 1; ring⟩
  have hA : ∀ b, Function.Bijective fun a => together a b := fun b => by
    have : (fun a => together a b) = together b := funext fun a => swap a b
    rw [this]
    exact hB b
  exact Reconstruction.loops_make_a_number (atTime 0) (atTime 0) hA hB on_the_road_loops_close

/-- **The number grows steadily.** Whatever obeys the plus law `x' = 1 - x²`, inside or outside, its number grows by the same rule: twice itself. -/
theorem the_number_grows_steadily {x : ℝ → ℝ} {t : ℝ} (h1 : x t ≠ 1) (h : HasDerivAt x (1 - 1 * x t ^ 2) t) : HasDerivAt (fun s => worth (x s)) (2 * worth (x t)) t := by
  have z : 1 - x t ≠ 0 := sub_ne_zero.mpr h1.symm
  have d := (h.const_add 1).div (h.const_sub 1) z
  refine d.congr_deriv ?_
  rw [worth]
  field_simp
  ring

/-- **The law from above is the same road with the other sign.** `uhl_from_above` comes down to the edge from outside. Its number is the number of the road inside, with a minus. So inside and outside are one road, read with the two signs of one number. -/
theorem from_above_only_the_sign_changes {t : ℝ} (ht : t ≠ 0) : HasDerivAt (fun s => worth (1 / Real.tanh s)) (2 * worth (1 / Real.tanh t)) t ∧ worth (1 / Real.tanh t) = -worth (Real.tanh t) := by
  have z : Real.tanh t ≠ 0 := fun h => ht (Real.tanh_injective (h.trans Real.tanh_zero.symm))
  have o : Real.tanh t ≠ 1 := (Real.tanh_lt_one t).ne
  refine ⟨the_number_grows_steadily (fun h => o ?_) (Reconstruction.uhl_from_above ht), upside_down_is_the_other_side z o⟩
  rw [div_eq_iff z, one_mul] at h
  exact h.symm

end number

/-! ## The view from outside, and the ring -/

section ring

/-- **A ring has a view from outside exactly if nothing is left over once round.** Each link says how to get from one place to the next. `twist_obstructs` is one half of this, for links that only say *same* or *opposite*. It holds for links of any kind, also for those whose order matters. -/
theorem a_ring_has_a_view_iff {G : Type*} [Group G] {n : ℕ} (link : Fin (n + 1) → G) : (∃ view : Fin (n + 1) → G, ∀ i, link i = (view i)⁻¹ * view (i + 1)) ↔ (List.ofFn link).prod = 1 := by
  have last : Fin.partialProd link (Fin.last (n + 1)) = (List.ofFn link).prod := by
    rw [Fin.partialProd, List.take_of_length_le (by simp)]
  rw [← last]
  constructor
  · rintro ⟨view, h⟩
    have go : ∀ k : ℕ, ∀ hk : k < n + 2, Fin.partialProd link ⟨k, hk⟩ = (view 0)⁻¹ * view (Fin.ofNat (n + 1) k) := by
      intro k
      induction k with
      | zero => intro hk; simp [show (⟨0, hk⟩ : Fin (n + 2)) = 0 from rfl]
      | succ k ih =>
        intro hk
        have s := Fin.partialProd_succ link ⟨k, by omega⟩
        rw [show (⟨k + 1, hk⟩ : Fin (n + 2)) = (⟨k, by omega⟩ : Fin (n + 1)).succ from rfl, s]
        rw [show (⟨k, by omega⟩ : Fin (n + 1)).castSucc = (⟨k, by omega⟩ : Fin (n + 2)) from rfl, ih (by omega), h]
        have a : (Fin.ofNat (n + 1) k) = (⟨k, by omega⟩ : Fin (n + 1)) := Fin.ext (by simp [Fin.ofNat, Nat.mod_eq_of_lt (show k < n + 1 by omega)])
        have b : (⟨k, by omega⟩ : Fin (n + 1)) + 1 = Fin.ofNat (n + 1) (k + 1) := Fin.ext (by simp [Fin.ofNat, Fin.add_def])
        rw [a, b]
        group
    have := go (n + 1) (by omega)
    rw [show (Fin.last (n + 1)) = (⟨n + 1, by omega⟩ : Fin (n + 2)) from rfl, this, show Fin.ofNat (n + 1) (n + 1) = 0 from Fin.ext (by simp [Fin.ofNat])]
    group
  · intro h
    refine ⟨fun i => Fin.partialProd link i.castSucc, fun i => ?_⟩
    have s := Fin.partialProd_succ link i
    change link i = (Fin.partialProd link i.castSucc)⁻¹ * Fin.partialProd link (i + 1).castSucc
    rcases eq_or_ne i (Fin.last n) with rfl | ne
    · have z : (Fin.last n : Fin (n + 1)) + 1 = 0 := by simp
      rw [show (Fin.last n).succ = Fin.last (n + 1) from rfl, h] at s
      rw [z]
      simp only [Fin.castSucc_zero, Fin.partialProd_zero, mul_one]
      exact (inv_eq_of_mul_eq_one_right s.symm).symm
    · have z : (i + 1).castSucc = i.succ := by
        refine Fin.ext ?_
        have : (i : ℕ) < n := lt_of_le_of_ne (Nat.le_of_lt_succ i.2) fun e => ne (Fin.ext e)
        simp [Fin.add_def, Nat.mod_eq_of_lt (show (i : ℕ) + 1 < n + 1 by omega)]
      rw [z, s]
      group

/-- **So the links of a ring can be filled in.** Say how to get from each place to every other, so that it never matters by which way one goes (`outside_view_iff`). That can be done exactly if nothing is left over once round. -/
theorem a_ring_can_be_filled_in_iff {G : Type*} [Group G] {n : ℕ} (link : Fin (n + 1) → G) :
    (∃ full : Fin (n + 1) → Fin (n + 1) → G, (∀ i, full (i + 1) i = link i) ∧ ∀ x y z, full y z * full x y = full x z) ↔ (List.ofFn link).prod = 1 := by
  rw [← a_ring_has_a_view_iff]
  constructor
  · rintro ⟨full, h, c⟩
    obtain ⟨view, v⟩ := (Reconstruction.outside_view_iff full).mpr c
    exact ⟨fun i => (view i)⁻¹, fun i => by rw [← h, v, inv_inv]⟩
  · rintro ⟨view, v⟩
    exact ⟨fun x y => (view y)⁻¹ * view x, fun i => (v i).symm, (Reconstruction.outside_view_iff _).mp ⟨fun i => (view i)⁻¹, fun x y => by rw [inv_inv]⟩⟩

/-- **The twist is the only obstacle.** Each link of a ring says *same* or *opposite*. `twist_obstructs`: if the signs multiply to -1, there is no shared convention. And that is all that can stand in the way. -/
theorem the_twist_is_the_only_obstacle {n : ℕ} (s : Fin (n + 1) → ℤˣ) : (∃ e : Fin (n + 1) → ℤˣ, ∀ i, e i * s i * e (i + 1) = 1) ↔ ∏ i, s i = 1 := by
  constructor
  · rintro ⟨e, h⟩
    rcases Int.units_eq_one_or (∏ i, s i) with p | p
    · exact p
    · exfalso
      refine twist_obstructs (fun i => (s i : ℤ)) ?_ ⟨fun i => (e i : ℤ), fun i => ?_, fun i => ?_⟩
      · have := congrArg Units.val p
        push_cast at this
        exact this
      · beta_reduce
        have q := congrArg Units.val (Int.units_mul_self (e i))
        rwa [Units.val_mul, Units.val_one] at q
      · beta_reduce
        have q := congrArg Units.val (h i)
        rwa [Units.val_mul, Units.val_mul, Units.val_one] at q
  · intro p
    obtain ⟨view, v⟩ := (a_ring_has_a_view_iff s).mpr (by rw [List.prod_ofFn]; exact p)
    exact ⟨view, fun i => by rw [v, mul_inv_cancel_left, Int.units_mul_self]⟩

end ring
end InsideKernel.Pairs