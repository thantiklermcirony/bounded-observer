import InsideKernel.Capacity

/-!
# Patterns: one set of rules, many fields

**Two rules are enough.** Let several travellers set out together and finish in one another's places.
Their trips close up into loops, and separate loops multiply. If no combination of such journeys has
a negative chance, for any number of travellers, then rule 3 need not be asked for. It follows.

* `side_trace`: for matrices, the value of such a journey is one trace over all the travellers.
* `SideWeb.bounded_web`: rules 1 and 2, with rule 2 for any number of travellers, give rule 3.
* `two_rules_iff_quantum`: **Theorem 1″.** Those two rules hold exactly for the webs of finite quantum
  records.

**What the rules say elsewhere.**

* `meter_last`: one repeated trip is enough to read the size of a record.
* `never_above_staying`: no trip that can be undone has a value above that of staying put. For points
  on curves this is the Hasse-Weil bound.
* `circle_iff`: for a finite set of roots, "no negative chances" says exactly that every root lies on
  the unit circle. For points on curves over finite fields this is the Riemann hypothesis, which Weil
  proved. The link from counts of points to the roots is Weil's and is not formalised here.
* `two_answers_no_direction`, `three_answers_direction`: a loop between two questions can differ from
  the same loop run backwards only if a question has three answers or more. This is the count behind
  the prediction of a third family of quarks.
-/

namespace InsideKernel.Reconstruction

open scoped ComplexOrder

universe u v

/-! ## Several travellers at once -/

section Side

variable {M : Type*} [Monoid M]

open Classical in
/-- `k` travellers make the trips `a` and finish in one another's places, as `σ` says. The trips close
up into loops, one for each cycle of `σ`, and separate loops multiply. -/
noncomputable def side (W : M → ℂ) {k : ℕ} (σ : Equiv.Perm (Fin k)) (a : Fin k → M) : ℂ :=
  ∏ i, if Top σ i then W (tour a σ i) else 1

theorem signedSum_side (W : M → ℂ) (k : ℕ) (a : Fin k → M) :
    signedSum W k a = ∑ σ : Equiv.Perm (Fin k), ((Equiv.Perm.sign σ : ℤ) : ℂ) * side W σ a := rfl

/-- If the first traveller comes back to their own place, their trip is a loop of its own. -/
theorem side_stay (W : M → ℂ) {k : ℕ} (e : Equiv.Perm (Fin k)) (a : Fin (k + 1) → M) :
    side W (Equiv.Perm.decomposeFin.symm (0, e)) a = W (a 0) * side W e (Fin.tail a) := by
  classical
  set σ := Equiv.Perm.decomposeFin.symm ((0 : Fin (k + 1)), e) with hσ
  have s0 : σ 0 = 0 := Equiv.Perm.decomposeFin_symm_apply_zero _ _
  have h2 : ∀ i, ¬ False → σ i.succ = (e i).succ := fun i _ => by
    rw [hσ, Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_self, Equiv.refl_apply]
  have h1 : ∀ i : Fin k, False → σ i.succ = 0 ∧ σ 0 = (e i).succ := fun i h => h.elim
  have t0 : Top σ 0 := fun m => (Function.iterate_fixed s0 m).le
  have v0 : tour a σ 0 = a 0 := by
    rw [tour, Function.minimalPeriod_eq_one_iff_isFixedPt.mpr s0]; simp
  rw [side, Fin.prod_univ_succ, if_pos t0, v0]
  simp only [top_succ σ e (fun _ => False) h1 h2, tour_succ σ e (fun _ => False) h1 h2, if_false]
  rfl

/-- If the first traveller finishes where another began, the two trips join. -/
theorem side_join (W : M → ℂ) {k : ℕ} (e : Equiv.Perm (Fin k)) (j : Fin k) (a : Fin (k + 1) → M) :
    side W (Equiv.Perm.decomposeFin.symm ((e j).succ, e)) a
      = side W e (Function.update (Fin.tail a) j (Fin.tail a j * a 0)) := by
  classical
  set σ := Equiv.Perm.decomposeFin.symm ((e j).succ, e) with hσ
  have s0 : σ 0 = (e j).succ := Equiv.Perm.decomposeFin_symm_apply_zero _ _
  have h1 : ∀ i, i = j → σ i.succ = 0 ∧ σ 0 = (e i).succ := fun i h => by
    subst h
    exact ⟨by rw [hσ, Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_apply_right], s0⟩
  have h2 : ∀ i, ¬ i = j → σ i.succ = (e i).succ := fun i h => by
    rw [hσ, Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_apply_of_ne_of_ne
      (Fin.succ_ne_zero _) fun h' => h (e.injective (Fin.succ_injective _ h'))]
  have t0 : ¬ Top σ 0 := fun h => by
    have := h 1
    rw [Function.iterate_one, s0] at this
    exact absurd (Fin.le_zero_iff.mp this) (Fin.succ_ne_zero _)
  have hb : (fun i : Fin k => if i = j then a i.succ * a 0 else a i.succ)
      = Function.update (Fin.tail a) j (Fin.tail a j * a 0) := by
    funext i
    by_cases h : i = j
    · subst h; rw [if_pos rfl, Function.update_self]; rfl
    · rw [if_neg h, Function.update_of_ne h]; rfl
  rw [side, Fin.prod_univ_succ, if_neg t0, one_mul]
  simp only [top_succ σ e (· = j) h1 h2, tour_succ σ e (· = j) h1 h2, hb]
  rfl

theorem map_tour {N : Type*} [Monoid N] (f : M →* N) {k : ℕ} (a : Fin k → M)
    (σ : Equiv.Perm (Fin k)) (i : Fin k) : f (tour a σ i) = tour (fun t => f (a t)) σ i := by
  rw [tour, tour, map_list_prod, List.map_map]; rfl

theorem side_map {N : Type*} [Monoid N] (f : M →* N) (W : N → ℂ) {k : ℕ} (σ : Equiv.Perm (Fin k))
    (a : Fin k → M) : side (fun g => W (f g)) σ a = side W σ fun t => f (a t) := by
  classical
  simp only [side, map_tour]

/-- Travellers who all come back to their own places make separate loops. -/
theorem side_one (W : M → ℂ) {k : ℕ} (a : Fin k → M) : side W 1 a = ∏ i, W (a i) := by
  classical
  refine Finset.prod_congr rfl fun i _ => ?_
  have hf : Function.IsFixedPt (⇑(1 : Equiv.Perm (Fin k))) i := rfl
  have t : Top (1 : Equiv.Perm (Fin k)) i := fun m => (Function.iterate_fixed hf m).le
  rw [if_pos t, tour, Function.minimalPeriod_eq_one_iff_isFixedPt.mpr hf]; simp

end Side

open Matrix in
/-- For matrices, the value of several travellers is one trace over all of them together. -/
theorem side_trace {n : ℕ} : ∀ {k : ℕ} (σ : Equiv.Perm (Fin k)) (a : Fin k → Matrix (Fin n) (Fin n) ℂ),
    side trace σ a = ∑ f : Fin k → Fin n, ∏ i, a i (f i) (f (σ i)) := by
  intro k
  induction k with
  | zero => intro σ a; simp [side]
  | succ k ih =>
    intro σ a
    have fsum : ∀ F : (Fin (k + 1) → Fin n) → ℂ,
        ∑ f, F f = ∑ f : Fin k → Fin n, ∑ x, F (Fin.cons x f) := fun F => by
      rw [← (Fin.consEquiv fun _ => Fin n).sum_comp, Fintype.sum_prod_type, Finset.sum_comm]
      rfl
    obtain ⟨⟨p, e⟩, rfl⟩ := Equiv.Perm.decomposeFin.symm.surjective σ
    refine p.cases ?_ fun q => ?_
    · rw [side_stay, ih, fsum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun f _ => ?_
      simp only [Fin.prod_univ_succ, Equiv.Perm.decomposeFin_symm_apply_zero,
        Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_self, Equiv.refl_apply, Fin.cons_zero,
        Fin.cons_succ, ← Finset.sum_mul]
      rfl
    · obtain ⟨j, rfl⟩ := e.surjective q
      rw [side_join, ih, fsum]
      refine Finset.sum_congr rfl fun f _ => ?_
      rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ j), Function.update_self, Matrix.mul_apply,
        Finset.sum_mul]
      refine Finset.sum_congr rfl fun x _ => ?_
      rw [Fin.prod_univ_succ, ← Finset.mul_prod_erase _ _ (Finset.mem_univ j)]
      simp only [Equiv.Perm.decomposeFin_symm_apply_zero, Equiv.Perm.decomposeFin_symm_apply_succ,
        Equiv.swap_apply_right, Fin.cons_zero, Fin.cons_succ, Fin.tail]
      have : ∏ i ∈ Finset.univ.erase j, a i.succ (f i)
            ((Fin.cons x f : Fin (k + 1) → Fin n) (Equiv.swap 0 (e j).succ (e i).succ))
          = ∏ i ∈ Finset.univ.erase j,
            Function.update (Fin.tail a) j (a j.succ * a 0) i (f i) (f (e i)) := by
        refine Finset.prod_congr rfl fun i hi => ?_
        have hij : i ≠ j := Finset.ne_of_mem_erase hi
        rw [Function.update_of_ne hij, Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _)
          (fun h => hij (e.injective (Fin.succ_injective _ h))), Fin.cons_succ] <;> rfl
      rw [this]
      ring

variable {V : Type u}

/-- **The rules with no rule 3.** Rule 2 is asked of any number `k` of travellers at once. Journey
`i` sends traveller `t` along `a i t` and has them finish in place `σ i t`. To compare two journeys,
go out by one and come back by the other. -/
structure SideWeb (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℂ) : Prop where
  /-- Rule 1: a round trip has the same value wherever it is entered. -/
  cyc : ∀ {x y} (g : L.Hom y x) (h : L.Hom x y), W x (L.comp g h) = W y (L.comp h g)
  /-- Rule 2: no negative chances, for any number of travellers from `x` to `y`. -/
  pos : ∀ {x y} (k m : ℕ) (σ : Fin m → Equiv.Perm (Fin k)) (a : Fin m → Fin k → L.Hom x y)
    (c : Fin m → ℂ), 0 ≤ ∑ i, ∑ j, star (c i) * c j *
      side (W x) (σ j * (σ i)⁻¹) fun t => L.comp (L.echo (a i ((σ i)⁻¹ t))) (a j ((σ i)⁻¹ t))

/-- The loops of one observer act by matrices. -/
def RecordWeb.loop {L : Links.{u, v} V} {n : V → ℕ} (Q : RecordWeb L n) (x : V) :
    L.Hom x x →* Matrix (Fin (n x)) (Fin (n x)) ℂ where
  toFun g := Q.act g
  map_one' := Q.act_id x
  map_mul' g h := Q.act_comp g h

/-- **Converse.** Every web of finite quantum records obeys rule 2 for any number of travellers. -/
theorem RecordWeb.side_web {L : Links.{u, v} V} {n : V → ℕ} (Q : RecordWeb L n) :
    SideWeb L fun _ g => (Q.act g).trace where
  cyc g h := Q.rules.cyc g h
  pos {x y} k m σ a c := by
    let T : Fin m → Matrix (Fin k → Fin (n y)) (Fin k → Fin (n x)) ℂ :=
      fun i => Matrix.of fun f g => ∏ t, Q.act (a i t) (f t) (g (σ i t))
    have key : ∀ i j, side (fun g : L.Hom x x => (Q.act g).trace) (σ j * (σ i)⁻¹)
        (fun t => L.comp (L.echo (a i ((σ i)⁻¹ t))) (a j ((σ i)⁻¹ t)))
        = ((T i).conjTranspose * T j).trace := by
      intro i j
      change side (fun g => Matrix.trace (Q.loop x g)) _ _ = _
      rw [side_map (Q.loop x) Matrix.trace, side_trace]
      simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply]
      refine Finset.sum_congr rfl fun f _ => ?_
      have hi : ∀ u, (σ i)⁻¹ (σ i u) = u := (σ i).symm_apply_apply
      rw [← Equiv.prod_comp (σ i)]
      simp only [Equiv.Perm.mul_apply, hi, RecordWeb.loop, MonoidHom.coe_mk,
        OneHom.coe_mk, Q.act_comp, Q.act_echo, Matrix.mul_apply, Matrix.conjTranspose_apply]
      rw [Finset.prod_univ_sum, Fintype.piFinset_univ]
      refine Finset.sum_congr rfl fun h _ => ?_
      rw [Finset.prod_mul_distrib]
      simp only [T, Matrix.of_apply, star_prod]
    have h := (Matrix.posSemidef_conjTranspose_mul_self (∑ i, c i • T i)).trace_nonneg
    convert h using 1
    rw [Matrix.conjTranspose_sum, Matrix.sum_mul]
    simp only [Matrix.conjTranspose_smul, Matrix.mul_sum, Matrix.trace_sum, Matrix.smul_mul,
      Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul, key, mul_assoc]
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => mul_left_comm _ _ _

/-! ### Rule 3 follows -/

/-- A number that never makes `r (r - 1) ... (r - k + 1)` negative is a whole number. -/
theorem whole_of_falling (r : ℝ) (h0 : 0 ≤ r)
    (h : ∀ k : ℕ, 0 ≤ ∏ i ∈ Finset.range k, (r - (i : ℝ))) : ∃ m : ℕ, r = m := by
  by_contra hc
  push Not at hc
  have h1 : (⌊r⌋₊ : ℝ) < r := lt_of_le_of_ne (Nat.floor_le h0) (hc _).symm
  have h2 : r < ⌊r⌋₊ + 1 := Nat.lt_floor_add_one r
  have h3 := h (⌊r⌋₊ + 2)
  rw [Finset.prod_range_succ] at h3
  have h4 : 0 < ∏ i ∈ Finset.range (⌊r⌋₊ + 1), (r - (i : ℝ)) := Finset.prod_pos fun i hi => by
    have : (i : ℝ) ≤ ⌊r⌋₊ := by exact_mod_cast Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
    linarith
  have h5 : r - ((⌊r⌋₊ + 1 : ℕ) : ℝ) < 0 := by push_cast; linarith
  nlinarith [mul_neg_of_pos_of_neg h4 h5]

/-- A quantity that would go below zero if either slope were not zero. -/
theorem slope_zero (C S T : ℂ) (h : ∀ z : ℂ, 0 ≤ C + z * S + star z * T) : S = 0 := by
  have line : ∀ p q : ℝ, (∀ r : ℝ, 0 ≤ p + r * q) → q = 0 := fun p q hr => by
    by_contra hq
    have := hr (-(p + 1) / q)
    rw [div_mul_cancel₀ _ hq] at this
    linarith
  have a1 := fun r : ℝ => Complex.nonneg_iff.mp (h r)
  have a2 := fun r : ℝ => Complex.nonneg_iff.mp (h (r * Complex.I))
  simp only [Complex.star_def, map_mul, Complex.conj_ofReal, Complex.conj_I, Complex.add_re,
    Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.I_re, Complex.I_im, Complex.neg_re, Complex.neg_im] at a1 a2
  have e1 := line C.re (S.re + T.re) fun r => by have := (a1 r).1; nlinarith
  have e2 := line C.re (T.im - S.im) fun r => by have := (a2 r).1; nlinarith
  have e3 : S.im + T.im = 0 := by have p := (a1 0).2; have q := (a1 1).2; linarith
  have e4 : S.re - T.re = 0 := by have p := (a2 0).2; have q := (a2 1).2; linarith
  apply Complex.ext
  · simp only [Complex.zero_re]; linarith
  · simp only [Complex.zero_im]; linarith

section Follows

variable {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ} (H : SideWeb L W)
include H

/-- Rule 2 for travellers, with the journeys listed by any finite set. -/
theorem SideWeb.pos' {x y : V} (k : ℕ) {ι : Type} [Fintype ι] (σ : ι → Equiv.Perm (Fin k))
    (a : ι → Fin k → L.Hom x y) (c : ι → ℂ) : 0 ≤ ∑ i, ∑ j, star (c i) * c j *
      side (W x) (σ j * (σ i)⁻¹) fun t => L.comp (L.echo (a i ((σ i)⁻¹ t))) (a j ((σ i)⁻¹ t)) := by
  let e := Fintype.equivFin ι
  have h := H.pos k (Fintype.card ι) (fun i => σ (e.symm i)) (fun i => a (e.symm i))
    fun i => c (e.symm i)
  convert h using 1
  rw [← e.symm.sum_comp]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← e.symm.sum_comp]

/-- The value of the journeys that all stay put, taken with the sign of how places are exchanged. -/
theorem SideWeb.stay_pos (x : V) (k : ℕ) :
    0 ≤ (k.factorial : ℂ) * ∏ i ∈ Finset.range k, (W x 1 - i) := by
  have h := H.pos' (x := x) (y := x) k (fun s : Equiv.Perm (Fin k) => s) (fun _ _ => L.id x)
    fun s => ((Equiv.Perm.sign s : ℤ) : ℂ)
  convert h using 1
  rw [← joined_const (W x) 1 (one_mul 1), joined_eq_signedSum, signedSum_side]
  have : ∀ s : Equiv.Perm (Fin k), ∑ j : Equiv.Perm (Fin k),
      star ((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign j : ℤ) : ℂ) *
        side (W x) (j * s⁻¹) (fun _ => L.comp (L.echo (L.id x)) (L.id x))
      = ∑ σ : Equiv.Perm (Fin k), ((Equiv.Perm.sign σ : ℤ) : ℂ) * side (W x) σ fun _ => 1 := by
    intro s
    rw [← Equiv.sum_comp (Equiv.mulRight s)]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hs : ((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign s : ℤ) : ℂ) = 1 := by
      rcases Int.units_eq_one_or (Equiv.Perm.sign s) with h | h <;> rw [h] <;> simp
    rw [Equiv.coe_mulRight, mul_inv_cancel_right, L.echo_id, L.id_comp, Equiv.Perm.sign_mul]
    simp only [star_intCast, Units.val_mul, Int.cast_mul]
    rw [show ((Equiv.Perm.sign s : ℤ) : ℂ) * (((Equiv.Perm.sign j : ℤ) : ℂ) *
      ((Equiv.Perm.sign s : ℤ) : ℂ)) = ((Equiv.Perm.sign j : ℤ) : ℂ) *
      (((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign s : ℤ) : ℂ)) by ring, hs, mul_one]
    rfl
  simp only [this, Finset.sum_const, Finset.card_univ, Fintype.card_perm, Fintype.card_fin,
    nsmul_eq_mul]

/-- The value of staying put is a whole number, for every observer. Nothing was assumed about size. -/
theorem SideWeb.whole (x : V) : ∃ m : ℕ, W x 1 = m := by
  have h1 := H.stay_pos x 1
  simp only [Nat.factorial_one, Nat.cast_one, one_mul, Finset.prod_range_one, Nat.cast_zero,
    sub_zero] at h1
  have hr : W x 1 = ((W x 1).re : ℂ) :=
    Complex.ext (by simp) (by simpa using (Complex.nonneg_iff.mp h1).2.symm)
  obtain ⟨m, hm⟩ := whole_of_falling (W x 1).re (Complex.nonneg_iff.mp h1).1 fun k => by
    have h := H.stay_pos x k
    rw [hr] at h
    have e : (k.factorial : ℂ) * ∏ i ∈ Finset.range k, (((W x 1).re : ℂ) - i)
        = (((k.factorial : ℝ) * ∏ i ∈ Finset.range k, ((W x 1).re - (i : ℝ)) : ℝ) : ℂ) := by
      push_cast; rfl
    rw [e] at h
    have h' : (0 : ℝ) ≤ (k.factorial : ℝ) * ∏ i ∈ Finset.range k, ((W x 1).re - (i : ℝ)) := by
      exact_mod_cast h
    exact (mul_nonneg_iff_of_pos_left (by positivity)).mp h'
  exact ⟨m, by rw [hr, hm]; norm_cast⟩

/-- **Rule 3 follows** from rule 2 asked of any number of travellers at once. -/
theorem SideWeb.bounded (x : V) : ∃ k : ℕ, ∀ a : Fin (k + 1) → L.Hom x x,
    signedSum (W x) (k + 1) a = 0 := by
  obtain ⟨m, hm⟩ := H.whole x
  refine ⟨m, fun a => ?_⟩
  have zero : ∑ s : Equiv.Perm (Fin (m + 1)), ∑ j : Equiv.Perm (Fin (m + 1)),
      star ((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign j : ℤ) : ℂ) *
        side (W x) (j * s⁻¹) (fun _ => (1 : L.Hom x x)) = 0 := by
    have : ∀ s : Equiv.Perm (Fin (m + 1)), ∑ j : Equiv.Perm (Fin (m + 1)),
        star ((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign j : ℤ) : ℂ) *
          side (W x) (j * s⁻¹) (fun _ => (1 : L.Hom x x)) = 0 := by
      intro s
      have e : ∀ j : Equiv.Perm (Fin (m + 1)), star ((Equiv.Perm.sign s : ℤ) : ℂ) *
          ((Equiv.Perm.sign j : ℤ) : ℂ) * side (W x) (j * s⁻¹) (fun _ => (1 : L.Hom x x))
          = ((Equiv.Perm.sign (j * s⁻¹) : ℤ) : ℂ) * side (W x) (j * s⁻¹) fun _ => 1 := by
        intro j
        rw [Equiv.Perm.sign_mul, Equiv.Perm.sign_inv]
        simp only [star_intCast, Units.val_mul, Int.cast_mul]
        ring
      simp only [e]
      have shift := Equiv.sum_comp (Equiv.mulRight s⁻¹) fun j : Equiv.Perm (Fin (m + 1)) =>
        ((Equiv.Perm.sign j : ℤ) : ℂ) * side (W x) j fun _ => (1 : L.Hom x x)
      simp only [Equiv.coe_mulRight] at shift
      rw [shift, ← signedSum_side, ← joined_eq_signedSum,
        joined_const (W x) 1 (one_mul 1), hm]
      exact Finset.prod_eq_zero (Finset.mem_range.mpr (Nat.lt_succ_self m)) (sub_self _)
    exact Finset.sum_eq_zero fun s _ => this s
  have main := slope_zero
    (side (W x) 1 fun t => L.comp (L.echo (L.echo (a t))) (L.echo (a t)))
    (signedSum (W x) (m + 1) a)
    (∑ s : Equiv.Perm (Fin (m + 1)), ((Equiv.Perm.sign s : ℤ) : ℂ) *
      side (W x) s⁻¹ fun t => L.echo (a (s⁻¹ t)))
  apply main
  intro z
  have h := H.pos' (x := x) (y := x) (m + 1) (ι := Option (Equiv.Perm (Fin (m + 1))))
    (fun o => o.elim 1 id) (fun o => o.elim (fun t => L.echo (a t)) fun _ _ => L.id x)
    fun o => o.elim 1 fun s => z * ((Equiv.Perm.sign s : ℤ) : ℂ)
  convert h using 1
  simp only [Fintype.sum_option, Option.elim_none, Option.elim_some, id_eq, star_one, one_mul,
    inv_one, mul_one, L.echo_id, L.id_comp, L.comp_id, L.echo_echo, Equiv.Perm.one_apply,
    Finset.sum_add_distrib]
  have e1 : ∑ s : Equiv.Perm (Fin (m + 1)), z * ((Equiv.Perm.sign s : ℤ) : ℂ) *
      side (W x) s (fun t => a t) = z * signedSum (W x) (m + 1) a := by
    rw [signedSum_side, Finset.mul_sum]
    exact Finset.sum_congr rfl fun s _ => mul_assoc _ _ _
  have e2 : ∑ s : Equiv.Perm (Fin (m + 1)), star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) *
      side (W x) s⁻¹ (fun t => L.echo (a (s⁻¹ t)))
      = star z * ∑ s : Equiv.Perm (Fin (m + 1)), ((Equiv.Perm.sign s : ℤ) : ℂ) *
        side (W x) s⁻¹ fun t => L.echo (a (s⁻¹ t)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [star_mul', star_intCast, mul_assoc]
  have e3 : ∑ s : Equiv.Perm (Fin (m + 1)), ∑ j : Equiv.Perm (Fin (m + 1)),
      star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) * (z * ((Equiv.Perm.sign j : ℤ) : ℂ)) *
        side (W x) (j * s⁻¹) (fun _ => L.id x) = 0 := by
    have : ∀ s j : Equiv.Perm (Fin (m + 1)),
        star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) * (z * ((Equiv.Perm.sign j : ℤ) : ℂ)) *
          side (W x) (j * s⁻¹) (fun _ => L.id x)
        = star z * z * (star ((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign j : ℤ) : ℂ) *
          side (W x) (j * s⁻¹) (fun _ => (1 : L.Hom x x))) := fun s j => by
      rw [star_mul']
      change _ = star z * z * (_ * _ * side (W x) (j * s⁻¹) fun _ => L.id x)
      ring
    simp only [this, ← Finset.mul_sum]
    rw [zero, mul_zero]
  rw [e1, e2, e3]
  ring

theorem SideWeb.bounded_web : BoundedWeb L W where
  cyc := H.cyc
  pos {x y} k g c := by
    have h := H.pos 1 k (fun _ => 1) (fun i _ => g i) c
    convert h using 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [inv_one, mul_one, side_one, Fin.prod_univ_one]
  bounded := H.bounded

end Follows

/-- **Theorem 1″. Two rules are enough.** Round trips have no starting point and no combination of
journeys, of any number of travellers, has a negative chance, exactly when the values are the traces
of a web of finite quantum records. -/
theorem two_rules_iff_quantum (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℂ) :
    SideWeb L W ↔ ∃ (n : V → ℕ) (Q : RecordWeb L n), ∀ x g, (Q.act g).trace = W x g := by
  constructor
  · exact fun H => (bounded_web_iff_quantum L W).mp H.bounded_web
  · rintro ⟨n, Q, hQ⟩
    have : W = fun _ g => (Q.act g).trace := funext fun x => funext fun g => (hQ x g).symm
    rw [this]
    exact Q.side_web

/-! ## Reading the size of a record -/

section Size

open Matrix

/-- Rule 3 holds at every size above the capacity. -/
theorem joined_trace_zero_of_lt {n k : ℕ} (h : n < k) (a : Fin k → Matrix (Fin n) (Fin n) ℂ) :
    joined trace k a = 0 := by
  rw [joined_trace]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun f _ => ?_
  obtain ⟨i, j, hij, hf⟩ := Fintype.exists_ne_map_eq_of_card_lt f (by simpa using h)
  have h := Matrix.det_zero_of_row_eq (M := Matrix.of fun x y => a y (f y) (f x)) hij
    (by funext b; simp only [Matrix.of_apply, hf])
  rw [Matrix.det_apply'] at h
  simpa only [Matrix.of_apply] using h

/-- Repeat one trip as many times as the capacity. The signed sum is then the determinant, times the
number of orders. -/
theorem meter_last {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) :
    signedSum trace n (fun _ => A) = n.factorial * A.det := by
  classical
  rw [← joined_eq_signedSum, joined_trace]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  have h1 : ∀ f : Fin n → Fin n, ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℂ) *
      ∏ i, A (f i) (f (σ i)) = if Function.Bijective f then A.det else 0 := by
    intro f
    have hd : ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℂ) * ∏ i, A (f i) (f (σ i))
        = (A.submatrix f f).transpose.det := by
      rw [Matrix.det_apply']; rfl
    rw [hd, Matrix.det_transpose]
    split_ifs with hf
    · exact Matrix.det_submatrix_equiv_self (Equiv.ofBijective f hf) A
    · have : ¬ Function.Injective f := fun h => hf (Finite.injective_iff_bijective.mp h)
      rw [Function.Injective] at this
      push Not at this
      obtain ⟨i, j, he, hij⟩ := this
      exact Matrix.det_zero_of_row_eq hij (by funext b; simp only [Matrix.submatrix_apply, he])
  simp_rw [h1]
  rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
  congr 2
  rw [← Fintype.card_subtype, ← Fintype.card_congr (Equiv.ofBijective
    (fun e : Equiv.Perm (Fin n) => (⟨e, e.bijective⟩ : {f : Fin n → Fin n // Function.Bijective f}))
    ⟨fun a b h => Equiv.ext fun i => congrFun (congrArg Subtype.val h) i,
      fun f => ⟨Equiv.ofBijective f.1 f.2, rfl⟩⟩), Fintype.card_perm, Fintype.card_fin]

/-- **One repeated trip reads the size.** If the trip can be undone, the signed sum over its repeats is
last different from zero at the capacity. -/
theorem meter_reads_size {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) (hA : A.det ≠ 0) :
    signedSum trace n (fun _ => A) ≠ 0 ∧ ∀ k, n < k → signedSum trace k (fun _ => A) = 0 := by
  refine ⟨?_, fun k hk => ?_⟩
  · rw [meter_last]
    exact mul_ne_zero (by exact_mod_cast n.factorial_ne_zero) hA
  · rw [← joined_eq_signedSum]
    exact joined_trace_zero_of_lt hk _

/-- **The test of size by overlaps.** A record of capacity `n` has at most `n²` independent readings,
so every table of `n² + 1` preparations against `n² + 1` readings has determinant zero. -/
theorem overlap_table_zero {n : ℕ} (N M : Fin (n ^ 2 + 1) → Matrix (Fin n) (Fin n) ℂ) :
    (Matrix.of fun k j => trace (M k * N j)).det = 0 := by
  have hdep : ¬ LinearIndependent ℂ N := fun h => by
    have := h.fintype_card_le_finrank
    rw [Module.finrank_matrix, Module.finrank_self, Fintype.card_fin, Fintype.card_fin] at this
    nlinarith
  obtain ⟨c, hc, i, hi⟩ := Fintype.not_linearIndependent_iff.mp hdep
  refine Matrix.exists_mulVec_eq_zero_iff.mp ⟨c, fun h => hi (congrFun h i), ?_⟩
  funext k
  have : trace (M k * ∑ j, c j • N j) = 0 := by rw [hc, Matrix.mul_zero, Matrix.trace_zero]
  simp only [Matrix.mul_sum, Matrix.trace_sum, Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul] at this
  simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
  rw [← this]
  exact Finset.sum_congr rfl fun j _ => mul_comm _ _

/-- **How big is the secret?** A hidden setting `l`, spread in any way, may change the preparations and
the readings together. If it has `m` possible values, every table of `m * n² + 1` preparations against as
many readings has determinant zero. So the first size at which tables always vanish counts the secret. -/
theorem secret_size {n : ℕ} {Λ : Type*} [Fintype Λ] (w : Λ → ℂ)
    (N M : Fin (Fintype.card Λ * n ^ 2 + 1) → Λ → Matrix (Fin n) (Fin n) ℂ) :
    (Matrix.of fun k j => ∑ l, w l * trace (M k l * N j l)).det = 0 := by
  have hdep : ¬ LinearIndependent ℂ N := fun h => by
    have := h.fintype_card_le_finrank
    rw [Module.finrank_pi_fintype, Fintype.card_fin] at this
    simp only [Module.finrank_matrix, Module.finrank_self, Fintype.card_fin, Finset.sum_const,
      Finset.card_univ, smul_eq_mul, mul_one] at this
    nlinarith
  obtain ⟨c, hc, i, hi⟩ := Fintype.not_linearIndependent_iff.mp hdep
  refine Matrix.exists_mulVec_eq_zero_iff.mp ⟨c, fun h => hi (congrFun h i), ?_⟩
  funext k
  have h0 : ∀ l, ∑ j, c j * trace (M k l * N j l) = 0 := fun l => by
    have : trace (M k l * (∑ j, c j • N j) l) = 0 := by
      rw [hc, Pi.zero_apply, Matrix.mul_zero, Matrix.trace_zero]
    simpa only [Finset.sum_apply, Pi.smul_apply, Matrix.mul_sum, Matrix.trace_sum, Matrix.mul_smul,
      Matrix.trace_smul, smul_eq_mul] using this
  simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun l _ => ?_
  rw [← mul_zero (w l), ← h0 l, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

/-- **A secret that only the readings know does no harm.** However the hidden setting is spread, the test
of size still gives zero. -/
theorem secret_of_readings {n : ℕ} {Λ : Type*} [Fintype Λ] (w : Λ → ℂ)
    (N : Fin (n ^ 2 + 1) → Matrix (Fin n) (Fin n) ℂ)
    (M : Fin (n ^ 2 + 1) → Λ → Matrix (Fin n) (Fin n) ℂ) :
    (Matrix.of fun k j => ∑ l, w l * trace (M k l * N j)).det = 0 := by
  have h := overlap_table_zero N fun k => ∑ l, w l • M k l
  simpa only [Finset.sum_mul, smul_mul_assoc, Matrix.trace_sum, Matrix.trace_smul, smul_eq_mul] using h

/-- **A secret that only the preparations know does no harm** either. So if the record has
that size and the secret has fixed odds, a failed test of size names something that both halves read. -/
theorem secret_of_preparations {n : ℕ} {Λ : Type*} [Fintype Λ] (w : Λ → ℂ)
    (N : Fin (n ^ 2 + 1) → Λ → Matrix (Fin n) (Fin n) ℂ)
    (M : Fin (n ^ 2 + 1) → Matrix (Fin n) (Fin n) ℂ) :
    (Matrix.of fun k j => ∑ l, w l * trace (M k * N j l)).det = 0 := by
  have h := overlap_table_zero (fun j => ∑ l, w l • N j l) M
  simpa only [Finset.mul_sum, mul_smul_comm, Matrix.trace_sum, Matrix.trace_smul, smul_eq_mul] using h

/-- **A secret that both halves read does show.** One hidden coin, read by both halves of the smallest
record, makes the test of size fail. -/
theorem shared_secret_shows : ∃ (w : Fin 2 → ℂ) (N M : Fin (1 ^ 2 + 1) → Fin 2 → Matrix (Fin 1) (Fin 1) ℂ),
    (Matrix.of fun k j => ∑ l, w l * trace (M k l * N j l)).det ≠ 0 := by
  refine ⟨fun _ => 1, fun j l => if j.val = l.val then 1 else 0,
    fun k l => if k.val = l.val then 1 else 0, ?_⟩
  have : (Matrix.of fun k j : Fin (1 ^ 2 + 1) => ∑ l : Fin 2, (1 : ℂ) *
      trace ((if k.val = l.val then 1 else 0 : Matrix (Fin 1) (Fin 1) ℂ) *
        (if j.val = l.val then 1 else 0))) = 1 := by
    ext k j
    fin_cases k <;> fin_cases j <;> simp [Fin.sum_univ_two, Matrix.one_apply]
  rw [this, Matrix.det_one]
  exact one_ne_zero

end Size

/-! ## Staying put has the largest value -/

/-- A trip that can be undone never has a value larger than that of staying put. -/
theorem never_above_staying {G : Type*} [Monoid G] [StarMul G] {W : G → ℂ} (H : Base W) {g : G}
    (hg : star g * g = 1) : ‖W g‖ ≤ (W 1).re := by
  open scoped MonoidAlgebra in
  open MonoidAlgebra in
  have h1 : 0 ≤ (W 1).re := by
    have := (Complex.nonneg_iff.mp (H.ext_pos 1)).1
    rwa [star_one, one_mul, one_def, ext_one] at this
  have hs : W (star g) = star (W g) := by
    have := H.ext_herm (single g 1)
    rwa [star_single, star_one, ext_one, ext_one] at this
  have h := (Complex.nonneg_iff.mp (H.ext_pos (single 1 (‖W g‖ : ℂ) + single g (-star (W g))))).1
  simp only [star_add, star_single, star_one, add_mul, mul_add, single_mul_single, mul_one, one_mul,
    map_add, ext_single, hg, hs, star_neg, star_star] at h
  have e : star (‖W g‖ : ℂ) = ‖W g‖ := Complex.conj_ofReal _
  have n2 : W g * star (W g) = ((‖W g‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have key : (‖W g‖ : ℂ) * ‖W g‖ * W 1 + -W g * (‖W g‖ : ℂ) * star (W g)
      + ((‖W g‖ : ℂ) * -star (W g) * W g + -W g * -star (W g) * W 1)
      = ((2 * ‖W g‖ ^ 2 : ℝ) : ℂ) * (W 1 - ‖W g‖) := by
    have n3 : star (W g) * W g = ((‖W g‖ ^ 2 : ℝ) : ℂ) := by rw [mul_comm, n2]
    calc _ = (‖W g‖ : ℂ) ^ 2 * W 1 - ‖W g‖ * (W g * star (W g)) - ‖W g‖ * (star (W g) * W g)
          + (W g * star (W g)) * W 1 := by ring
      _ = _ := by rw [n2, n3]; push_cast; ring
  have h' : 0 ≤ 2 * ‖W g‖ ^ 2 * ((W 1).re - ‖W g‖) := by
    have := congrArg Complex.re key
    rw [Complex.re_ofReal_mul, Complex.sub_re, Complex.ofReal_re] at this
    rw [← this]
    simpa only [e] using h
  by_contra hc
  push Not at hc
  have hpos : 0 < ‖W g‖ := lt_of_le_of_lt h1 hc
  nlinarith [mul_pos (pow_pos hpos 2) (sub_pos.mpr hc)]

/-! ## No negative chances, for a set of roots -/

section Roots

variable {m : ℕ} (α : Fin m → ℂ) (h0 : ∀ l, α l ≠ 0)
include h0

theorem roots_expand (k : ℕ) (t : Fin k → ℤ) (c : Fin k → ℂ) :
    ∑ i, ∑ j, star (c i) * c j * ∑ l, α l ^ (t j - t i)
      = ∑ l, (∑ i, star (c i) * (α l)⁻¹ ^ t i) * ∑ j, c j * α l ^ t j := by
  have e : ∀ i j, star (c i) * c j * ∑ l, α l ^ (t j - t i)
      = ∑ l, star (c i) * (α l)⁻¹ ^ t i * (c j * α l ^ t j) := fun i j => by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [zpow_sub₀ (h0 l), inv_zpow, div_eq_mul_inv]
    ring
  have e2 : ∀ i, ∑ j, ∑ l, star (c i) * (α l)⁻¹ ^ t i * (c j * α l ^ t j)
      = ∑ l, ∑ j, star (c i) * (α l)⁻¹ ^ t i * (c j * α l ^ t j) := fun i => Finset.sum_comm
  simp only [e, e2]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun l _ => (Finset.sum_mul_sum _ _ _ _).symm

/-- **"No negative chances" puts every root on the circle**, and nothing else does. The value of `n`
steps is the sum of the `n`-th powers of the roots. Rule 2 holds for these values exactly when every
root has size one. -/
theorem circle_iff : (∀ (k : ℕ) (t : Fin k → ℤ) (c : Fin k → ℂ),
      0 ≤ ∑ i, ∑ j, star (c i) * c j * ∑ l, α l ^ (t j - t i)) ↔ ∀ l, ‖α l‖ = 1 := by
  classical
  constructor
  · intro H l₀
    by_contra hn
    let w : ℂ → ℂ := fun z => (star z)⁻¹
    have hww : ∀ z, w (w z) = z := fun z => by simp [w]
    have hw : w (α l₀) ≠ α l₀ := fun h => by
      have h1 : star (α l₀) * α l₀ = 1 := by
        have h2 : star (α l₀) ≠ 0 := star_ne_zero.mpr (h0 l₀)
        calc star (α l₀) * α l₀ = star (α l₀) * w (α l₀) := by rw [h]
          _ = 1 := mul_inv_cancel₀ h2
      rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq] at h1
      have h3 : ‖α l₀‖ ^ 2 = 1 := by exact_mod_cast h1
      exact hn ((pow_eq_one_iff_of_nonneg (norm_nonneg _) two_ne_zero).mp h3)
    let S : Finset ℂ := Finset.univ.image α ∪ Finset.univ.image fun l => w (α l)
    let r : ℂ → ℂ := fun z => if z = α l₀ then 1 else if z = w (α l₀) then -1 else 0
    let p : Polynomial ℂ := Lagrange.interpolate S id r
    have hp : ∀ z ∈ S, p.eval z = r z := fun z hz =>
      Lagrange.eval_interpolate_at_node r (Function.injective_id.injOn) hz
    have inS : ∀ l, α l ∈ S ∧ w (α l) ∈ S := fun l =>
      ⟨Finset.mem_union_left _ (Finset.mem_image_of_mem _ (Finset.mem_univ l)),
        Finset.mem_union_right _ (Finset.mem_image_of_mem (fun l => w (α l)) (Finset.mem_univ l))⟩
    have ev : ∀ z, p.eval z = ∑ i : Fin (p.natDegree + 1), p.coeff i * z ^ (i : ℕ) := fun z => by
      rw [Polynomial.eval_eq_sum_range, Finset.sum_range]
    have key := H (p.natDegree + 1) (fun j => ((j : ℕ) : ℤ)) fun j => p.coeff j
    rw [roots_expand α h0] at key
    have term : ∀ l, (∑ i : Fin (p.natDegree + 1), star (p.coeff i) * (α l)⁻¹ ^ (((i : ℕ) : ℤ))) *
        ∑ j : Fin (p.natDegree + 1), p.coeff j * α l ^ (((j : ℕ) : ℤ))
        = star (r (w (α l))) * r (α l) := fun l => by
      rw [← hp _ (inS l).1, ← hp _ (inS l).2, ev, ev, star_sum]
      simp only [zpow_natCast, star_mul', star_pow, w, star_inv₀, star_star]
    simp only [term] at key
    have le : ∀ l, (star (r (w (α l))) * r (α l)).re ≤ 0 := fun l => by
      by_cases h1 : α l = α l₀
      · simp [r, h1, hw]
      · by_cases h2 : α l = w (α l₀)
        · simp [r, h2, hw, hww]
        · simp [r, h1, h2]
    have lt : (star (r (w (α l₀))) * r (α l₀)).re < 0 := by simp [r, hw]
    have hneg : (∑ l, star (r (w (α l))) * r (α l)).re < 0 := by
      rw [Complex.re_sum]
      exact Finset.sum_neg' (fun l _ => le l) ⟨l₀, Finset.mem_univ _, lt⟩
    exact absurd (Complex.nonneg_iff.mp key).1 (not_le.mpr hneg)
  · intro h k t c
    rw [roots_expand α h0]
    refine Finset.sum_nonneg fun l _ => ?_
    have hinv : star (α l) = (α l)⁻¹ := (Complex.inv_eq_conj (h l)).symm
    have : ∑ i, star (c i) * (α l)⁻¹ ^ t i = star (∑ j, c j * α l ^ t j) := by
      rw [star_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [star_mul', star_zpow₀, hinv]
    rw [this]
    exact star_mul_self_nonneg _

end Roots

/-- For a curve over a field of `q` elements, Weil showed that the count of points is
`q ^ n + 1 - ∑ ω ^ n`, for a finite set of numbers `ω`. Divide the sum by `√q ^ n`. Rule 2 holds for
these values exactly when every `ω` has size `√q`: the Riemann hypothesis for the curve. -/
theorem curve_iff {m : ℕ} (q : ℝ) (hq : 0 < q) (ω : Fin m → ℂ) (h0 : ∀ l, ω l ≠ 0) :
    (∀ (k : ℕ) (t : Fin k → ℤ) (c : Fin k → ℂ),
      0 ≤ ∑ i, ∑ j, star (c i) * c j * ∑ l, (ω l / (√q : ℂ)) ^ (t j - t i)) ↔ ∀ l, ‖ω l‖ = √q := by
  have hs : 0 < √q := Real.sqrt_pos.mpr hq
  have hc : ((√q : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hs.ne'
  rw [circle_iff (fun l => ω l / (√q : ℂ)) fun l => div_ne_zero (h0 l) hc]
  refine forall_congr' fun l => ?_
  rw [norm_div, Complex.norm_real, Real.norm_of_nonneg hs.le, div_eq_one_iff_eq hs.ne']

/-! ## Direction needs three -/

section Direction

open Matrix

/-- A question with `r` answers: records that exclude one another and leave nothing out. -/
structure Question {n r : ℕ} (P : Fin r → Matrix (Fin n) (Fin n) ℂ) : Prop where
  echo : ∀ i, (P i).conjTranspose = P i
  own : ∀ i, P i * P i = P i
  apart : ∀ i j, i ≠ j → P i * P j = 0
  whole : ∑ i, P i = 1

/-- **Two answers show no direction.** If two questions have two answers each, a loop of four answers that goes
back and forth between them has the same value run backwards, whatever the size of the record. -/
theorem two_answers_no_direction {n : ℕ} {P Q : Fin 2 → Matrix (Fin n) (Fin n) ℂ} (hP : Question P)
    (hQ : Question Q) (i j k l : Fin 2) :
    trace (P i * Q j * P k * Q l) = trace (Q l * P k * Q j * P i) := by
  by_cases hik : i = k
  · subst hik
    rw [trace_mul_comm, ← Matrix.mul_assoc, ← Matrix.mul_assoc]
  by_cases hjl : j = l
  · subst hjl
    rw [trace_mul_comm (Q j * P k * Q j) (P i), ← Matrix.mul_assoc, ← Matrix.mul_assoc]
  have other : ∀ {P : Fin 2 → Matrix (Fin n) (Fin n) ℂ}, Question P → ∀ {a b : Fin 2}, a ≠ b →
      P b = 1 - P a := by
    intro P hP a b hab
    have h := hP.whole
    rw [Fin.sum_univ_two] at h
    fin_cases a <;> fin_cases b <;> simp at hab ⊢ <;> rw [← h] <;> abel
  rw [other hP hik, other hQ hjl]
  have e1 : P i * Q j * (1 - P i) * (1 - Q j) = P i * Q j * (P i * Q j) - P i * Q j * P i := by
    have := hQ.own j
    simp only [Matrix.mul_sub, Matrix.mul_one, Matrix.sub_mul, Matrix.mul_assoc, this]
    abel
  have e2 : (1 - Q j) * (1 - P i) * Q j * P i = Q j * P i * (Q j * P i) - P i * Q j * P i := by
    have h1 := hQ.own j
    have h2 : Q j * (Q j * P i) = Q j * P i := by rw [← Matrix.mul_assoc, h1]
    simp only [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub, Matrix.mul_one, Matrix.mul_assoc, h2]
    abel
  rw [e1, e2, trace_sub, trace_sub]
  congr 1
  rw [Matrix.mul_assoc, trace_mul_comm]
  simp only [Matrix.mul_assoc]

/-- Three directions at right angles, and the squares of their lengths. -/
noncomputable def dir : Fin 3 → Fin 3 → ℂ :=
  ![![1, 1, 1], ![1, Complex.I, -1 - Complex.I], ![-1 + 2 * Complex.I, 2 - Complex.I, -1 - Complex.I]]

/-- The squares of the lengths of the three directions. -/
noncomputable def len : Fin 3 → ℂ := ![3, 4, 12]

/-- The question "which of the three directions?" -/
noncomputable def turned (i : Fin 3) : Matrix (Fin 3) (Fin 3) ℂ :=
  Matrix.of fun a b => (len i)⁻¹ * (dir i a * star (dir i b))

theorem dir_dot (i j : Fin 3) : ∑ a, star (dir i a) * dir j a = if i = j then len i else 0 := by
  rw [Fin.sum_univ_three]
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;> simp [dir, len] <;> norm_num

theorem len_ne (i : Fin 3) : len i ≠ 0 := by fin_cases i <;> simp [len]

theorem len_star (i : Fin 3) : star (len i) = len i := by
  fin_cases i <;> apply Complex.ext <;> simp [len]

theorem turned_mul (i j : Fin 3) : turned i * turned j = if i = j then turned i else 0 := by
  ext a b
  have h : (turned i * turned j) a b
      = (len i)⁻¹ * (len j)⁻¹ * dir i a * star (dir j b) * ∑ c, star (dir i c) * dir j c := by
    rw [Matrix.mul_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun c _ => ?_
    simp only [turned, Matrix.of_apply]
    ring
  rw [h, dir_dot]
  by_cases hij : i = j
  · subst hij
    have := len_ne i
    simp only [if_true, turned, Matrix.of_apply]
    field_simp
  · simp [hij]

theorem turned_question : Question turned where
  echo i := by
    ext a b
    simp only [turned, Matrix.conjTranspose_apply, Matrix.of_apply, star_mul', star_star, star_inv₀,
      len_star]
    ring
  own i := by rw [turned_mul, if_pos rfl]
  apart i j h := by rw [turned_mul, if_neg h]
  whole := by
    ext a b
    rw [Fin.sum_univ_three]
    fin_cases a <;> fin_cases b <;> apply Complex.ext <;> simp [turned, dir, len] <;> norm_num

theorem plain_question : Question fun i : Fin 3 => Matrix.single i i (1 : ℂ) where
  echo i := by simp [Matrix.conjTranspose_single]
  own i := by simp
  apart i j h := by simp [h]
  whole := by ext a b; fin_cases a <;> fin_cases b <;> simp [Fin.sum_univ_three, Matrix.single_apply]

/-- **Three answers can show a direction.** There are two questions with three answers each, and a loop
between them, whose value changes when it is run backwards. -/
theorem three_answers_direction : ∃ P Q : Fin 3 → Matrix (Fin 3) (Fin 3) ℂ, Question P ∧ Question Q ∧
    trace (P 0 * Q 0 * P 1 * Q 1) ≠ trace (Q 1 * P 1 * Q 0 * P 0) := by
  refine ⟨_, _, plain_question, turned_question, fun h => ?_⟩
  have h1 : ∀ A B : Matrix (Fin 3) (Fin 3) ℂ, trace (Matrix.single 0 0 (1 : ℂ) * A *
      Matrix.single 1 1 (1 : ℂ) * B) = A 0 1 * B 1 0 := fun A B => by
    simp [Matrix.trace, Matrix.mul_apply, Fin.sum_univ_three, Matrix.single_apply]
  have h2 : ∀ A B : Matrix (Fin 3) (Fin 3) ℂ, trace (B * Matrix.single 1 1 (1 : ℂ) * A *
      Matrix.single 0 0 (1 : ℂ)) = B 0 1 * A 1 0 := fun A B => by
    simp [Matrix.trace, Matrix.mul_apply, Fin.sum_univ_three, Matrix.single_apply]
  rw [h1, h2] at h
  have := congrArg Complex.im h
  simp [turned, dir, len] at this
  norm_num at this

end Direction

end InsideKernel.Reconstruction
