import FromInside.AnyShape

/-!
# How a web grows by one meeting

A web is a list of meetings, each of two records. Here is the one step by which every web can be grown. A new record comes in, meets one record once, and goes. Let the two change places by a little (`half`). If before that two looks, a first one and a last one, left nothing hidden but plain numbers, and if no chance fitted them to a third look in between, then it is so afterwards as well, with the new record in it (`grows`).

No number of places, no tick and no shape come in here.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator Pointwise

namespace InsideKernel.OneMore

open MyLine Almost Meetings Larger

/-- Nothing but a number: it tells nothing about anybody. -/
def Plain {n : Type*} [DecidableEq n] (x : Matrix n n ℂ) : Prop := ∃ c : ℂ, x = c • (1 : Matrix n n ℂ)

/-! ## A little of everything -/

section Little

variable {D W : Type*} [AddCommGroup D] [Module ℂ D] [AddCommGroup W] [Module ℂ W]

/-- A single number says whether anything is lost. -/
theorem a_number_says {d : ℕ} (b : Module.Basis (Fin d) ℂ D) (F : D →ₗ[ℂ] W) : (∀ v, F v = 0 → v = 0) ↔ ∃ ψ : Fin d → W →ₗ[ℂ] ℂ, (of fun i j => ψ i (F (b j))).det ≠ 0 := by
  constructor
  · intro h
    obtain ⟨g, hg⟩ := F.exists_leftInverse_of_injective (LinearMap.ker_eq_bot'.mpr h)
    refine ⟨fun i => b.coord i ∘ₗ g, ?_⟩
    have : (of fun i j => (b.coord i ∘ₗ g) (F (b j)) : Matrix (Fin d) (Fin d) ℂ) = 1 := by
      ext i j
      have e : g (F (b j)) = b j := LinearMap.congr_fun hg (b j)
      rw [of_apply, LinearMap.comp_apply, e, Module.Basis.coord_apply, Module.Basis.repr_self, Finsupp.single_apply, Matrix.one_apply]
      exact if_congr eq_comm rfl rfl
    rw [this, det_one]; exact one_ne_zero
  · rintro ⟨ψ, h⟩ v hv
    have e : (of fun i j => ψ i (F (b j))) *ᵥ (b.repr v) = 0 := by
      ext i
      change ∑ j, ψ i (F (b j)) * b.repr v j = 0
      have := congrArg (fun v => ψ i (F v)) (b.sum_repr v)
      simp only [map_sum, map_smul, smul_eq_mul, hv, map_zero] at this
      rw [← this]; exact Finset.sum_congr rfl fun j _ => mul_comm _ _
    have := Matrix.eq_zero_of_mulVec_eq_zero h e
    exact b.repr.map_eq_zero_iff.mp (Finsupp.ext fun j => congrFun this j)

/-- If nothing is lost that would not be found again at the first small step, then a small step loses nothing. -/
theorem a_little [FiniteDimensional ℂ D] (A0 A1 A2 : D →ₗ[ℂ] W) (h : ∀ v w, A0 v = 0 → A1 v + A0 w = 0 → v = 0) : ∃ t : ℝ, ∀ v, A0 v + (t : ℂ) • A1 v + ((t : ℂ) * t) • A2 v = 0 → v = 0 := by
  obtain ⟨C, hC⟩ := Submodule.exists_isCompl (LinearMap.ker A0)
  let f := (LinearMap.ker A0).subtype ∘ₗ LinearMap.fst ℂ (LinearMap.ker A0) C
  let s := C.subtype ∘ₗ LinearMap.snd ℂ (LinearMap.ker A0) C
  let B : ℝ → (LinearMap.ker A0 × C) →ₗ[ℂ] W := fun t => (A1 ∘ₗ f + A0 ∘ₗ s) + ((t : ℂ) • (A2 ∘ₗ f + A1 ∘ₗ s) + ((t : ℂ) * t) • (A2 ∘ₗ s))
  have B0 : ∀ v, B 0 v = 0 → v = 0 := by
    rintro ⟨k, c⟩ hv
    have e : A1 k + A0 c = 0 := by simpa [B, f, s] using hv
    have k0 : (k : D) = 0 := h k c k.2 e
    have c0 : A0 c = 0 := by rwa [k0, map_zero, zero_add] at e
    have : (c : D) = 0 := (Submodule.disjoint_def.mp hC.disjoint) c c0 c.2
    exact Prod.ext (Subtype.ext k0) (Subtype.ext this)
  let b := Module.finBasis ℂ (LinearMap.ker A0 × C)
  obtain ⟨ψ, hψ⟩ := (a_number_says b (B 0)).mp B0
  have cont : Continuous fun t : ℝ => (of fun i j => ψ i (B t (b j))).det := by
    refine Continuous.matrix_det (continuous_pi fun i => continuous_pi fun j => ?_)
    change Continuous fun t : ℝ => ψ i (B t (b j))
    simp only [B, LinearMap.add_apply, LinearMap.smul_apply, map_add, map_smul, smul_eq_mul]
    fun_prop
  have near : ∀ᶠ t in 𝓝[≠] (0 : ℝ), (of fun i j => ψ i (B t (b j))).det ≠ 0 := (cont.continuousAt.eventually_ne hψ).filter_mono nhdsWithin_le_nhds
  obtain ⟨t, ht, t0⟩ := (near.and (eventually_mem_nhdsWithin)).exists
  have t0' : (t : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr t0
  refine ⟨t, fun v hv => ?_⟩
  obtain ⟨k, hk, c, hc, rfl⟩ := Submodule.mem_sup.mp (hC.sup_eq_top ▸ Submodule.mem_top : v ∈ LinearMap.ker A0 ⊔ C)
  have hk0 : A0 k = 0 := hk
  have z := (a_number_says b (B t)).mpr ⟨ψ, ht⟩ (⟨k, hk⟩, (t : ℂ)⁻¹ • ⟨c, hc⟩) (by
    have e : B t (⟨k, hk⟩, (t : ℂ)⁻¹ • ⟨c, hc⟩) = (t : ℂ)⁻¹ • (A0 (k + c) + (t : ℂ) • A1 (k + c) + ((t : ℂ) * t) • A2 (k + c)) := by
      have i1 : (t : ℂ)⁻¹ * t = 1 := inv_mul_cancel₀ t0'
      have i2 : (t : ℂ) * (t : ℂ)⁻¹ = 1 := mul_inv_cancel₀ t0'
      simp only [B, f, s, LinearMap.add_apply, LinearMap.smul_apply, LinearMap.comp_apply, LinearMap.fst_apply, LinearMap.snd_apply, Submodule.subtype_apply, Submodule.coe_smul, map_add, map_smul, hk0, smul_add, smul_smul, zero_add]
      rw [← mul_assoc, i1, i2, one_mul, mul_assoc, i2, mul_one, one_smul]; simp only [one_smul]; abel
    rw [e, hv, smul_zero])
  have h1 : k = 0 := congrArg Subtype.val (Prod.ext_iff.mp z).1
  have h2 : (t : ℂ)⁻¹ • c = 0 := congrArg Subtype.val (Prod.ext_iff.mp z).2
  rw [h1, (smul_eq_zero.mp h2).resolve_left (inv_ne_zero t0'), add_zero]

end Little

/-! ## Changing places by half -/

section Half

variable {J κ : Type*} [Fintype J] [DecidableEq J] [Fintype κ] [DecidableEq κ]

theorem pass_pass : ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) * (pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) = 1 := by
  ext p q
  change (of (fun p q : κ × κ => if q = p.swap then (1 : ℂ) else 0) * of fun p q : κ × κ => if q = p.swap then (1 : ℂ) else 0) p q = _
  rw [Matrix.mul_apply, Finset.sum_eq_single p.swap (fun e _ he => by simp [he]) (by simp)]
  simp [Matrix.one_apply, eq_comm]

theorem star_pass : star ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) = (pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) := by
  have h := Unitary.star_mul_self_of_mem (pass (κ := κ)).2
  calc _ = star ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) * (pass (κ := κ) * pass (κ := κ)) := by rw [pass_pass, mul_one]
    _ = _ := by rw [← mul_assoc, h, one_mul]

/-- How much is left when a little is given. -/
noncomputable def rest (t : ℝ) : ℂ := ((√(1 + t * t))⁻¹ : ℝ)

theorem rest_rest (t : ℝ) : rest t * rest t * (1 + t * t) = 1 := by
  have h : (0 : ℝ) < 1 + t * t := by nlinarith [mul_self_nonneg t]
  have : (√(1 + t * t))⁻¹ * (√(1 + t * t))⁻¹ * (1 + t * t) = 1 := by
    rw [← mul_inv, Real.mul_self_sqrt h.le, inv_mul_cancel₀ h.ne']
  rw [rest]; exact_mod_cast this

theorem star_rest (t : ℝ) : star (rest t) = rest t := Complex.conj_ofReal _

/-- The two change places by a part: a little if `t` is small, all the way if `t` is large. -/
noncomputable def half (t : ℝ) : unitary (Matrix (κ × κ) (κ × κ) ℂ) := ⟨rest t • (1 + ((t : ℂ) * Complex.I) • ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)), by
  have s : star (rest t • (1 + ((t : ℂ) * Complex.I) • ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ))) = rest t • (1 - ((t : ℂ) * Complex.I) • ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)) := by
    have : star ((t : ℂ) * Complex.I) = -((t : ℂ) * Complex.I) := by simp [star_mul', Complex.conj_ofReal]
    rw [star_smul, star_rest, star_add, star_one, star_smul, star_pass, this, neg_smul, ← sub_eq_add_neg]
  have ii : ((t : ℂ) * Complex.I) * ((t : ℂ) * Complex.I) = -(t * t) := by ring_nf; simp
  have r : rest t * rest t + rest t * rest t * (t * t) = 1 := by rw [← rest_rest t]; ring
  rw [Unitary.mem_iff, s]
  constructor
  · rw [smul_mul_smul_comm, sub_mul, one_mul, mul_add, mul_one, smul_mul_smul_comm, pass_pass, ii, neg_smul, show ∀ (x y : Matrix (κ × κ) (κ × κ) ℂ), 1 + x - (x + -y) = 1 + y from fun x y => by abel, smul_add, smul_smul, ← add_smul, r, one_smul]
  · rw [smul_mul_smul_comm, add_mul, one_mul, mul_sub, mul_one, smul_mul_smul_comm, pass_pass, ii, neg_smul, show ∀ (x y : Matrix (κ × κ) (κ × κ) ℂ), 1 - x + (x - -y) = 1 + y from fun x y => by abel, smul_add, smul_smul, ← add_smul, r, one_smul]⟩

theorem half_is (t : ℝ) : ((half t : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) = rest t • (1 + ((t : ℂ) * Complex.I) • ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)) := rfl

theorem roll_star (a b : J) : star (roll (κ := κ) (Equiv.swap a b)) = roll (Equiv.swap a b) := by
  ext f g
  rw [star_apply]
  change star (if f = g ∘ Equiv.swap a b then (1 : ℂ) else 0) = if g = f ∘ Equiv.swap a b then 1 else 0
  rw [apply_ite star, star_one, star_zero]
  refine if_congr ⟨fun h => ?_, fun h => ?_⟩ rfl rfl <;> rw [h] <;> ext i <;> simp

theorem roll_roll (a b : J) : roll (κ := κ) (Equiv.swap a b) * roll (Equiv.swap a b) = 1 := by
  ext f g
  rw [roll_mul]
  change (if g = (f ∘ Equiv.swap a b) ∘ Equiv.swap a b then (1 : ℂ) else 0) = _
  rw [Matrix.one_apply]
  refine if_congr ⟨fun h => ?_, fun h => ?_⟩ rfl rfl
  · rw [h]; ext i; simp
  · rw [← h]; ext i; simp

/-- What it does in the whole room. -/
theorem half_does {i j : J} (ij : i ≠ j) (t : ℝ) (x : Matrix (J → κ) (J → κ) ℂ) :
    meeting i j ij (half t : unitary (Matrix (κ × κ) (κ × κ) ℂ)) * x * meeting i j ij (star ((half t : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)) =
      (rest t * rest t) • (x + (t : ℂ) • (Complex.I • (roll (Equiv.swap i j) * x - x * roll (Equiv.swap i j))) + ((t : ℂ) * t) • (roll (Equiv.swap i j) * x * roll (Equiv.swap i j))) := by
  have e : meeting i j ij (half t : unitary (Matrix (κ × κ) (κ × κ) ℂ)) = rest t • (1 + ((t : ℂ) * Complex.I) • roll (κ := κ) (Equiv.swap i j)) := by
    rw [half_is, map_smul, map_add, map_one, map_smul, meeting_pass]
  have s : star ((t : ℂ) * Complex.I) = -((t : ℂ) * Complex.I) := by simp [star_mul', Complex.conj_ofReal]
  have ii : ((t : ℂ) * Complex.I) * ((t : ℂ) * Complex.I) = -(t * t) := by ring_nf; simp
  rw [map_star, e, star_smul, star_rest, star_add, star_one, star_smul, roll_star, s, smul_mul_assoc, smul_mul_smul_comm]
  congr 1
  set S := roll (κ := κ) (Equiv.swap i j)
  rw [add_mul, one_mul, add_mul, mul_add, mul_add, mul_one, mul_one, smul_mul_assoc, mul_smul_comm, mul_smul_comm, smul_mul_assoc, smul_smul, smul_smul, neg_mul, ii, neg_neg, smul_sub, neg_smul]
  abel

end Half

/-! ## The new record, seen through the old ones -/

section Seen

variable {J κ : Type*} [Fintype J] [DecidableEq J] [Fintype κ] [DecidableEq κ]

theorem left_single (m : Matrix κ κ ℂ) (c p : κ) : m * single c p 1 = ∑ d, m d c • single d p (1 : ℂ) := by
  ext i j
  rw [Matrix.sum_apply, Finset.sum_eq_single i (fun d _ hd => by rw [Matrix.smul_apply, single_apply_of_row_ne hd, smul_zero]) (by simp), Matrix.mul_apply, Finset.sum_eq_single c (fun d _ hd => by rw [single_apply_of_row_ne hd.symm, mul_zero]) (by simp), Matrix.smul_apply, smul_eq_mul]
  congr 1; simp [single_apply]

theorem right_single (m : Matrix κ κ ℂ) (q d : κ) : single q d 1 * m = ∑ c, m d c • single q c (1 : ℂ) := by
  ext i j
  rw [Matrix.sum_apply, Finset.sum_eq_single j (fun c _ hc => by rw [Matrix.smul_apply, single_apply_of_col_ne _ _ hc, smul_zero]) (by simp), Matrix.mul_apply, Finset.sum_eq_single d (fun c _ hc => by rw [single_apply_of_col_ne _ _ hc.symm, zero_mul]) (by simp), Matrix.smul_apply, smul_eq_mul, mul_comm]
  congr 1; simp [single_apply]

theorem all_single : ∑ c : κ, single c c (1 : ℂ) = 1 := by
  ext a b
  rw [Matrix.sum_apply, Finset.sum_eq_single a (fun c _ hc => by rw [single_apply_of_row_ne hc]) (by simp)]
  simp [single_apply, Matrix.one_apply]

theorem site_single (b : J) (p q r s : κ) : site b (single p q 1) * site b (single r s 1) = if q = r then site b (single p s 1) else 0 := by
  rw [site_mul]
  split_ifs with h
  · rw [h, single_mul_single_same, mul_one]
  · rw [single_mul_single_of_ne _ _ _ _ h]; ext f g; simp [site]

/-- What is seen at the others when the record at `b` is turned from `q` to `p`. -/
def seen (b : J) (p q : κ) : Matrix (J → κ) (J → κ) ℂ →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ where
  toFun x := ∑ c, site b (single c p 1) * x * site b (single q c 1)
  map_add' x y := by simp only [mul_add, add_mul, Finset.sum_add_distrib]
  map_smul' r x := by simp only [mul_smul_comm, smul_mul_assoc, Finset.smul_sum, RingHom.id_apply]

theorem seen_is (b : J) (p q : κ) (x : Matrix (J → κ) (J → κ) ℂ) : seen b p q x = ∑ c, site b (single c p 1) * x * site b (single q c 1) := rfl

theorem seen_comm (b : J) (p q : κ) (x : Matrix (J → κ) (J → κ) ℂ) (m : Matrix κ κ ℂ) : site b m * seen b p q x = seen b p q x * site b m := by
  rw [seen_is, Finset.mul_sum, Finset.sum_mul]
  have l : ∀ c, site b m * (site b (single c p 1) * x * site b (single q c 1)) = ∑ d, m d c • (site b (single d p 1) * x * site b (single q c 1)) := fun c => by
    rw [← mul_assoc, ← mul_assoc, site_mul, left_single, site_sum, Finset.sum_mul, Finset.sum_mul]
    exact Finset.sum_congr rfl fun d _ => by rw [site_smul, smul_mul_assoc, smul_mul_assoc]
  have r : ∀ d, site b (single d p 1) * x * site b (single q d 1) * site b m = ∑ c, m d c • (site b (single d p 1) * x * site b (single q c 1)) := fun d => by
    rw [mul_assoc, site_mul, right_single, site_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun c _ => by rw [site_smul, mul_smul_comm]
  rw [Finset.sum_congr rfl fun c _ => l c, Finset.sum_congr rfl fun d _ => r d, Finset.sum_comm]

/-- It tells nothing about the record at `b` any more. -/
theorem seen_on [Nonempty κ] {b : J} {S T : Set J} (h : ∀ j ∈ S, j ≠ b → j ∈ T) (p q : κ) {x : Matrix (J → κ) (J → κ) ℂ} (hx : x ∈ On (κ := κ) S) : seen b p q x ∈ On (κ := κ) T := by
  have hb : b ∈ insert b S := Set.mem_insert b S
  have hx' := on_mono (κ := κ) (Set.subset_insert b S) hx
  have : seen b p q x ∈ On (κ := κ) (insert b S) := by rw [seen_is]; exact sum_mem fun c _ => mul_mem (mul_mem (site_on hb _) hx') (site_on hb _)
  refine on_mono (fun j hj => ?_) (leave_out (i := b) this (seen_comm b p q x))
  exact (Set.mem_insert_iff.mp hj.1).elim (fun e => absurd e hj.2) fun e => h j e hj.2

theorem seen_through {b : J} (p q : κ) {T : Matrix (J → κ) (J → κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ} (f : ∀ m, T (site b m) = site b m) (x : Matrix (J → κ) (J → κ) ℂ) : seen b p q (T x) = T (seen b p q x) := by
  rw [seen_is, seen_is, map_sum]
  exact Finset.sum_congr rfl fun c _ => by rw [map_mul, map_mul, f, f]

theorem seen_mul_left {a b : J} (ab : a ≠ b) (p q : κ) (m : Matrix κ κ ℂ) (x : Matrix (J → κ) (J → κ) ℂ) : seen b p q (site a m * x) = site a m * seen b p q x := by
  rw [seen_is, seen_is, Finset.mul_sum]
  exact Finset.sum_congr rfl fun c _ => by rw [← mul_assoc, site_comm ab.symm, mul_assoc, mul_assoc, mul_assoc]

theorem seen_mul_right {a b : J} (ab : a ≠ b) (p q : κ) (m : Matrix κ κ ℂ) (x : Matrix (J → κ) (J → κ) ℂ) : seen b p q (x * site a m) = seen b p q x * site a m := by
  rw [seen_is, seen_is, Finset.sum_mul]
  exact Finset.sum_congr rfl fun c _ => by rw [mul_assoc, mul_assoc, site_comm ab, ← mul_assoc, ← mul_assoc]

theorem seen_one (b : J) (p q : κ) : seen b p q (1 : Matrix (J → κ) (J → κ) ℂ) = if p = q then 1 else 0 := by
  rw [seen_is]
  simp only [mul_one, site_single]
  split_ifs
  · rw [← site_sum, all_single, site_one]
  · simp

theorem seen_elsewhere {a b : J} (ab : a ≠ b) (p q : κ) (m : Matrix κ κ ℂ) : seen b p q (site a m) = if p = q then site a m else 0 := by
  rw [← mul_one (site a m), seen_mul_left ab, seen_one]; split_ifs <;> simp

/-- If the others see only numbers, it was about the record at `b` and nothing else. -/
theorem only_about_it {b : J} {x : Matrix (J → κ) (J → κ) ℂ} (h : ∀ p q, Plain (seen b p q x)) : ∃ m, x = site b m := by
  choose c hc using h
  refine ⟨of fun p q => c p q, ?_⟩
  have e : ∀ p q, site b (single p p 1) * x * site b (single q q 1) = c p q • site b (single p q 1) := fun p q => by
    have := congrArg (· * site b (single p q 1)) (hc p q)
    simp only [smul_mul_assoc, one_mul] at this
    rw [← this, seen_is, Finset.sum_mul, Finset.sum_eq_single p (fun d _ hd => by rw [mul_assoc, site_single, ite_eq_right hd, mul_zero]) (by simp), mul_assoc _ _ (site b (single p q 1)), site_single, ite_eq_left rfl]
  calc x = (∑ p, site b (single p p 1)) * x * ∑ q, site b (single q q 1) := by rw [← site_sum, all_single, site_one, one_mul, mul_one]
    _ = ∑ p, ∑ q, c p q • site b (single p q 1) := by rw [Finset.sum_mul, Finset.sum_mul]; exact Finset.sum_congr rfl fun p _ => by rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun q _ => e p q
    _ = _ := by
      rw [matrix_eq_sum_single (of fun p q => c p q), site_sum]
      refine Finset.sum_congr rfl fun p _ => ?_
      rw [site_sum]
      refine Finset.sum_congr rfl fun q _ => ?_
      rw [← site_smul, smul_single, smul_eq_mul, mul_one]; rfl

/-- Everything is made of what the others see and of the record at `b` itself. -/
theorem put_together (b : J) (x : Matrix (J → κ) (J → κ) ℂ) : x = ∑ p, ∑ q, seen b p q x * site b (single p q 1) := by
  have e : ∀ p q, seen b p q x * site b (single p q 1) = site b (single p p 1) * x * site b (single q q 1) := fun p q => by
    rw [seen_is, Finset.sum_mul, Finset.sum_eq_single p (fun d _ hd => by rw [mul_assoc, site_single, ite_eq_right hd, mul_zero]) (by simp), mul_assoc _ _ (site b (single p q 1)), site_single, ite_eq_left rfl]
  calc x = (∑ p, site b (single p p 1)) * x * ∑ q, site b (single q q 1) := by rw [← site_sum, all_single, site_one, one_mul, mul_one]
    _ = _ := by rw [Finset.sum_mul, Finset.sum_mul]; exact Finset.sum_congr rfl fun p _ => by rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun q _ => (e p q).symm

theorem both_single {i j : J} (ij : i ≠ j) (p q : κ × κ) : meeting i j ij (single p q 1) = site i (single p.1 q.1 1) * site j (single p.2 q.2 1) := by
  ext f g
  have e : ∀ l, l ≠ j → Function.update g j (f j) l = g l := fun l hl => Function.update_of_ne hl _ _
  rw [Matrix.mul_apply, Finset.sum_eq_single (Function.update g j (f j)) ?_ (by simp)]
  · change (if ∀ l, l ≠ i → l ≠ j → f l = g l then single p q (1 : ℂ) (f i, f j) (g i, g j) else 0) = _
    have h1 : (∀ l, l ≠ i → f l = Function.update g j (f j) l) ↔ ∀ l, l ≠ i → l ≠ j → f l = g l := forall₂_congr fun l _ => by
      by_cases lj : l = j
      · subst lj; simp
      · rw [e l lj]; simp [lj]
    simp only [site, of_apply, h1, ite_eq_left e, e i ij, Function.update_self, single_apply, Prod.ext_iff]
    split_ifs <;> simp_all
  · intro h _ hh
    simp only [site, of_apply]
    by_cases h1 : ∀ l, l ≠ i → f l = h l
    · by_cases h2 : ∀ l, l ≠ j → h l = g l
      · refine absurd (funext fun l => ?_) hh
        by_cases lj : l = j
        · subst lj; rw [Function.update_self, h1 l ij.symm]
        · rw [e l lj, h2 l lj]
      · rw [ite_eq_right h2, mul_zero]
    · rw [ite_eq_right h1, zero_mul]

/-- To change places is to hand over every value. -/
theorem roll_is {a b : J} (ab : a ≠ b) : roll (κ := κ) (Equiv.swap a b) = ∑ r, ∑ s, site a (single r s 1) * site b (single s r 1) := by
  rw [← meeting_pass a b ab, ← Fintype.sum_prod_type' fun r s => site a (single r s 1) * site b (single s r 1)]
  have : ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) = ∑ x : κ × κ, single x x.swap 1 := by
    ext p q
    change (if q = p.swap then (1 : ℂ) else 0) = _
    rw [Matrix.sum_apply, Finset.sum_eq_single p (fun x _ hx => by rw [single_apply_of_row_ne hx]) (by simp)]
    simp [single_apply, eq_comm]
  rw [this, map_sum]
  exact Finset.sum_congr rfl fun x _ => both_single ab x x.swap

theorem roll_moves (a b : J) (m : Matrix κ κ ℂ) : roll (Equiv.swap a b) * site a m = site b m * roll (Equiv.swap a b) := by
  have := roll_site (Equiv.swap a b) a m
  rw [roll_star, Equiv.swap_apply_left] at this
  rw [← this, mul_assoc, roll_roll, mul_one]

theorem roll_moves' (a b : J) (m : Matrix κ κ ℂ) : roll (Equiv.swap a b) * site b m = site a m * roll (Equiv.swap a b) := by
  rw [Equiv.swap_comm]; exact roll_moves b a m

theorem seen_roll {a b : J} (ab : a ≠ b) (p q : κ) : seen b p q (roll (κ := κ) (Equiv.swap a b)) = site a (single q p 1) := by
  have h : ∀ c, site b (single c p 1) * roll (κ := κ) (Equiv.swap a b) * site b (single q c 1) = site a (single q c 1) * site b (single c p 1) * roll (Equiv.swap a b) := fun c => by
    rw [mul_assoc, roll_moves', ← mul_assoc, site_comm ab.symm]
  rw [seen_is, Finset.sum_congr rfl fun c _ => h c, ← Finset.sum_mul]
  have k : ∑ c, site a (single q c 1) * site b (single c p 1) = site a (single q p 1) * roll (κ := κ) (Equiv.swap a b) := by
    rw [roll_is ab, Finset.mul_sum]
    refine ((Finset.sum_eq_single p (fun r _ hr => ?_) (by simp)).trans ?_).symm
    · rw [Finset.mul_sum]; exact Finset.sum_eq_zero fun c _ => by rw [← mul_assoc, site_single, ite_eq_right hr.symm, zero_mul]
    · rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun c _ => by rw [← mul_assoc, site_single, ite_eq_left rfl]
  rw [k, mul_assoc, roll_roll, mul_one]

/-- **What a little change of places hands over.** -/
theorem handed_over {a b : J} (ab : a ≠ b) (p q : κ) (m : Matrix κ κ ℂ) : seen b p q (roll (Equiv.swap a b) * site b m - site b m * roll (Equiv.swap a b)) = site a (m * single q p 1 - single q p 1 * m) := by
  rw [map_sub, roll_moves', seen_mul_left ab, seen_roll ab, ← roll_moves, seen_mul_right ab, seen_roll ab, site_mul, site_mul]
  ext f g; simp only [site, of_apply, Matrix.sub_apply]; split_ifs <;> simp

theorem site_inj [Nonempty κ] {a : J} {m m' : Matrix κ κ ℂ} (h : site a m = site a m') : m = m' := by
  obtain ⟨z⟩ := ‹Nonempty κ›
  ext p q
  have := congrFun (congrFun h (Function.update (fun _ => z) a p)) (Function.update (fun _ => z) a q)
  have e : ∀ j, j ≠ a → Function.update (fun _ => z) a p j = Function.update (fun _ => z) a q j := fun j hj => by rw [Function.update_of_ne hj, Function.update_of_ne hj]
  simpa only [site, of_apply, ite_eq_left e, Function.update_self] using this

theorem plain_site [Nonempty κ] {a : J} {m : Matrix κ κ ℂ} (h : Plain (site a m)) : Plain m := by
  obtain ⟨c, hc⟩ := h
  exact ⟨c, site_inj (a := a) (by rw [hc, site_smul, site_one])⟩

/-- What is a plain number and has no trace is nothing. -/
theorem plain_zero {n : Type*} [Fintype n] [DecidableEq n] [Nonempty n] {x : Matrix n n ℂ} (h : Plain x) (t : trace x = 0) : x = 0 := by
  obtain ⟨c, rfl⟩ := h
  rw [trace_smul, trace_one, smul_eq_mul] at t
  rw [(mul_eq_zero.mp t).resolve_right (Nat.cast_ne_zero.mpr Fintype.card_ne_zero), zero_smul]

theorem alone [Nonempty κ] {m : Matrix κ κ ℂ} (h : ∀ p q, Plain (m * single q p 1 - single q p 1 * m)) : Plain m := by
  have z : ∀ p q, m * single q p 1 = single q p 1 * m := fun p q => sub_eq_zero.mp (plain_zero (h p q) (by rw [trace_sub, trace_mul_comm, sub_self]))
  have : m ∈ Subalgebra.center ℂ (Matrix κ κ ℂ) := Subalgebra.mem_center_iff.mpr fun x => by
    rw [matrix_eq_sum_single x, Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun q _ => ?_
    rw [show single p q (x p q) = x p q • single p q (1 : ℂ) by rw [smul_single, smul_eq_mul, mul_one], mul_smul_comm, smul_mul_assoc, z]
  obtain ⟨c, hc⟩ := (Algebra.IsCentral.mem_center_iff ℂ).mp this
  exact ⟨c, by rw [hc, Algebra.algebraMap_eq_smul_one]⟩

end Seen

/-! ## One meeting more -/

section Grows

variable {J κ : Type*} [Fintype J] [DecidableEq J] [Fintype κ] [DecidableEq κ] [Nonempty κ]

/-- **A web grows by one meeting.** Take a first look, a last look, and a third one in between. Say that three things fit together if what is hidden from the first look, what is hidden from the last one, and something at the third add up to nothing. Let only plain numbers fit together in this way (`G1`), also with the third look at the place `a` at the moment when `a` is to meet the newcomer `b` (`G2`). Now let `b` meet `a`, once, and let the two change places by a small part. Then still only plain numbers fit together, and `b` is in it. -/
theorem grows {a b : J} (ab : a ≠ b) {R : Set J} {s t : J} (T1 T2 : Matrix (J → κ) (J → κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ) (f1 : ∀ m, T1 (site b m) = site b m) (f2 : ∀ m, T2 (site b m) = site b m)
    (E1 E2 : Matrix κ κ ℂ →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ) (h1 : ∀ p q m, seen b p q (E1 m) = if p = q then E1 m else 0) (h2 : ∀ p q m, seen b p q (E2 m) = if p = q then E2 m else 0) (n1 : Plain (E1 1)) (n2 : Plain (E2 1))
    (G1 : ∀ x ∈ On (κ := κ) (R \ {s}), ∀ y ∈ On (κ := κ) (R \ {t}), ∀ m, T2 (T1 x + E1 m) + (y + E2 m) = 0 → Plain x ∧ Plain m)
    (G2 : ∀ x ∈ On (κ := κ) (R \ {s}), ∀ y ∈ On (κ := κ) (R \ {t}), ∀ m, T2 (T1 x) + y + T2 (site a m) = 0 → Plain x ∧ Plain m) :
    ∃ r : ℝ, ∀ x ∈ On (κ := κ) (insert b R \ {s}), ∀ y ∈ On (κ := κ) (insert b R \ {t}), ∀ m,
      T2 ((rest r * rest r) • ((T1 x + E1 m) + (r : ℂ) • (Complex.I • (roll (Equiv.swap a b) * (T1 x + E1 m) - (T1 x + E1 m) * roll (Equiv.swap a b))) + ((r : ℂ) * r) • (roll (Equiv.swap a b) * (T1 x + E1 m) * roll (Equiv.swap a b)))) + (y + E2 m) = 0 → Plain x ∧ Plain m := by
  set S := roll (κ := κ) (Equiv.swap a b) with hS
  have SS : S * S = 1 := roll_roll a b
  let X := On (κ := κ) (insert b R \ {s})
  let Y := On (κ := κ) (insert b R \ {t})
  let V := Matrix (J → κ) (J → κ) ℂ × Matrix (J → κ) (J → κ) ℂ × Matrix κ κ ℂ
  let D : Submodule ℂ V := (Subalgebra.toSubmodule X.toSubalgebra ⊓ LinearMap.ker (traceLinearMap (J → κ) ℂ ℂ)).prod ((Subalgebra.toSubmodule Y.toSubalgebra).prod (LinearMap.ker (traceLinearMap κ ℂ ℂ)))
  let t1 : Matrix (J → κ) (J → κ) ℂ →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ := T1.toAlgHom.toLinearMap
  let t2 : Matrix (J → κ) (J → κ) ℂ →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ := T2.toAlgHom.toLinearMap
  let m3 : V →ₗ[ℂ] Matrix κ κ ℂ := LinearMap.snd ℂ _ _ ∘ₗ LinearMap.snd ℂ _ _
  let Z : V →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ := t1 ∘ₗ LinearMap.fst ℂ _ _ + E1 ∘ₗ m3
  let O : V →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ := LinearMap.fst ℂ _ _ ∘ₗ LinearMap.snd ℂ _ _ + E2 ∘ₗ m3
  let A0 := t2 ∘ₗ Z + O
  let A1 := Complex.I • (t2 ∘ₗ (LinearMap.mulLeft ℂ S - LinearMap.mulRight ℂ S) ∘ₗ Z)
  let A2 := t2 ∘ₗ (LinearMap.mulRight ℂ S ∘ₗ LinearMap.mulLeft ℂ S) ∘ₗ Z + O
  have a0 : ∀ x y m, A0 (x, y, m) = T2 (T1 x + E1 m) + (y + E2 m) := fun _ _ _ => rfl
  have a1 : ∀ x y m, A1 (x, y, m) = Complex.I • T2 (S * (T1 x + E1 m) - (T1 x + E1 m) * S) := fun _ _ _ => rfl
  have a2 : ∀ x y m, A2 (x, y, m) = T2 (S * (T1 x + E1 m) * S) + (y + E2 m) := fun _ _ _ => rfl
  have inX : ∀ p q, ∀ x ∈ X, seen b p q x ∈ On (κ := κ) (R \ {s}) := fun p q x hx => seen_on (S := insert b R \ {s}) (T := R \ {s}) (fun j hj jb => ⟨(Set.mem_insert_iff.mp hj.1).resolve_left jb, hj.2⟩) p q hx
  have inY : ∀ p q, ∀ y ∈ Y, seen b p q y ∈ On (κ := κ) (R \ {t}) := fun p q y hy => seen_on (S := insert b R \ {t}) (T := R \ {t}) (fun j hj jb => ⟨(Set.mem_insert_iff.mp hj.1).resolve_left jb, hj.2⟩) p q hy
  have see : ∀ p q x y m, seen b p q (T2 (T1 x + E1 m) + (y + E2 m)) = T2 (T1 (seen b p q x) + E1 (if p = q then m else 0)) + (seen b p q y + E2 (if p = q then m else 0)) := fun p q x y m => by
    rw [map_add (seen b p q) (T2 _), seen_through p q f2, map_add (seen b p q) (T1 x), seen_through p q f1, h1, map_add (seen b p q) y, h2]; split_ifs <;> simp
  obtain ⟨z⟩ := ‹Nonempty κ›
  -- nothing is lost that the first small step does not find again
  have key : ∀ v w : D, (A0 ∘ₗ D.subtype) v = 0 → (A1 ∘ₗ D.subtype) v + (A0 ∘ₗ D.subtype) w = 0 → v = 0 := by
    rintro ⟨⟨x, y, m⟩, ⟨hx, tx⟩, hy, tm⟩ ⟨⟨x', y', m'⟩, ⟨hx', _tx'⟩, hy', tm'⟩ e0 e1
    replace tx : trace x = 0 := tx
    replace tm : trace m = 0 := tm
    replace tm' : trace m' = 0 := tm'
    replace e0 : T2 (T1 x + E1 m) + (y + E2 m) = 0 := e0
    replace e1 : Complex.I • T2 (S * (T1 x + E1 m) - (T1 x + E1 m) * S) + (T2 (T1 x' + E1 m') + (y' + E2 m')) = 0 := e1
    have g : ∀ p q, Plain (seen b p q x) ∧ Plain (if p = q then m else 0) := fun p q => G1 _ (inX p q x hx) _ (inY p q y hy) _ (by rw [← see, e0, map_zero])
    have m0 : m = 0 := plain_zero (by simpa using (g z z).2) tm
    obtain ⟨M, rfl⟩ := only_about_it fun p q => (g p q).1
    subst m0
    rw [map_zero, add_zero, f1] at e1
    have e2 : ∀ p q, T2 (T1 (seen b p q x') + E1 (if p = q then m' else 0)) + (seen b p q y' + E2 (if p = q then m' else 0)) + T2 (site a (Complex.I • (M * single q p 1 - single q p 1 * M))) = 0 := fun p q => by
      have := congrArg (seen b p q) e1
      rw [map_add, see, map_smul, seen_through p q f2, hS, handed_over ab, map_zero, add_comm] at this
      rw [site_smul, map_smul]; exact this
    have m0 : m' = 0 := by
      have sum : T2 (T1 (∑ p : κ, seen b p p x') + E1 ((Fintype.card κ : ℂ) • m')) + (∑ p : κ, seen b p p y' + E2 ((Fintype.card κ : ℂ) • m')) = 0 := by
        have := Finset.sum_congr (rfl : (Finset.univ : Finset κ) = _) fun p _ => e2 p p
        simp only [ite_true, Finset.sum_add_distrib, Finset.sum_const_zero] at this
        have c : ∑ p : κ, T2 (site a (Complex.I • (M * single p p 1 - single p p 1 * M))) = 0 := by
          rw [← map_sum, ← site_sum, ← Finset.smul_sum, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, all_single, mul_one, one_mul, sub_self, smul_zero]
          have : site a (0 : Matrix κ κ ℂ) = (0 : Matrix (J → κ) (J → κ) ℂ) := by simpa using site_smul (κ := κ) a 0 0
          rw [this, map_zero]
        rw [c, add_zero] at this
        rw [← this]
        simp only [Finset.sum_const, Finset.card_univ, map_smul, map_sum, map_add, Finset.sum_add_distrib, ← Nat.cast_smul_eq_nsmul ℂ]
      have := (G1 _ (sum_mem fun p _ => inX p p x' hx') _ (sum_mem fun p _ => inY p p y' hy') _ sum).2
      have := plain_zero this (by rw [trace_smul, tm', smul_zero])
      exact (smul_eq_zero.mp this).resolve_left (Nat.cast_ne_zero.mpr Fintype.card_ne_zero)
    subst m0
    have pM : Plain M := alone fun p q => by
      have := e2 p q
      simp only [ite_self, map_zero, add_zero] at this
      obtain ⟨c, hc⟩ := (G2 _ (inX p q x' hx') _ (inY p q y' hy') _ this).2
      exact ⟨-Complex.I * c, by rw [mul_smul, ← hc, smul_smul, neg_mul, Complex.I_mul_I, neg_neg, one_smul]⟩
    have x0 : site b M = 0 := plain_zero (by obtain ⟨c, rfl⟩ := pM; exact ⟨c, by rw [site_smul, site_one]⟩) tx
    have y0 : y = 0 := by rw [x0, map_zero, map_zero, map_zero, zero_add, add_zero, map_zero, zero_add] at e0; exact e0
    exact Subtype.ext (Prod.ext x0 (Prod.ext y0 rfl))
  obtain ⟨r, hr⟩ := a_little (A0 ∘ₗ D.subtype) (A1 ∘ₗ D.subtype) (A2 ∘ₗ D.subtype) key
  refine ⟨r, fun x hx y hy m e => ?_⟩
  obtain ⟨c1, n1⟩ := n1
  obtain ⟨c2, n2⟩ := n2
  -- the plain part of each is set aside
  obtain ⟨α, hα⟩ : ∃ α : ℂ, trace (x - α • (1 : Matrix (J → κ) (J → κ) ℂ)) = 0 := ⟨trace x / Fintype.card (J → κ), by
    rw [trace_sub, trace_smul, trace_one, smul_eq_mul, div_mul_cancel₀ _ (Nat.cast_ne_zero.mpr Fintype.card_ne_zero), sub_self]⟩
  obtain ⟨μ, hμ⟩ : ∃ μ : ℂ, trace (m - μ • (1 : Matrix κ κ ℂ)) = 0 := ⟨trace m / Fintype.card κ, by
    rw [trace_sub, trace_smul, trace_one, smul_eq_mul, div_mul_cancel₀ _ (Nat.cast_ne_zero.mpr Fintype.card_ne_zero), sub_self]⟩
  set x0 := x - α • (1 : Matrix (J → κ) (J → κ) ℂ) with ex
  set m0 := m - μ • (1 : Matrix κ κ ℂ) with em
  let y0 := y + (α + μ * c1 + μ * c2) • (1 : Matrix (J → κ) (J → κ) ℂ)
  have hx0 : x0 ∈ X := sub_mem hx (SMulMemClass.smul_mem _ (one_mem _))
  have hy0 : y0 ∈ Y := add_mem hy (SMulMemClass.smul_mem _ (one_mem _))
  have rr := rest_rest r
  have z0 : T1 x + E1 m = T1 x0 + E1 m0 + (α + μ * c1) • (1 : Matrix (J → κ) (J → κ) ℂ) := by
    rw [ex, em, map_sub, map_sub, map_smul, map_smul, map_one, n1, add_smul, mul_smul]; abel
  have o0 : y0 + E2 m0 = y + E2 m + (α + μ * c1) • (1 : Matrix (J → κ) (J → κ) ℂ) := by
    change y + (α + μ * c1 + μ * c2) • (1 : Matrix (J → κ) (J → κ) ℂ) + E2 m0 = _
    rw [em, map_sub, map_smul, n2, add_smul _ (μ * c2), mul_smul μ c2]; abel
  have v0 := hr ⟨(x0, y0, m0), ⟨hx0, hα⟩, hy0, hμ⟩ (by
    change (T2 (T1 x0 + E1 m0) + (y0 + E2 m0)) + (r : ℂ) • (Complex.I • T2 (S * (T1 x0 + E1 m0) - (T1 x0 + E1 m0) * S)) + ((r : ℂ) * r) • (T2 (S * (T1 x0 + E1 m0) * S) + (y0 + E2 m0)) = 0
    rw [z0] at e
    rw [o0]
    generalize T1 x0 + E1 m0 = w at e ⊢
    generalize (α + μ * c1) = β at e ⊢
    generalize y + E2 m = o at e ⊢
    have c : S * (w + β • (1 : Matrix (J → κ) (J → κ) ℂ)) - (w + β • (1 : Matrix (J → κ) (J → κ) ℂ)) * S = S * w - w * S := by rw [mul_add, add_mul, mul_smul_comm, smul_mul_assoc, mul_one, one_mul, add_sub_add_right_eq_sub]
    have d : S * (w + β • (1 : Matrix (J → κ) (J → κ) ℂ)) * S = S * w * S + β • (1 : Matrix (J → κ) (J → κ) ℂ) := by rw [mul_add, add_mul, mul_smul_comm, smul_mul_assoc, mul_one, SS]
    rw [c, d] at e
    have ne : rest r * rest r ≠ 0 := fun h => by rw [h, zero_mul] at rr; exact zero_ne_one rr
    refine (smul_eq_zero.mp ?_).resolve_left ne
    rw [← e]
    have back : o = (rest r * rest r * (1 + r * r)) • o := by rw [rr, one_smul]
    conv_rhs => rw [back]
    simp only [map_smul, map_add, map_one]
    module)
  have := congrArg Subtype.val v0
  have e1 : x0 = 0 := congrArg Prod.fst this
  have e2 : m0 = 0 := congrArg (fun v : V => v.2.2) this
  exact ⟨⟨α, sub_eq_zero.mp e1⟩, ⟨μ, sub_eq_zero.mp e2⟩⟩

end Grows

end InsideKernel.OneMore
