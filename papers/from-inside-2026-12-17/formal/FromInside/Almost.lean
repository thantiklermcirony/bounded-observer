import FromInside.MyLine

/-!
# Almost every web hides nothing

Let a web be made of links, one after another, each of which may be anything. Fix where the links are, what I ask at my own place, and how long the note lasts. Let `B` be a ball that my questions never leave, whatever the links. If for one single choice of the links I can ask everything in `B`, then it is so for almost every choice: for all near it (`near_it`), and as near as you like to any choice whatever (`almost_every`). `near_it_all_the_same` and `almost_every_web` say it once more for a ball that is all there is. So what is hidden from me is hidden by an exact likeness, and the smallest change of the links can undo it.

The way: whether all can be asked hangs on a number that is not zero, and that number runs smoothly along a road from one web to any other. Such a number is zero only here and there. This way is well known.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator Pointwise

namespace InsideKernel.Almost

open MyLine selfAdjoint Unitary

variable {n m L : Type*} [Fintype n] [DecidableEq n] [Fintype m] [DecidableEq m] [Fintype L]

/-- One link after another turns what is asked. -/
def turn (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (a b : L → Matrix m m ℂ) (x : Matrix n n ℂ) : Matrix n n ℂ :=
  order.foldl (fun y l => link l (a l) * y * link l (b l)) x

omit [Fintype L] in
theorem turn_cons (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (l : L) (order : List L) (a b : L → Matrix m m ℂ) (x : Matrix n n ℂ) : turn link (l :: order) a b x = turn link order a b (link l (a l) * x * link l (b l)) := rfl

section
omit [Fintype L]

/-- One tick of a web: each link in its turn. -/
def tick (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (u : L → unitary (Matrix m m ℂ)) : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ where
  toFun x := turn link order (fun l => u l) (fun l => star (u l : Matrix m m ℂ)) x
  map_one' := by
    induction order with
    | nil => rfl
    | cons l o ih => rw [turn_cons, mul_one, ← map_mul, Unitary.mul_star_self_of_mem (u l).2, map_one, ih]
  map_mul' x y := by
    induction order generalizing x y with
    | nil => rfl
    | cons l o ih =>
      have e : link l (star (u l : Matrix m m ℂ)) * link l (u l) = 1 := by rw [← map_mul, Unitary.star_mul_self_of_mem (u l).2, map_one]
      rw [turn_cons, turn_cons, turn_cons, ← ih]
      congr 1
      calc _ = link l (u l) * x * 1 * y * link l (star (u l : Matrix m m ℂ)) := by rw [mul_one, mul_assoc (link l (u l)) x y]
        _ = _ := by rw [← e]; simp only [mul_assoc]
  map_zero' := by
    induction order with
    | nil => rfl
    | cons l o ih => rw [turn_cons, mul_zero, zero_mul, ih]
  map_add' x y := by
    induction order generalizing x y with
    | nil => rfl
    | cons l o ih => rw [turn_cons, turn_cons, turn_cons, ← ih, mul_add, add_mul]
  commutes' r := by
    induction order with
    | nil => rfl
    | cons l o ih => rw [turn_cons, ← Algebra.commutes, mul_assoc, ← map_mul, Unitary.mul_star_self_of_mem (u l).2, map_one, mul_one, ih]
  map_star' x := by
    induction order generalizing x with
    | nil => rfl
    | cons l o ih => rw [turn_cons, turn_cons, ← ih, star_mul, star_mul, map_star, star_star, mul_assoc]

/-- Questions one after another. -/
def word {K : Type*} (f : K → Matrix n n ℂ) : FreeMonoid K →* Matrix n n ℂ := FreeMonoid.lift f

/-- What can be asked is what words of questions add up to. -/
theorem asked_is_words {K : Type*} {f : K → Matrix n n ℂ} {S : Set (Matrix n n ℂ)} (e : Set.range f = S ∪ star S) : Subalgebra.toSubmodule (Asked S).toSubalgebra = Submodule.span ℂ (Set.range (word f)) := by
  rw [Asked, StarAlgebra.adjoin_eq_span, ← e, ← FreeMonoid.mrange_lift]; rfl

omit [Fintype n] in
/-- A ball has as many numbers as it needs to name whatever is in it. -/
theorem names [Finite n] (V : Submodule ℂ (Matrix n n ℂ)) : ∃ φ : Matrix n n ℂ →ₗ[ℂ] (Fin (Module.finrank ℂ V) → ℂ), Set.InjOn φ V := by
  obtain ⟨g, hg⟩ := V.subtype.exists_leftInverse_of_injective (Submodule.ker_subtype V)
  refine ⟨(Module.finBasis ℂ V).equivFun.toLinearMap ∘ₗ g, fun x hx y hy h => ?_⟩
  have gx : ∀ z : V, g z = z := fun z => LinearMap.congr_fun hg z
  have := (Module.finBasis ℂ V).equivFun.injective h
  rw [show x = ((⟨x, hx⟩ : V) : Matrix n n ℂ) from rfl, show y = ((⟨y, hy⟩ : V) : Matrix n n ℂ) from rfl, gx, gx] at this
  exact congrArg Subtype.val this

/-- If some words fill the ball, then as many of them as the ball has names do, and a single number says so. -/
theorem a_number_says_so {W : Type*} {V : Submodule ℂ (Matrix n n ℂ)} {φ : Matrix n n ℂ →ₗ[ℂ] (Fin (Module.finrank ℂ V) → ℂ)} (hφ : Set.InjOn φ V) (w : W → Matrix n n ℂ) (all : Submodule.span ℂ (Set.range w) = V) : ∃ p : Fin (Module.finrank ℂ V) → W, (of fun i j => φ (w (p i)) j).det ≠ 0 := by
  obtain ⟨b, hb, sp, li⟩ := exists_linearIndependent ℂ (Set.range w)
  have fin : Finite b := li.setFinite.to_subtype
  have := Fintype.ofFinite b
  have sp' : Submodule.span ℂ (Set.range ((↑) : b → Matrix n n ℂ)) = V := by rw [Subtype.range_coe, sp, all]
  have card : Fintype.card b = Module.finrank ℂ V := by rw [← sp', finrank_span_eq_card li]
  let e : b ≃ Fin (Module.finrank ℂ V) := Fintype.equivFinOfCardEq card
  choose p hp using fun i => hb (e.symm i).2
  refine ⟨p, ?_⟩
  have li2 : LinearIndependent ℂ fun i => φ (w (p i)) := by
    have := (li.map_injOn φ (by rw [sp']; exact hφ)).comp e.symm e.symm.injective
    convert this using 2 with i; exact congrArg φ (hp i)
  exact ((Matrix.isUnit_iff_isUnit_det _).mp (Matrix.linearIndependent_row_iff_isUnit (A := of fun i j => φ (w (p i)) j) |>.mp li2)).ne_zero

theorem and_back {W : Type*} {V : Submodule ℂ (Matrix n n ℂ)} (φ : Matrix n n ℂ →ₗ[ℂ] (Fin (Module.finrank ℂ V) → ℂ)) (w : W → Matrix n n ℂ) (inside : Submodule.span ℂ (Set.range w) ≤ V) (p : Fin (Module.finrank ℂ V) → W) (h : (of fun i j => φ (w (p i)) j).det ≠ 0) : Submodule.span ℂ (Set.range w) = V := by
  have li3 := Matrix.linearIndependent_row_iff_isUnit (A := of fun i j => φ (w (p i)) j) |>.mpr ((Matrix.isUnit_iff_isUnit_det _).mpr (isUnit_iff_ne_zero.mpr h))
  have li : LinearIndependent ℂ fun i => w (p i) := LinearIndependent.of_comp φ li3
  have le : Submodule.span ℂ (Set.range fun i => w (p i)) ≤ Submodule.span ℂ (Set.range w) := Submodule.span_mono (Set.range_comp_subset_range p w)
  have := Submodule.eq_of_le_of_finrank_eq (le.trans inside) (by rw [finrank_span_eq_card li, Fintype.card_fin])
  exact le_antisymm inside (this ▸ le)

end

/-! ## The number runs smoothly from web to web -/

/-- What stands at the two sides of each link. -/
abbrev Sides (m L : Type*) := (L → Matrix m m ℂ) × (L → Matrix m m ℂ)

/-- The two sides of a web. -/
def sides (u : L → unitary (Matrix m m ℂ)) : Sides m L := (fun l => u l, fun l => star (u l : Matrix m m ℂ))

theorem turn_smooth (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (F : Sides m L → Matrix n n ℂ) (hF : Differentiable ℂ F) :
    (Differentiable ℂ fun p => turn link order p.1 p.2 (F p)) ∧ Differentiable ℂ fun p => turn link order p.2 p.1 (F p) := by
  have hl : ∀ l, Differentiable ℂ fun x => link l x := fun l => (LinearMap.toContinuousLinearMap (link l).toAlgHom.toLinearMap).differentiable
  have h1 : ∀ l, Differentiable ℂ fun p : Sides m L => p.1 l := fun l => by fun_prop
  have h2 : ∀ l, Differentiable ℂ fun p : Sides m L => p.2 l := fun l => by fun_prop
  constructor
  · induction order generalizing F with
    | nil => exact hF
    | cons l o ih => exact ih (fun p => link l (p.1 l) * F p * link l (p.2 l)) ((((hl l).comp (h1 l)).mul hF).mul ((hl l).comp (h2 l)))
  · induction order generalizing F with
    | nil => exact hF
    | cons l o ih => exact ih (fun p => link l (p.2 l) * F p * link l (p.1 l)) ((((hl l).comp (h2 l)).mul hF).mul ((hl l).comp (h1 l)))

theorem turns_smooth (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (t : ℕ) (x : Matrix n n ℂ) :
    (Differentiable ℂ fun p : Sides m L => (turn link order p.1 p.2)^[t] x) ∧ Differentiable ℂ fun p : Sides m L => (turn link order p.2 p.1)^[t] x := by
  induction t with
  | zero => exact ⟨differentiable_const x, differentiable_const x⟩
  | succ t ih => simp only [Function.iterate_succ_apply']; exact ⟨(turn_smooth link order _ ih.1).1, (turn_smooth link order _ ih.2).2⟩

theorem word_smooth {K : Type*} {f : K → Sides m L → Matrix n n ℂ} (smooth : ∀ i, Differentiable ℂ (f i)) (v : FreeMonoid K) : Differentiable ℂ fun s => word (fun i => f i s) v := by
  induction v using FreeMonoid.inductionOn' with
  | one => simp only [map_one]; exact differentiable_const 1
  | of_mul i v ih => simp only [map_mul]; exact (smooth i).mul ih

theorem number_smooth {K : Type*} {f : K → Sides m L → Matrix n n ℂ} (smooth : ∀ i, Differentiable ℂ (f i)) {d : ℕ} (φ : Matrix n n ℂ →ₗ[ℂ] (Fin d → ℂ)) (p : Fin d → FreeMonoid K) : Differentiable ℂ fun s => (of fun i j => φ (word (fun i => f i s) (p i)) j).det := by
  have entry : ∀ j, Differentiable ℂ fun x : Matrix n n ℂ => φ x j := fun j => by
    let ψ : Matrix n n ℂ →ₗ[ℂ] ℂ := { toFun := fun x => φ x j, map_add' := fun x y => by rw [map_add]; rfl, map_smul' := fun c x => by rw [map_smul]; rfl }
    exact (LinearMap.toContinuousLinearMap ψ).differentiable
  have prod : ∀ (S : Finset (Fin d)) (g : Fin d → Sides m L → ℂ), (∀ i, Differentiable ℂ (g i)) → Differentiable ℂ fun s => ∏ i ∈ S, g i s := fun S g hg => by
    induction S using Finset.induction_on with
    | empty => simp only [Finset.prod_empty]; exact differentiable_const 1
    | insert a S ha ih => simp only [Finset.prod_insert ha]; exact (hg a).mul ih
  simp only [det_apply, of_apply]
  refine Differentiable.fun_sum fun σ _ => Differentiable.const_smul ?_ _
  exact prod _ _ fun i => (entry i).comp (word_smooth smooth (p (σ i)))

/-- There is a road from standing still to any turning. -/
theorem a_road (W : unitary (Matrix m m ℂ)) : ∃ H : selfAdjoint (Matrix m m ℂ), W = expUnitary H := by
  have inf : (Set.range fun t : Set.Ico (0 : ℝ) (2 * Real.pi) => -(Circle.exp t : ℂ)).Infinite := by
    have : Infinite (Set.Ico (0 : ℝ) (2 * Real.pi)) := (Set.Ico_infinite (by positivity)).to_subtype
    refine Set.infinite_range_of_injective fun s t h => Subtype.ext (Circle.exp_injOn_Ico (a := 0) (b := 2 * Real.pi) (by simp) s.2 t.2 (Circle.ext (neg_injective h)))
  obtain ⟨_, ⟨t, rfl⟩, ht⟩ := inf.exists_notMem_finite (Matrix.finite_spectrum (W : Matrix m m ℂ))
  set z : ℂ := (Circle.exp t : ℂ) with hz
  have zz : z * star z = 1 := by
    have := Complex.mul_conj z; rw [Circle.normSq_coe] at this; simpa using this
  have zz' : star z * z = 1 := by rw [mul_comm]; exact zz
  set c : unitary (Matrix m m ℂ) := expUnitary ((t : ℝ) • (1 : selfAdjoint (Matrix m m ℂ))) with hc
  have cz : (c : Matrix m m ℂ) = z • 1 := by
    have e : Complex.I • (((t : ℝ) • (1 : selfAdjoint (Matrix m m ℂ)) : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ) = algebraMap ℂ (Matrix m m ℂ) ((t : ℝ) * Complex.I) := by
      rw [selfAdjoint.val_smul, selfAdjoint.val_one, Algebra.algebraMap_eq_smul_one, mul_comm ((t : ℝ) : ℂ) Complex.I, mul_smul]; congr 1
    rw [hc, selfAdjoint.expUnitary_coe, e, ← NormedSpace.algebraMap_exp_comm, Algebra.algebraMap_eq_smul_one, hz, Circle.coe_exp, Complex.exp_eq_exp_ℂ]
  have cW : ((star c * W : unitary (Matrix m m ℂ)) : Matrix m m ℂ) = star z • (W : Matrix m m ℂ) := by
    change star (c : Matrix m m ℂ) * (W : Matrix m m ℂ) = _
    rw [cz, star_smul, star_one, smul_mul_assoc, one_mul]
  have far : -1 ∉ spectrum ℂ ((star c * W : unitary (Matrix m m ℂ)) : Matrix m m ℂ) := fun h => ht (by
    rw [cW] at h
    let r : ℂˣ := ⟨z, star z, zz, zz'⟩
    have := (spectrum.smul_mem_smul_iff (r := r)).mpr h
    rw [Units.smul_def, Units.smul_def, smul_smul, smul_eq_mul, mul_neg, mul_one] at this
    change -z ∈ spectrum ℂ ((z * star z) • (W : Matrix m m ℂ)) at this
    rwa [zz, one_smul] at this)
  refine ⟨(t : ℝ) • (1 : selfAdjoint (Matrix m m ℂ)) + argSelfAdjoint (star c * W), ?_⟩
  have com : Commute (((t : ℝ) • (1 : selfAdjoint (Matrix m m ℂ)) : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ) (argSelfAdjoint (star c * W) : Matrix m m ℂ) := by
    rw [selfAdjoint.val_smul, selfAdjoint.val_one]; exact (Commute.one_left _).smul_left _
  rw [com.expUnitary_add, expUnitary_argSelfAdjoint ((norm_sub_one_lt_two_iff (star c * W).2).mpr far), ← hc, ← mul_assoc, Unitary.mul_star_self, one_mul]

section Ball

variable {K : Type*} {f : K → Sides m L → Matrix n n ℂ} {S : (L → unitary (Matrix m m ℂ)) → Set (Matrix n n ℂ)} {B : StarSubalgebra ℂ (Matrix n n ℂ)}

omit [Fintype L] in
/-- My questions fill the ball exactly if one of these numbers is not zero. -/
theorem fills_iff {φ : Matrix n n ℂ →ₗ[ℂ] (Fin (Module.finrank ℂ (Subalgebra.toSubmodule B.toSubalgebra)) → ℂ)} (hφ : Set.InjOn φ (Subalgebra.toSubmodule B.toSubalgebra)) {u : L → unitary (Matrix m m ℂ)}
    (same : Set.range (fun i => f i (sides u)) = S u ∪ star (S u)) (inside : S u ⊆ B) : Asked (S u) = B ↔ ∃ p : Fin (Module.finrank ℂ (Subalgebra.toSubmodule B.toSubalgebra)) → FreeMonoid K, (of fun i j => φ (word (fun i => f i (sides u)) (p i)) j).det ≠ 0 := by
  have sp := asked_is_words same
  have le : Submodule.span ℂ (Set.range (word fun i => f i (sides u))) ≤ Subalgebra.toSubmodule B.toSubalgebra := sp ▸ fun x hx => (StarAlgebra.adjoin_le inside : Asked (S u) ≤ B) hx
  constructor
  · rintro h; exact a_number_says_so hφ _ (by rw [← sp, h])
  · rintro ⟨p, hp⟩
    have := and_back φ _ le p hp
    rw [← sp] at this
    exact SetLike.ext fun x => SetLike.ext_iff.mp this x

/-- **Near it, all the same.** If I can ask everything in the ball in one web, then so I can in every web whose links are nearly the same. -/
theorem near_it (smooth : ∀ i, Differentiable ℂ (f i)) (same : ∀ u, Set.range (fun i => f i (sides u)) = S u ∪ star (S u)) (inside : ∀ u, S u ⊆ B) : IsOpen {u | Asked (S u) = B} := by
  obtain ⟨φ, hφ⟩ := names (Subalgebra.toSubmodule B.toSubalgebra)
  refine isOpen_iff_mem_nhds.mpr fun u hu => ?_
  obtain ⟨p, hp⟩ := (fills_iff hφ (same u) (inside u)).mp hu
  have c : Continuous fun u : L → unitary (Matrix m m ℂ) => sides u := by
    refine Continuous.prodMk (continuous_pi fun l => ?_) (continuous_pi fun l => ?_)
    · exact continuous_subtypeVal.comp (continuous_apply l)
    · exact continuous_star.comp (continuous_subtypeVal.comp (continuous_apply l))
  filter_upwards [((number_smooth smooth φ p).continuous.comp c).continuousAt.eventually_ne hp] with v hv
  exact (fills_iff hφ (same v) (inside v)).mpr ⟨p, hv⟩

/-- **Almost every web.** If for one choice of the links I can ask everything in the ball, then webs in which I can lie as near as you like to every choice of the links. -/
theorem almost_every (smooth : ∀ i, Differentiable ℂ (f i)) (same : ∀ u, Set.range (fun i => f i (sides u)) = S u ∪ star (S u)) (inside : ∀ u, S u ⊆ B) (w : L → unitary (Matrix m m ℂ)) (one : Asked (S w) = B) : Dense {u | Asked (S u) = B} := by
  obtain ⟨φ, hφ⟩ := names (Subalgebra.toSubmodule B.toSubalgebra)
  intro v
  choose H road using fun l => a_road (star (w l) * v l)
  obtain ⟨p, hp⟩ := (fills_iff hφ (same w) (inside w)).mp one
  -- the road, for whole numbers of any kind, and for the real ones a road through webs
  let P : ℂ → Sides m L := fun s => (fun l => (w l : Matrix m m ℂ) * NormedSpace.exp (s • (Complex.I • (H l : Matrix m m ℂ))), fun l => NormedSpace.exp (s • (-(Complex.I • (H l : Matrix m m ℂ)))) * star (w l : Matrix m m ℂ))
  let U : ℝ → L → unitary (Matrix m m ℂ) := fun s l => w l * expUnitary (s • H l)
  have PU : ∀ s : ℝ, P s = sides (U s) := fun s => by
    have a : ∀ l, Complex.I • ((s • H l : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ) = (s : ℂ) • (Complex.I • (H l : Matrix m m ℂ)) := fun l => by
      rw [selfAdjoint.val_smul, smul_comm (s : ℂ) Complex.I]; congr 1
    have b : ∀ l, star ((s : ℂ) • (Complex.I • (H l : Matrix m m ℂ))) = (s : ℂ) • (-(Complex.I • (H l : Matrix m m ℂ))) := fun l => by
      rw [star_smul, star_smul, selfAdjoint.mem_iff.mp (H l).2]; simp
    refine Prod.ext (funext fun l => ?_) (funext fun l => ?_)
    · change _ = (w l : Matrix m m ℂ) * NormedSpace.exp (Complex.I • ((s • H l : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ))
      rw [a]
    · change _ = star ((w l : Matrix m m ℂ) * NormedSpace.exp (Complex.I • ((s • H l : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ)))
      rw [a, star_mul, NormedSpace.star_exp, b]
  have dP : Differentiable ℂ P := by
    have e : ∀ x : Matrix m m ℂ, Differentiable ℂ fun s : ℂ => NormedSpace.exp (s • x) := fun x s => (hasDerivAt_exp_smul_const x s).differentiableAt
    exact (differentiable_pi.mpr fun l => (e _).const_mul _).prodMk (differentiable_pi.mpr fun l => (e _).mul_const _)
  let g : ℂ → ℂ := fun s => (of fun i j => φ (word (fun i => f i (P s)) (p i)) j).det
  have dg : Differentiable ℂ g := (number_smooth smooth φ p).comp dP
  have g0 : g 0 ≠ 0 := by
    have : P 0 = sides w := by
      refine Prod.ext (funext fun l => ?_) (funext fun l => ?_)
      · change (w l : Matrix m m ℂ) * NormedSpace.exp ((0 : ℂ) • _) = _; rw [zero_smul, NormedSpace.exp_zero, mul_one]; rfl
      · change NormedSpace.exp ((0 : ℂ) • _) * star (w l : Matrix m m ℂ) = _; rw [zero_smul, NormedSpace.exp_zero, one_mul]; rfl
    change (of fun i j => φ (word (fun i => f i (P 0)) (p i)) j).det ≠ 0
    rw [this]; exact hp
  have U1 : U 1 = v := funext fun l => by
    change w l * expUnitary ((1 : ℝ) • H l) = v l
    rw [one_smul, ← road, ← mul_assoc, Unitary.mul_star_self, one_mul]
  have cU : Continuous U := continuous_pi fun l => continuous_const.mul (selfAdjoint.continuous_expUnitary.comp (continuous_id.smul continuous_const))
  refine mem_closure_iff_nhds.mpr fun N hN => ?_
  by_contra none
  have z0 : ∀ᶠ s : ℝ in 𝓝 1, g (s : ℂ) = 0 := by
    filter_upwards [cU.continuousAt.preimage_mem_nhds (U1.symm ▸ hN)] with s hs
    by_contra h
    refine none ⟨U s, hs, (fills_iff hφ (same (U s)) (inside (U s))).mpr ⟨p, ?_⟩⟩
    rw [← PU s]; exact h
  have t1 : Filter.Tendsto (fun s : ℝ => (s : ℂ)) (𝓝[≠] 1) (𝓝[≠] 1) :=
    tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ((Complex.continuous_ofReal.tendsto' 1 1 Complex.ofReal_one).mono_left nhdsWithin_le_nhds)
      (eventually_nhdsWithin_of_forall fun s hs h => hs (Complex.ofReal_eq_one.mp h))
  have fr : ∃ᶠ s in 𝓝[≠] (1 : ℂ), g s = 0 := t1.frequently (z0.filter_mono nhdsWithin_le_nhds).frequently
  have an : AnalyticOnNhd ℂ g Set.univ := fun s _ => dg.analyticAt s
  exact g0 (an.eqOn_zero_of_preconnected_of_frequently_eq_zero isPreconnected_univ (Set.mem_univ 1) fr (Set.mem_univ 0))

end Ball

/-! ## For a ball that is all there is -/

/-- A single question or its turning back, at one tick of the note. -/
def ask (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (k : ℕ) (i : Fin (k + 1) × Q × Bool) (s : Sides m L) : Matrix n n ℂ := (turn link order s.1 s.2)^[i.1] (if i.2.2 then star i.2.1.1 else i.2.1.1)

omit [Fintype L] in
theorem ask_range (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (k : ℕ) (u : L → unitary (Matrix m m ℂ)) : Set.range (fun i => ask link order Q k i (sides u)) = Line (tick link order u) Q k ∪ star (Line (tick link order u) Q k) := by
  set t := tick link order u
  have it : ∀ j y, t^[j] (star y) = star (t^[j] y) := fun j => by
    induction j with
    | zero => intro y; rfl
    | succ j ih => intro y; rw [Function.iterate_succ_apply, Function.iterate_succ_apply, map_star, ih]
  ext x
  constructor
  · rintro ⟨⟨j, q, b⟩, rfl⟩
    cases b
    · exact Or.inl ⟨j, Nat.le_of_lt_succ j.2, q, q.2, rfl⟩
    · exact Or.inr ⟨j, Nat.le_of_lt_succ j.2, q, q.2, by change star (t^[j] (star q.1)) = _; rw [it, star_star]⟩
  · rintro (⟨j, hj, q, hq, rfl⟩ | ⟨j, hj, q, hq, e⟩)
    · exact ⟨(⟨j, Nat.lt_succ_of_le hj⟩, ⟨q, hq⟩, false), rfl⟩
    · exact ⟨(⟨j, Nat.lt_succ_of_le hj⟩, ⟨q, hq⟩, true), by change t^[j] (star q) = x; rw [it, ← e, star_star]⟩

theorem ask_smooth (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (k : ℕ) (i : Fin (k + 1) × Q × Bool) : Differentiable ℂ (ask link order Q k i) := (turns_smooth link order _ _).1

/-- **Near it, all the same.** If I can ask everything in one web, then so I can in every web whose links are nearly the same. -/
theorem near_it_all_the_same (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (k : ℕ) : IsOpen {u : L → unitary (Matrix m m ℂ) | Asked (Line (tick link order u) Q k) = ⊤} :=
  near_it (ask_smooth link order Q k) (ask_range link order Q k) fun _ _ _ => trivial

/-- If for one choice of the links I can ask everything, then webs in which I can lie as near as you like to every choice of the links. -/
theorem almost_every_web (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (k : ℕ) (u : L → unitary (Matrix m m ℂ)) (one : Asked (Line (tick link order u) Q k) = ⊤) : Dense {u : L → unitary (Matrix m m ℂ) | Asked (Line (tick link order u) Q k) = ⊤} :=
  almost_every (ask_smooth link order Q k) (ask_range link order Q k) (fun _ _ _ => trivial) u one

end InsideKernel.Almost