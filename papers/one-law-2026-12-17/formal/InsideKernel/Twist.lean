import InsideKernel.Law

/-!
# The cut and the twist

`Law.lean` is about a whole. This file is about someone in it. They stand somewhere, and what they can tell is a table: what
lies on this side of the cut against what lies on the other.

**What a thing is.** Two things that nothing across the cut can tell apart are one thing (`Same`). `things_are_least`: whatever
carries all that can be told carries at least the things. `things_are_unique`: if it carries nothing besides, it is the
things, up to their names. `law_iff_sameness_kept`: a step is a law for things exactly if it keeps what is the same.

**Moving the cut round a loop.** On a loop there is something before and something after. `cut_moves_round_iff`: the cut can be
moved round exactly if before and after agree on what makes no difference. `the_twist`: then there is exactly one way to do
it, and it is lawful: it respects joining. `no_twist_iff`: it does nothing exactly if loops have no starting point.
`one_twist_for_all`: whoever weighs the same things differently has the same twist, up to a change that they can make
themselves.

**A part that is never less than nothing.** For a part, the law is asked of one traveller only.
`part_is_quantum`: that is enough to make it a quantum record. `twist_exists`: it has exactly one twist.
`twist_only_stretches`: the twist never turns anything, it only stretches. `echo_undoes_the_twist`: run backwards, it is
undone. `whole_iff_echo_as_heavy`: there is no twist exactly if every way weighs as much as its echo.
`twist_is_inside`: the twist is something the part could do itself.

**One number, two laws.** `one_number_two_laws`: the twist stretches a way by `exp E`, and that is an arrow, with the plus sign.
Its other half turns the same way by `E` in every unit of time, and that is a clock, with the minus sign.
`part_has_a_clock`: the turning half is a clock: it keeps joins, echoes and all that can be told.
`two_clocks_cancel`: the whole that is cut in two gives both sides a clock, and the two run against each other.
-/

namespace InsideKernel.Reconstruction

open Matrix

open scoped ComplexOrder

/-! ## What a thing is -/

section Things

variable {X Y K : Type*}

/-- Two things are the same if nothing across the cut can tell them apart. -/
def Same (T : X → Y → K) : Setoid X where
  r x x' := ∀ y, T x y = T x' y
  iseqv := ⟨fun _ _ => rfl, fun h y => (h y).symm, fun h h' y => (h y).trans (h' y)⟩

/-- What is left of the things on this side when everything that makes no difference is dropped. -/
def Thing (T : X → Y → K) := Quotient (Same T)

/-- The thing that `x` is. -/
def thing (T : X → Y → K) (x : X) : Thing T := Quotient.mk (Same T) x

theorem thing_eq_iff {T : X → Y → K} {x x' : X} : thing T x = thing T x' ↔ ∀ y, T x y = T x' y :=
  Quotient.eq (r := Same T)

/-- **Whatever carries all that can be told carries at least the things.** Let `p` say what is noted about `x`, and let all
that can be told be read off the note. Then the note fixes the thing, in exactly one way. -/
theorem things_are_least {S : Type*} (T : X → Y → K) (p : X → S) (hp : Function.Surjective p) (q : S → Y → K)
    (h : ∀ x y, T x y = q (p x) y) : ∃! r : S → Thing T, ∀ x, r (p x) = thing T x := by
  refine ⟨fun s => thing T (hp s).choose, fun x => thing_eq_iff.mpr fun y => ?_, fun r hr => funext fun s => ?_⟩
  · rw [h, h, (hp (p x)).choose_spec]
  · conv_lhs => rw [← (hp s).choose_spec]
    exact hr _

/-- **And if it carries nothing besides, it is the things, up to their names.** -/
theorem things_are_unique {S : Type*} (T : X → Y → K) (p : X → S) (hp : Function.Surjective p) (q : S → Y → K)
    (h : ∀ x y, T x y = q (p x) y) (lean : ∀ s s', (∀ y, q s y = q s' y) → s = s') :
    ∃ e : S ≃ Thing T, ∀ x, e (p x) = thing T x := by
  obtain ⟨r, hr, -⟩ := things_are_least T p hp q h
  refine ⟨Equiv.ofBijective r ⟨fun s s' e => ?_, fun t => ?_⟩, hr⟩
  · obtain ⟨x, rfl⟩ := hp s
    obtain ⟨x', rfl⟩ := hp s'
    rw [hr, hr, thing_eq_iff] at e
    exact lean _ _ fun y => by rw [← h, ← h, e]
  · obtain ⟨x, rfl⟩ := Quotient.exists_rep t
    exact ⟨p x, hr x⟩

/-- **A step is a law for things exactly if it keeps what is the same.** -/
theorem law_iff_sameness_kept (T : X → Y → K) (f : X → X) :
    (∃ F : Thing T → Thing T, ∀ x, F (thing T x) = thing T (f x)) ↔
      ∀ x x', thing T x = thing T x' → thing T (f x) = thing T (f x') := by
  constructor
  · rintro ⟨F, h⟩ x x' e
    rw [← h, ← h, e]
  · intro h
    exact ⟨Quotient.lift (fun x => thing T (f x)) fun x x' e => h x x' (Quotient.sound e), fun x => rfl⟩

/-- **Move the cut past a step, and the step is a law.** If what a step does on this side could as well be done on the other
side, then it takes things to things, in exactly one way. -/
theorem moving_the_cut_gives_laws (T : X → Y → K) (f : X → X) (f' : Y → Y) (slide : ∀ x y, T (f x) y = T x (f' y)) :
    ∃! F : Thing T → Thing T, ∀ x, F (thing T x) = thing T (f x) := by
  obtain ⟨F, hF⟩ := (law_iff_sameness_kept T f).mpr fun x x' e => by
    rw [thing_eq_iff] at e ⊢
    exact fun y => by rw [slide, slide, e]
  exact ⟨F, hF, fun G hG => funext fun t => by
    obtain ⟨x, rfl⟩ := Quotient.exists_rep t
    exact (hG x).trans (hF x).symm⟩

end Things

/-! ## Moving the cut round a loop -/

section Round

variable {K A : Type*} [Field K] [Ring A] [Algebra K A] (W : A →ₗ[K] K)

/-- The table of a loop that is cut in two places: `a` on one side and `b` on the other. -/
noncomputable def table : A →ₗ[K] A →ₗ[K] K := (LinearMap.mul K A).compr₂ W

theorem table_apply (a b : A) : table W a b = W (a * b) := rfl

variable [FiniteDimensional K A]

/-- **The cut can be moved round exactly if before and after agree on what makes no difference.** On the left: whatever stands
before something can be replaced by something that stands after it. On the right: what makes no difference before makes none
after, and the other way round. -/
theorem cut_moves_round_iff :
    (∀ a, ∃ c, ∀ b, W (a * b) = W (b * c)) ↔ ∀ a, (∀ b, W (a * b) = 0) ↔ ∀ b, W (b * a) = 0 := by
  have mem : ∀ a, a ∈ LinearMap.ker (table W) ↔ ∀ b, W (a * b) = 0 := fun a => by
    rw [LinearMap.mem_ker, LinearMap.ext_iff]; rfl
  have mem' : ∀ a, a ∈ LinearMap.ker (table W).flip ↔ ∀ b, W (b * a) = 0 := fun a => by
    rw [LinearMap.mem_ker, LinearMap.ext_iff]; rfl
  have ann := LinearMap.dualAnnihilator_ker_eq_range_flip (B := table W)
  have ann' := LinearMap.dualAnnihilator_ker_eq_range_flip (B := (table W).flip)
  rw [LinearMap.flip_flip] at ann'
  constructor
  · intro h
    have le : LinearMap.ker (table W) ≤ LinearMap.ker (table W).flip := fun a ha => by
      rw [mem] at ha
      rw [mem']
      intro b
      obtain ⟨c, hc⟩ := h b
      rw [hc, ha]
    have eq : LinearMap.ker (table W) = LinearMap.ker (table W).flip := by
      refine Submodule.eq_of_le_of_finrank_eq le ?_
      have r2 : Module.finrank K (LinearMap.range (table W).flip) + Module.finrank K (LinearMap.ker (table W).flip)
          = Module.finrank K A := LinearMap.finrank_range_add_finrank_ker (table W).flip
      have r3 : Module.finrank K (LinearMap.ker (table W)) + Module.finrank K (LinearMap.range (table W).flip)
          = Module.finrank K A := by
        have := Subspace.finrank_add_finrank_dualAnnihilator_eq (LinearMap.ker (table W))
        rw [ann] at this
        exact this
      omega
    intro a
    rw [← mem, ← mem', eq]
  · intro h a
    have eq : LinearMap.ker (table W) = LinearMap.ker (table W).flip := by
      ext a; rw [mem, mem', h]
    have : table W a ∈ LinearMap.range (table W).flip := by
      rw [← ann, eq, ann']
      exact ⟨a, rfl⟩
    obtain ⟨c, hc⟩ := this
    exact ⟨c, fun b => (LinearMap.congr_fun hc b).symm⟩

/-- **The twist.** If nothing but nothing makes no difference, there is exactly one way to move the cut round, and it is
lawful: it keeps sums, joins and staying put. It is the same for every `b`. -/
theorem the_twist (sharp : ∀ a, (∀ b, W (a * b) = 0) → a = 0) :
    ∃! σ : A ≃ₐ[K] A, ∀ a b, W (a * b) = W (b * σ a) := by
  have k0 : LinearMap.ker (table W) = ⊥ := by
    rw [Submodule.eq_bot_iff]
    exact fun a ha => sharp a fun b => LinearMap.congr_fun (LinearMap.mem_ker.mp ha) b
  have ann := LinearMap.dualAnnihilator_ker_eq_range_flip (B := table W)
  rw [k0, Submodule.dualAnnihilator_bot] at ann
  have surj : Function.Surjective (table W).flip := by
    rw [← LinearMap.range_eq_top]
    exact ann.symm
  have size : Module.finrank K A = Module.finrank K (A →ₗ[K] K) := (Subspace.dual_finrank_eq (K := K) (V := A)).symm
  have inj : Function.Injective (table W).flip :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank size).mpr surj
  have sharp' : ∀ c c', (∀ b, W (b * c) = W (b * c')) → c = c' := fun c c' h => inj (LinearMap.ext h)
  have round : ∀ a, ∃ c, ∀ b, W (a * b) = W (b * c) := fun a => by
    obtain ⟨c, hc⟩ := surj (table W a)
    exact ⟨c, fun b => (LinearMap.congr_fun hc b).symm⟩
  choose s hs using round
  let f : A →ₐ[K] A :=
    { toFun := s
      map_one' := sharp' _ _ fun b => by rw [← hs, one_mul, mul_one]
      map_mul' := fun a a' => sharp' _ _ fun b => by rw [← hs, mul_assoc, hs, mul_assoc, hs, mul_assoc]
      map_zero' := sharp' _ _ fun b => by rw [← hs, zero_mul, mul_zero]
      map_add' := fun a a' => sharp' _ _ fun b => by rw [← hs, add_mul, mul_add, map_add, map_add, hs a, hs a']
      commutes' := fun r => sharp' _ _ fun b => by rw [← hs, Algebra.commutes] }
  have finj : Function.Injective f := (injective_iff_map_eq_zero f).mpr fun a ha => sharp a fun b => by
    rw [hs, show s a = 0 from ha, mul_zero, map_zero]
  refine ⟨AlgEquiv.ofBijective f ⟨finj, LinearMap.surjective_of_injective (f := f.toLinearMap) finj⟩, hs, fun τ hτ => ?_⟩
  ext a
  exact sharp' _ _ fun b => by rw [← hτ, hs]; rfl

omit [FiniteDimensional K A] in
/-- The twist changes nothing that can be told of one thing alone. -/
theorem twist_keeps_the_reading {σ : A → A} (hσ : ∀ a b, W (a * b) = W (b * σ a)) (a : A) : W (σ a) = W a := by
  have := hσ a 1
  rwa [mul_one, one_mul, eq_comm] at this

omit [FiniteDimensional K A] in
/-- **There is no twist exactly if loops have no starting point.** -/
theorem no_twist_iff (sharp' : ∀ c c', (∀ b, W (b * c) = W (b * c')) → c = c') {σ : A → A}
    (hσ : ∀ a b, W (a * b) = W (b * σ a)) : (∀ a, σ a = a) ↔ ∀ a b, W (a * b) = W (b * a) := by
  constructor
  · intro h a b; rw [hσ, h]
  · exact fun h a => sharp' _ _ fun b => by rw [← hσ, h]

omit [FiniteDimensional K A] in
/-- **A clock needs an order.** If it never matters which of two things comes first, there is no twist: no arrow and no
clock. -/
theorem no_order_no_twist (order_free : ∀ a b : A, a * b = b * a) (sharp' : ∀ c c', (∀ b, W (b * c) = W (b * c')) → c = c')
    {σ : A → A} (hσ : ∀ a b, W (a * b) = W (b * σ a)) (a : A) : σ a = a :=
  (no_twist_iff W sharp' hσ).mpr (fun a b => by rw [order_free]) a

omit [FiniteDimensional K A] in
/-- **One twist for all, up to what anyone can do themselves.** Someone else weighs the same things differently, by a factor
`u` that can be undone. Their twist is the first one, followed by a change of names that uses only things within reach. So
the two arrows differ, but not by anything that lies outside. -/
theorem one_twist_for_all (sharp' : ∀ c c', (∀ b, W (b * c) = W (b * c')) → c = c') {σ : A →ₐ[K] A}
    (hσ : ∀ a b, W (a * b) = W (b * σ a)) (u : Aˣ) {σ' : A → A}
    (hσ' : ∀ a b, W (u * (a * b)) = W (u * (b * σ' a))) (a : A) :
    σ' a = σ u * σ a * σ ↑u⁻¹ := by
  have key : σ' a * σ u = σ u * σ a := sharp' _ _ fun b => by
    rw [← mul_assoc, ← hσ, ← hσ', ← mul_assoc, hσ, _root_.map_mul σ]
  rw [← key, mul_assoc, ← map_mul, Units.mul_inv, map_one, mul_one]

end Round

/-! ## A part that is never less than nothing -/

section Part

variable {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (W : A →ₗ[ℂ] ℂ)

/-- If going out and coming back never counts less than nothing, then an echo has the mirror image of the value. -/
theorem value_of_echo (pos : ∀ a, 0 ≤ W (star a * a)) (a : A) : W (star a) = star (W a) := by
  have im0 : ∀ a, (W (star a * a)).im = 0 := fun a => (Complex.nonneg_iff.mp (pos a)).2.symm
  have h1 := im0 (1 + a)
  have h2 := im0 (1 + Complex.I • a)
  have h3 := im0 1
  have h4 := im0 a
  have e1 : star (1 + a) * (1 + a) = star 1 * 1 + a + star a + star a * a := by
    rw [star_add, star_one, add_mul, mul_add, mul_add]; simp only [one_mul, mul_one]; abel
  have e2 : star (1 + Complex.I • a) * (1 + Complex.I • a)
      = star 1 * 1 + Complex.I • a - Complex.I • star a + star a * a := by
    rw [star_add, star_one, star_smul, add_mul, mul_add, mul_add, Complex.star_def, Complex.conj_I]
    simp only [one_mul, mul_one, neg_smul, neg_mul, smul_mul_smul_comm, Complex.I_mul_I, neg_neg, one_smul]
    abel
  rw [e1] at h1
  rw [e2] at h2
  simp only [map_add, map_sub, map_smul, smul_eq_mul, Complex.add_im, Complex.sub_im, Complex.mul_im, Complex.I_re,
    Complex.I_im, zero_mul, one_mul, zero_add] at h1 h2
  apply Complex.ext
  · rw [Complex.star_def, Complex.conj_re]; linarith
  · rw [Complex.star_def, Complex.conj_im]; linarith

/-- **There is no twist exactly if every way weighs as much as its echo.** Go out and back, or back and out. If that never
makes a difference, loops have no starting point. Nothing else is needed. -/
theorem whole_iff_echo_as_heavy : (∀ a, W (a * star a) = W (star a * a)) ↔ ∀ a b, W (a * b) = W (b * a) := by
  constructor
  · intro h a b
    have d : ∀ a c, W (a * star c) = W (star c * a) := fun a c => by
      have h1 := h (a + c)
      have h2 := h (a + Complex.I • c)
      simp only [star_add, star_smul, Complex.star_def, Complex.conj_I, add_mul, mul_add, map_add, smul_mul_assoc,
        mul_smul_comm, map_smul, smul_eq_mul, h a, h c] at h1 h2
      have h3 : W (a * star c) + W (c * star a) = W (star c * a) + W (star a * c) := by linear_combination h1
      have h4 : -Complex.I * W (a * star c) + Complex.I * W (c * star a)
          = -Complex.I * W (star c * a) + Complex.I * W (star a * c) := by linear_combination h2
      have h5 : Complex.I * (2 * W (a * star c)) = Complex.I * (2 * W (star c * a)) := by
        linear_combination Complex.I * h3 - h4
      exact mul_left_cancel₀ two_ne_zero (mul_left_cancel₀ Complex.I_ne_zero h5)
    simpa only [star_star] using d a (star b)
  · exact fun h a => h a (star a)

variable (pos : ∀ a, a ≠ 0 → 0 < W (star a * a))
include pos

omit [StarModule ℂ A] in
theorem never_below (a : A) : 0 ≤ W (star a * a) := by
  by_cases h : a = 0
  · rw [h, mul_zero, map_zero]
  · exact (pos a h).le

omit [StarModule ℂ A] in
/-- Whatever makes no difference before anything is nothing. -/
theorem sharp_before (a : A) (h : ∀ b, W (a * b) = 0) : a = 0 := by
  by_contra h0
  have := pos (star a) (star_ne_zero.mpr h0)
  rw [star_star, h] at this
  exact lt_irrefl _ this

omit [StarModule ℂ A] in
/-- Whatever makes no difference after anything is nothing. -/
theorem sharp_after (c c' : A) (h : ∀ b, W (b * c) = W (b * c')) : c = c' := by
  by_contra h0
  have := pos (c - c') (sub_ne_zero.mpr h0)
  rw [mul_sub, map_sub, h, sub_self] at this
  exact lt_irrefl _ this

/-- **A part is a quantum record.** Ask the law of one traveller only: going out and coming back counts more than nothing,
unless nothing was done. That is enough. There are complex matrices, one for each thing that can be done, that join by
multiplying and turn over for the echo, and there is one state `v` from which every value is read. The observer stands in
`v`. -/
theorem part_is_quantum [FiniteDimensional ℂ A] : ∃ (n : ℕ) (π : A →⋆ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ) (v : Fin n → ℂ),
    Function.Injective π ∧ ∀ a, W a = star v ⬝ᵥ (π a *ᵥ v) := by
  let core : InnerProductSpace.Core ℂ A :=
    { inner := fun a b => W (star a * b)
      conj_inner_symm := fun a b => by
        rw [← Complex.star_def, ← value_of_echo W (never_below W pos), star_mul, star_star]
      re_inner_nonneg := fun a => (Complex.nonneg_iff.mp (never_below W pos a)).1
      add_left := fun a b c => by rw [star_add, add_mul, map_add]
      smul_left := fun a b r => by rw [star_smul, smul_mul_assoc, map_smul, smul_eq_mul, Complex.star_def]
      definite := fun a h => by
        by_contra h0
        exact (pos a h0).ne' h }
  let _ : NormedAddCommGroup A := core.toNormedAddCommGroup
  let _ : InnerProductSpace ℂ A := InnerProductSpace.ofCore core.toCore
  have inn : ∀ a b : A, inner ℂ a b = W (star a * b) := fun a b => rfl
  let b := stdOrthonormalBasis ℂ A
  let P : A → Matrix (Fin (Module.finrank ℂ A)) (Fin (Module.finrank ℂ A)) ℂ := fun a => Matrix.of fun i j => inner ℂ (b i) (a * b j)
  have spread : ∀ a x : A, ∀ i, ∑ j, inner ℂ (b i) (a * b j) * inner ℂ (b j) x = inner ℂ (b i) (a * x) := by
    intro a x i
    conv_rhs => rw [← b.sum_repr x, Finset.mul_sum, inner_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [b.repr_apply_apply, mul_smul_comm, inner_smul_right, mul_comm]
  have back : ∀ a x y : A, inner ℂ (a * x) y = inner ℂ x (star a * y) := fun a x y => by
    rw [inn, inn, star_mul, mul_assoc]
  let π : A →⋆ₐ[ℂ] Matrix (Fin (Module.finrank ℂ A)) (Fin (Module.finrank ℂ A)) ℂ :=
    { toFun := P
      map_one' := by
        ext i j
        simp only [P, Matrix.of_apply, one_mul, Matrix.one_apply]
        exact orthonormal_iff_ite.mp b.orthonormal i j
      map_mul' := fun a c => by
        ext i j
        simp only [P, Matrix.mul_apply, Matrix.of_apply]
        rw [spread, mul_assoc]
      map_zero' := by ext i j; simp [P]
      map_add' := fun a c => by ext i j; simp only [P, Matrix.of_apply, Matrix.add_apply, add_mul, inner_add_right]
      commutes' := fun r => by
        ext i j
        simp only [P, Matrix.of_apply, Algebra.algebraMap_eq_smul_one, smul_mul_assoc, one_mul, inner_smul_right,
          Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
        rw [orthonormal_iff_ite.mp b.orthonormal i j]
      map_star' := fun a => by
        ext i j
        simp only [P, Matrix.star_apply, Matrix.of_apply]
        rw [← back, ← inner_conj_symm]; rfl }
  refine ⟨_, π, fun i => inner ℂ (b i) 1, ?_, fun a => ?_⟩
  · rw [injective_iff_map_eq_zero]
    intro a ha
    have h1 : ∀ i, inner ℂ (b i) (a * 1) = 0 := fun i => by
      rw [← spread a 1 i]
      exact Finset.sum_eq_zero fun j _ => by
        have : P a i j = 0 := by change π a i j = 0; rw [ha]; rfl
        rw [show inner ℂ (b i) (a * b j) = P a i j from rfl, this, zero_mul]
    rw [mul_one] at h1
    rw [← b.sum_repr a]
    exact Finset.sum_eq_zero fun i _ => by rw [b.repr_apply_apply, h1, zero_smul]
  · have h1 : (π a *ᵥ fun i => inner ℂ (b i) (1 : A)) = fun i => inner ℂ (b i) (a * 1) := by
      funext i
      exact spread a 1 i
    rw [h1, mul_one]
    have h2 := b.sum_inner_mul_inner (1 : A) a
    rw [inn 1 a, star_one, one_mul] at h2
    rw [← h2]
    simp only [dotProduct, Pi.star_apply]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← inner_conj_symm (1 : A) (b i)]; rfl

omit [StarModule ℂ A] in
/-- **Every part has exactly one twist.** -/
theorem twist_exists [FiniteDimensional ℂ A] : ∃! σ : A ≃ₐ[ℂ] A, ∀ a b, W (a * b) = W (b * σ a) :=
  the_twist W (sharp_before W pos)

omit [StarModule ℂ A] in
/-- **The twist never turns anything. It only stretches.** If the twist changes a way by nothing but a number, then this
number is the weight of the way forward over its weight backward, and so it is larger than zero. -/
theorem twist_only_stretches {σ : A → A} (hσ : ∀ a b, W (a * b) = W (b * σ a)) {a : A} (ha : a ≠ 0) {c : ℂ}
    (h : σ a = c • a) : c = W (a * star a) / W (star a * a) ∧ 0 < c := by
  have p1 := pos a ha
  have p2 := pos (star a) (star_ne_zero.mpr ha)
  rw [star_star, hσ, h, mul_smul_comm, map_smul, smul_eq_mul] at p2
  have e : W (a * star a) = c * W (star a * a) := by rw [hσ, h, mul_smul_comm, map_smul, smul_eq_mul]
  refine ⟨by rw [e, mul_div_cancel_right₀ _ p1.ne'], ?_⟩
  obtain ⟨r1, i1⟩ := Complex.pos_iff.mp p1
  obtain ⟨r2, i2⟩ := Complex.pos_iff.mp p2
  rw [Complex.mul_re, ← i1, mul_zero, sub_zero] at r2
  rw [Complex.mul_im, ← i1, mul_zero, zero_add] at i2
  exact Complex.pos_iff.mpr ⟨(pos_iff_pos_of_mul_pos r2).mpr r1, (by
    rcases mul_eq_zero.mp i2.symm with h | h
    · exact h.symm
    · exact absurd h r1.ne')⟩

/-- **The echo undoes the twist.** Twist and then run backwards, or run backwards and then twist the other way: the same.
So a film of the arrow, run backwards, shows the arrow reversed. -/
theorem echo_undoes_the_twist (σ : A ≃ₐ[ℂ] A) (hσ : ∀ a b, W (a * b) = W (b * σ a)) (a : A) :
    star (σ a) = σ.symm (star a) := by
  have e := value_of_echo W (never_below W pos)
  rw [AlgEquiv.eq_symm_apply]
  refine sharp_after W pos _ _ fun b => ?_
  rw [← hσ]
  have h1 := e (star b * σ a)
  rw [← hσ, ← e, star_mul, star_mul, star_star] at h1
  exact h1

/-- **The twist is something the part could do itself.** There is one thing `ρ` inside the part, its own echo, that can be
undone, and the twist is to do `ρ`, then the way, then undo `ρ`. A finite part carries its own arrow. -/
theorem twist_is_inside [FiniteDimensional ℂ A] : ∃ ρ : Aˣ, star (ρ : A) = ρ ∧
    ∀ a b, W (a * b) = W (b * (ρ * a * ↑ρ⁻¹)) := by
  obtain ⟨n, π, v, inj, -⟩ := part_is_quantum W pos
  let τ : A →ₗ[ℂ] ℂ := (Matrix.traceLinearMap (Fin n) ℂ ℂ).comp π.toAlgHom.toLinearMap
  have τ_apply : ∀ a, τ a = trace (π a) := fun a => rfl
  have cyc : ∀ a b, τ (a * b) = τ (b * a) := fun a b => by
    rw [τ_apply, τ_apply, map_mul, map_mul, Matrix.trace_mul_comm]
  have τpos : ∀ a, a ≠ 0 → 0 < τ (star a * a) := fun a ha => by
    rw [τ_apply, map_mul, map_star, Matrix.star_eq_conjTranspose]
    refine lt_of_le_of_ne (Matrix.posSemidef_conjTranspose_mul_self (π a)).trace_nonneg fun h => ha ?_
    exact inj (by rw [map_zero]; exact Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp h.symm)
  have inj' : Function.Injective (table τ) := (injective_iff_map_eq_zero _).mpr fun a ha =>
    sharp_before τ τpos a fun b => LinearMap.congr_fun ha b
  have size : Module.finrank ℂ A = Module.finrank ℂ (A →ₗ[ℂ] ℂ) := (Subspace.dual_finrank_eq (K := ℂ) (V := A)).symm
  obtain ⟨r, hr⟩ := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank size).mp inj' W
  have hr' : ∀ a, τ (r * a) = W a := fun a => LinearMap.congr_fun hr a
  have self : star r = r := inj' (LinearMap.ext fun a => by
    rw [table_apply, table_apply, hr', ← star_star (star r * a), value_of_echo τ (never_below τ τpos), star_mul, star_star,
      cyc, hr', value_of_echo W (never_below W pos), star_star])
  have left : ∀ x, r * x = 0 → x = 0 := fun x hx => sharp_before W pos x fun b => by
    rw [← hr', ← mul_assoc, hx, zero_mul, map_zero]
  have linj : Function.Injective (LinearMap.mulLeft ℂ r) := (injective_iff_map_eq_zero _).mpr fun x hx => left x hx
  obtain ⟨s, hs⟩ := LinearMap.surjective_of_injective linj 1
  have hs1 : r * s = 1 := hs
  have hs2 : s * r = 1 := by
    have : r * (s * r - 1) = 0 := by rw [mul_sub, ← mul_assoc, hs1, one_mul, mul_one, sub_self]
    exact sub_eq_zero.mp (left _ this)
  refine ⟨⟨r, s, hs1, hs2⟩, self, fun a b => ?_⟩
  calc W (a * b) = τ (b * (r * a)) := by rw [← hr', ← mul_assoc, cyc]
    _ = τ (s * (r * (b * (r * a)))) := by rw [← mul_assoc s r, hs2, one_mul]
    _ = τ (r * (b * (r * a * s))) := by rw [cyc s]; simp only [mul_assoc]
    _ = W (b * (r * a * s)) := hr' _

omit pos [StarRing A] [StarModule ℂ A] [Algebra ℂ A] in
/-- **Whatever does not disturb a part is its mirror image.** Let `f` be something that can be done outside: it makes no
difference whether it is done before or after anything the part does. Then it amounts to something the part does, written on
the other side. -/
theorem undisturbed_is_mirror {f : A → A} (h : ∀ a x, f (a * x) = a * f x) (x : A) : f x = x * f 1 := by
  have := h x 1
  rwa [mul_one] at this

end Part

/-! ## One number, two laws -/

section Clock

/-- **One number, two laws.** A part weighs a way by `p` forward and by `q` back. Let `E` be the logarithm of `p / q`. The
twist stretches the way by `p / q`. Read as difference over sum, that is `tanh (E / 2)`: the Universal Hyperbolic Law. The
other half of the same twist turns the way by `E t` in a time `t`. Read in the same way, that is `i tan (E t / 2)`: the law
with the minus sign, which is the one-number core of the Singularity Inversion Hypothesis. -/
theorem one_number_two_laws {p q : ℝ} (hp : 0 < p) (hq : 0 < q) (t : ℝ) :
    reading (Complex.exp (Real.log (p / q))) = (Real.tanh (Real.log (p / q) / 2) : ℂ) ∧
      reading (Complex.exp (Real.log (p / q) * t * Complex.I)) = (Real.tan (Real.log (p / q) * t / 2) : ℂ) * Complex.I ∧
        Real.tanh (Real.log (p / q) / 2) = (p - q) / (p + q) := by
  refine ⟨?_, ?_, (asymmetry hp hq).symm⟩
  · rw [← reading_of_evidence]; congr 2; push_cast; ring
  · rw [← reading_of_turn]; congr 2; push_cast; ring

variable {n : ℕ}

/-- What a part sees when it lets its own twist run for a time `t`: the way from `j` to `i` turns by the evidence for `i`
against `j`, times `t`. -/
noncomputable def tick (p : Fin n → ℝ) (t : ℝ) (a : Matrix (Fin n) (Fin n) ℂ) : Matrix (Fin n) (Fin n) ℂ :=
  Matrix.of fun i j => Complex.exp (Real.log (p i / p j) * t * Complex.I) * a i j

/-- **A part has a clock.** The turning half of the twist is a clock. Running it for `s` and then for `t` is running it for
`s + t`. It keeps joins and echoes, and it keeps every value the part can read. The twist itself has the same numbers: it
stretches each way by `exp E` where the clock turns it by `E` in every unit of time. -/
theorem part_has_a_clock (p : Fin n → ℝ) (hp : ∀ i, 0 < p i) :
    (∀ s t a, tick p (s + t) a = tick p s (tick p t a)) ∧ (∀ a, tick p 0 a = a) ∧
      (∀ t a b, tick p t (a * b) = tick p t a * tick p t b) ∧ (∀ t a, tick p t aᴴ = (tick p t a)ᴴ) ∧
      (∀ t a, trace (Matrix.diagonal (fun i => (p i : ℂ)) * tick p t a) = trace (Matrix.diagonal (fun i => (p i : ℂ)) * a)) ∧
      ∀ (a : Matrix (Fin n) (Fin n) ℂ) i j, (Matrix.diagonal (fun i => (p i : ℂ)) * a * (Matrix.diagonal fun i => (p i : ℂ))⁻¹) i j
        = Complex.exp (Real.log (p i / p j)) * a i j := by
  have l : ∀ i j, Real.log (p i / p j) = Real.log (p i) - Real.log (p j) := fun i j =>
    Real.log_div (hp i).ne' (hp j).ne'
  refine ⟨fun s t a => ?_, fun a => ?_, fun t a b => ?_, fun t a => ?_, fun t a => ?_, fun a i j => ?_⟩
  · ext i j
    simp only [tick, Matrix.of_apply]
    rw [← mul_assoc, ← Complex.exp_add]
    congr 2
    push_cast; ring
  · ext i j
    simp [tick]
  · ext i j
    simp only [tick, Matrix.mul_apply, Matrix.of_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [mul_mul_mul_comm, ← Complex.exp_add]
    congr 2
    rw [l, l, l]; push_cast; ring
  · ext i j
    simp only [tick, Matrix.conjTranspose_apply, Matrix.of_apply, star_mul', Complex.star_def, ← Complex.exp_conj, map_mul,
      Complex.conj_ofReal, Complex.conj_I]
    congr 2
    rw [l, l]; push_cast; ring
  · simp only [Matrix.trace, Matrix.diag_apply, Matrix.diagonal_mul, tick, Matrix.of_apply]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [div_self (hp i).ne', Real.log_one]; simp
  · have inv : (Matrix.diagonal fun i => (p i : ℂ))⁻¹ = Matrix.diagonal fun i => ((p i)⁻¹ : ℂ) := by
      refine Matrix.inv_eq_left_inv ?_
      rw [Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
      congr 1
      funext i
      exact inv_mul_cancel₀ (by exact_mod_cast (hp i).ne')
    rw [inv, Matrix.mul_diagonal, Matrix.diagonal_mul, ← Complex.ofReal_exp, Real.exp_log (div_pos (hp i) (hp j))]
    push_cast
    ring

/-- **A clock needs something that is known.** The clock of a part stands still exactly if the part is equally sure of
everything, that is, if it knows nothing. -/
theorem clock_stands_iff (p : Fin n → ℝ) (hp : ∀ i, 0 < p i) : (∀ t a, tick p t a = a) ↔ ∀ i j, p i = p j := by
  constructor
  · intro h i j
    by_contra hne
    have l0 : Real.log (p i / p j) ≠ 0 := fun h0 => by
      have := Real.exp_log (div_pos (hp i) (hp j))
      rw [h0, Real.exp_zero, eq_comm, div_eq_one_iff_eq (hp j).ne'] at this
      exact hne this
    have e := congrFun (congrFun (h (Real.pi / Real.log (p i / p j)) (Matrix.single i j 1)) i) j
    simp only [tick, Matrix.of_apply, Matrix.single_apply_same, mul_one] at e
    rw [← Complex.ofReal_mul, mul_div_cancel₀ _ l0, Complex.exp_pi_mul_I] at e
    norm_num at e
  · intro h t a
    ext i j
    simp [tick, h i j, (hp j).ne']

/-- **What a part can hold is bounded by its own clock.** A part weighs things by `p`, and its clock reads `-log p`. Now change
how much it weighs each of them, from `p` to `q`. Its uncertainty grows by no more than the reading of its clock grows. (In smooth space this is
Bekenstein's bound, in the form that Casini gave it in 2008. The reason is once more that something is never less than
nothing.) -/
theorem clock_bounds_the_news (p q : Fin n → ℝ) (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 ≤ q i) (same : ∑ i, q i = ∑ i, p i) :
    ∑ i, Real.negMulLog (q i) - ∑ i, Real.negMulLog (p i) ≤ ∑ i, (q i - p i) * -Real.log (p i) := by
  have each : ∀ i, Real.negMulLog (q i) - Real.negMulLog (p i) - (q i - p i) * -Real.log (p i) ≤ p i - q i := fun i => by
    rcases (hq i).eq_or_lt with h | h
    · rw [← h]; simp [Real.negMulLog]; linarith [hp i]
    · have l := Real.log_le_sub_one_of_pos (div_pos (hp i) h)
      rw [Real.log_div (hp i).ne' h.ne'] at l
      have := mul_le_mul_of_nonneg_left l h.le
      rw [mul_sub (q i) (p i / q i), mul_div_cancel₀ _ h.ne', mul_one] at this
      simp only [Real.negMulLog]; linarith
  have := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => each i
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib, same, sub_self] at this
  linarith

/-- **For a small change the two are equal.** To first order, uncertainty grows exactly as the clock reads. (In smooth space
this is the step that Jacobson's derivation of Einstein's equation starts from.) -/
theorem first_law_of_the_cut (p d : Fin n → ℝ) (hp : ∀ i, 0 < p i) (same : ∑ i, d i = 0) :
    HasDerivAt (fun t : ℝ => ∑ i, Real.negMulLog (p i + t * d i)) (∑ i, d i * -Real.log (p i)) 0 := by
  have each : ∀ i, HasDerivAt (fun t : ℝ => Real.negMulLog (p i + t * d i)) ((-Real.log (p i) - 1) * d i) 0 := fun i => by
    have inner : HasDerivAt (fun t : ℝ => p i + t * d i) (d i) 0 := by
      simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (d i)).const_add (p i)
    have outer := Real.hasDerivAt_negMulLog (x := p i + 0 * d i) (by rw [zero_mul, add_zero]; exact (hp i).ne')
    rw [zero_mul, add_zero] at outer
    exact HasDerivAt.comp (0 : ℝ) (by rw [zero_mul, add_zero]; exact outer) inner
  have sum := HasDerivAt.fun_sum fun i (_ : i ∈ Finset.univ) => each i
  convert! sum using 1
  rw [show ∑ i, (-Real.log (p i) - 1) * d i = ∑ i, d i * -Real.log (p i) - ∑ i, d i by
    rw [← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring, same, sub_zero]

/-- **The two clocks cancel.** A whole `ψ` is cut in two. What one side can tell is weighed by `ψ ψᴴ`, what the other can tell
by `ψᴴ ψ`. Both have a twist. Twist both sides at once, each with its own table, and nothing in the whole has changed. So the
whole has no arrow and no clock, and a cut gives it two that run against each other. -/
theorem two_clocks_cancel (ψ a x : Matrix (Fin n) (Fin n) ℂ) (h : ψ.det ≠ 0) :
    trace (ψᴴ * a * ψ) = trace (ψ * ψᴴ * a) ∧
      trace (ψᴴ * (ψ * ψᴴ * a * (ψ * ψᴴ)⁻¹) * ψ * (ψᴴ * ψ * x * (ψᴴ * ψ)⁻¹)) = trace (ψᴴ * a * ψ * x) := by
  have u : IsUnit ψ.det := isUnit_iff_ne_zero.mpr h
  have u' : IsUnit ψᴴ.det := by rw [Matrix.det_conjTranspose]; exact u.star
  refine ⟨?_, ?_⟩
  · rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc]
  · have e1 : (ψ * ψᴴ)⁻¹ * ψ = ψᴴ⁻¹ := by
      rw [Matrix.mul_inv_rev, Matrix.mul_assoc, Matrix.nonsing_inv_mul _ u, Matrix.mul_one]
    have e2 : (ψᴴ * ψ)⁻¹ = ψ⁻¹ * ψᴴ⁻¹ := Matrix.mul_inv_rev _ _
    have e3 : ψᴴ * (ψ * ψᴴ * a * (ψ * ψᴴ)⁻¹) * ψ * (ψᴴ * ψ * x * (ψᴴ * ψ)⁻¹)
        = (ψᴴ * ψ) * (ψᴴ * a * ((ψ * ψᴴ)⁻¹ * ψ) * ψᴴ * ψ * x * (ψᴴ * ψ)⁻¹) := by simp only [Matrix.mul_assoc]
    rw [e3, Matrix.trace_mul_comm, Matrix.mul_assoc _ (ψᴴ * ψ)⁻¹, Matrix.nonsing_inv_mul _ (by
      rw [Matrix.det_mul]; exact u'.mul u), Matrix.mul_one, e1, Matrix.mul_assoc (ψᴴ * a), Matrix.nonsing_inv_mul _ u',
      Matrix.mul_one]

end Clock

end InsideKernel.Reconstruction
