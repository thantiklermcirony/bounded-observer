import InsideKernel.Tensor

/-!
# Any number of records

Any finite number of undivided records with non-commuting readings are held together (`HeldAll`):
none disturbs another, and the whole equals its overlaps. Then the whole is their tensor product over
the complex numbers (`HeldAll.tensor_rule`), and it is undivided in its turn. Nothing is assumed about
independence, or about what happens when some of the records are left out.

`held_all_exists` shows that the premises can be met for every number of records.
-/

namespace InsideKernel.Reconstruction

section Together

variable {C : Type*} [Ring C]

/-- One member from each record, joined in order. -/
def together {n : ℕ} (a : Fin n → C) : C := (List.ofFn a).prod

theorem together_zero (a : Fin 0 → C) : together a = 1 := by simp [together]

theorem together_succ {n : ℕ} (a : Fin (n + 1) → C) :
    together a = a 0 * together fun i => a i.succ := by simp [together, List.ofFn_succ]

theorem together_comm {n : ℕ} (a : Fin n → C) (x : C) (h : ∀ i, x * a i = a i * x) :
    x * together a = together a * x := by
  induction n with
  | zero => simp [together_zero]
  | succ n ih =>
    rw [together_succ, ← mul_assoc, h 0, mul_assoc, ih _ fun i => h i.succ, mul_assoc]

theorem together_split {n : ℕ} (a : Fin n → C) (h : ∀ i j, i ≠ j → a i * a j = a j * a i)
    (i : Fin n) : together a = a i * together (Function.update a i 1) := by
  induction n with
  | zero => exact i.elim0
  | succ n ih =>
    rw [together_succ a, together_succ (Function.update a i 1)]
    refine Fin.cases ?_ (fun k => ?_) i
    · have : (fun j : Fin n => Function.update a 0 1 j.succ) = fun j => a j.succ := by
        funext j; exact Function.update_of_ne (Fin.succ_ne_zero j) _ _
      rw [this, Function.update_self, one_mul]
    · have : (fun j : Fin n => Function.update a k.succ 1 j.succ)
          = Function.update (fun j => a j.succ) k 1 := by
        funext j
        by_cases hj : j = k
        · subst hj; simp
        · rw [Function.update_of_ne hj, Function.update_of_ne fun h' => hj (Fin.succ_injective _ h')]
      rw [this, Function.update_of_ne (Fin.succ_ne_zero k).symm,
        ih _ (fun i j hij => h _ _ fun h' => hij (Fin.succ_injective _ h')) k, ← mul_assoc, ← mul_assoc,
        h 0 k.succ (Fin.succ_ne_zero k).symm]

theorem together_mul {n : ℕ} (a b : Fin n → C) (h : ∀ i j, i ≠ j → a i * b j = b j * a i) :
    together a * together b = together fun i => a i * b i := by
  induction n with
  | zero => simp [together_zero]
  | succ n ih =>
    rw [together_succ a, together_succ b, together_succ fun i => a i * b i,
      ← ih _ _ fun i j hij => h _ _ fun h' => hij (Fin.succ_injective _ h')]
    have := together_comm (fun i : Fin n => a i.succ) (b 0)
      fun i => (h i.succ 0 (Fin.succ_ne_zero i)).symm
    calc a 0 * together (fun i : Fin n => a i.succ) * (b 0 * together fun i : Fin n => b i.succ)
        = a 0 * (together (fun i : Fin n => a i.succ) * b 0) * together fun i : Fin n => b i.succ := by
          simp only [mul_assoc]
      _ = _ := by rw [← this]; simp only [mul_assoc]

theorem together_star [StarRing C] {n : ℕ} (a : Fin n → C)
    (h : ∀ i j, i ≠ j → a i * a j = a j * a i) (s : ∀ i, star (a i) = a i) :
    star (together a) = together a := by
  induction n with
  | zero => simp [together_zero]
  | succ n ih =>
    rw [together_succ, star_mul, s 0, ih _ (fun i j hij => h _ _ fun h' => hij (Fin.succ_injective _ h'))
      fun i => s i.succ]
    exact (together_comm _ _ fun i => h 0 i.succ (Fin.succ_ne_zero i).symm).symm

end Together

section Many

variable {C : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C]

/-- The complex value of a trip, with staying put counted as one. -/
noncomputable def value (S : C →ₗ[ℝ] ℝ) (J : C) : C →ₗ[ℝ] ℂ where
  toFun c := ((S c : ℂ) - Complex.I * (S (J * c) : ℂ)) / (S 1 : ℂ)
  map_add' x y := by rw [mul_add, map_add, map_add]; push_cast; ring
  map_smul' r x := by
    rw [mul_smul_comm, map_smul, map_smul, smul_eq_mul, smul_eq_mul, RingHom.id_apply,
      Complex.real_smul]
    push_cast; ring

theorem value_apply (S : C →ₗ[ℝ] ℝ) (J c : C) :
    value S J c = ((S c : ℂ) - Complex.I * (S (J * c) : ℂ)) / (S 1 : ℂ) := rfl

theorem value_turn (S : C →ₗ[ℝ] ℝ) {J : C} (JJ : J * J = -1) (c : C) :
    value S J (J * c) = Complex.I * value S J c := by
  rw [value_apply, value_apply, ← mul_assoc, JJ, neg_one_mul, map_neg]
  push_cast
  linear_combination (S (J * c) : ℂ) / (S 1 : ℂ) * Complex.I_sq

/-- Values of commuting parts multiply, one part at a time. -/
theorem together_value {K : Type*} [CommRing K] (f : C → K) (P : C → Prop) {n : ℕ}
    (A : Fin n → StarSubalgebra ℝ C)
    (comm : ∀ i j, i ≠ j → ∀ a ∈ A i, ∀ b ∈ A j, a * b = b * a) (a : Fin n → C) (ha : ∀ i, a i ∈ A i)
    (step : ∀ i b, P b → (∀ x ∈ A i, x * b = b * x) → P (a i * b) ∧ f (a i * b) = f (a i) * f b)
    (z : C) (hz : P z) (cz : ∀ i, ∀ x ∈ A i, x * z = z * x) :
    P (together a * z) ∧ f (together a * z) = (∏ i, f (a i)) * f z := by
  induction n with
  | zero => simpa [together_zero] using hz
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih (fun i => A i.succ)
      (fun i j hij => comm _ _ fun h' => hij (Fin.succ_injective _ h')) (fun i => a i.succ)
      (fun i => ha i.succ) (fun i => step i.succ) fun i => cz i.succ
    obtain ⟨h3, h4⟩ := step 0 _ h1 fun x hx => by
      rw [← mul_assoc, together_comm _ x fun i => comm 0 i.succ (Fin.succ_ne_zero i).symm x hx _
        (ha i.succ), mul_assoc, cz 0 x hx, mul_assoc]
    rw [together_succ, mul_assoc]
    exact ⟨h3, by rw [h4, h2, Fin.prod_univ_succ, mul_assoc]⟩

/-- Any finite number of records held together: the rules with real numbers, no record disturbing
another, and a whole that equals its overlaps. -/
structure HeldAll (S : C →ₗ[ℝ] ℝ) {n : ℕ} (A : Fin n → StarSubalgebra ℝ C) : Prop where
  cyc : ∀ a b, S (a * b) = S (b * a)
  echo : ∀ a, S (star a) = S a
  pos : ∀ a, a ≠ 0 → 0 < S (star a * a)
  comm : ∀ i j, i ≠ j → ∀ a ∈ A i, ∀ b ∈ A j, a * b = b * a
  overlaps : ∀ c, star c = c →
    c ∈ Submodule.span ℝ {x | ∃ a : Fin n → C, (∀ i, a i ∈ A i ∧ star (a i) = a i) ∧ x = together a}

/-- Everything that a record does not disturb. -/
abbrev Rest (A : StarSubalgebra ℝ C) : StarSubalgebra ℝ C := StarSubalgebra.centralizer ℝ (A : Set C)

theorem mem_rest {A : StarSubalgebra ℝ C} {z : C} : z ∈ Rest A ↔ ∀ x ∈ A, x * z = z * x := by
  rw [StarSubalgebra.mem_centralizer_iff]
  exact ⟨fun h x hx => (h x hx).1, fun h x hx => ⟨h x hx, h _ (star_mem hx)⟩⟩

variable {S : C →ₗ[ℝ] ℝ} {n : ℕ} {A : Fin n → StarSubalgebra ℝ C}

/-- Each record is held together with everything it does not disturb, and independently of it. -/
theorem HeldAll.rest [FiniteDimensional ℝ C] (H : HeldAll S A) (hU : ∀ i, Undivided (A i))
    (i : Fin n) : Joint S (A i) (Rest (A i)) := by
  refine Held.joint ⟨H.cyc, H.echo, H.pos, fun a ha b hb => mem_rest.mp hb a ha, fun c hc => ?_⟩ (hU i)
  refine Submodule.span_mono ?_ (H.overlaps c hc)
  rintro _ ⟨a, ha, rfl⟩
  have cm : ∀ i j, i ≠ j → a i * a j = a j * a i := fun i j hij =>
    H.comm i j hij _ (ha i).1 _ (ha j).1
  refine ⟨a i, (ha i).1, together (Function.update a i 1), mem_rest.mpr fun x hx => ?_, (ha i).2, ?_,
    together_split a cm i⟩
  · refine together_comm _ x fun j => ?_
    by_cases hj : j = i
    · subst hj; simp
    · rw [Function.update_of_ne hj]; exact H.comm i j (Ne.symm hj) x hx _ (ha j).1
  · refine together_star _ (fun j k hjk => ?_) fun j => ?_
    · by_cases hj : j = i
      · subst hj; simp
      · by_cases hk : k = i
        · subst hk; simp
        · rw [Function.update_of_ne hj, Function.update_of_ne hk]; exact cm j k hjk
    · by_cases hj : j = i
      · subst hj; simp
      · rw [Function.update_of_ne hj]; exact (ha j).2

/-- **The whole is undivided.** A reading that no record disturbs is only a number. -/
theorem HeldAll.undivided [FiniteDimensional ℝ C] (H : HeldAll S A) (hU : ∀ i, Undivided (A i))
    {z : C} (sz : star z = z) (cz : ∀ i, ∀ x ∈ A i, x * z = z * x) : ∃ r : ℝ, z = r • (1 : C) := by
  by_cases one0 : (1 : C) = 0
  · exact ⟨0, by rw [← mul_one z, one0, mul_zero, smul_zero]⟩
  have S1 : S 1 ≠ 0 := by
    have := H.pos 1 one0
    rw [star_one, one_mul] at this; exact this.ne'
  refine ⟨S z / S 1, ?_⟩
  obtain ⟨d, hd⟩ : ∃ d, d = z - (S z / S 1) • (1 : C) := ⟨_, rfl⟩
  have sd : star d = d := by rw [hd, star_sub, sz, star_smul, star_one, star_trivial]
  have Sd : S d = 0 := by rw [hd, map_sub, map_smul, smul_eq_mul, div_mul_cancel₀ _ S1, sub_self]
  have cd : ∀ i, ∀ x ∈ A i, x * d = d * x := fun i x hx => by
    rw [hd, mul_sub, sub_mul, cz i x hx, mul_smul_comm, smul_mul_assoc, mul_one, one_mul]
  have all : ∀ c ∈ Submodule.span ℝ {x | ∃ a : Fin n → C, (∀ i, a i ∈ A i ∧ star (a i) = a i) ∧
      x = together a}, S (c * d) = 0 := by
    intro c hc
    induction hc using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨a, ha, rfl⟩ := hx
      have := (together_value (fun c => S c / S 1) (fun c => star c = c) A H.comm a (fun i => (ha i).1)
        (fun i b hb cb => ⟨by rw [star_mul, hb, (ha i).2, cb _ (ha i).1], by
          have := (H.rest hU i).indep _ (ha i).1 b (mem_rest.mpr cb) (ha i).2 hb
          field_simp; exact this⟩) d sd cd).2
      simp only [Sd, zero_div, mul_zero] at this
      exact (div_eq_zero_iff.mp this).resolve_right S1
    | zero => simp
    | add x y _ _ hx hy => rw [add_mul, map_add, hx, hy, add_zero]
    | smul r x _ hx => rw [smul_mul_assoc, map_smul, hx, smul_zero]
  have d0 : d = 0 := by
    by_contra h
    have := H.pos d h
    rw [sd, all d (H.overlaps d sd)] at this
    exact lt_irrefl _ this
  rw [hd] at d0
  exact sub_eq_zero.mp d0

/-- Everything in a record is a reading plus `J` times a reading. -/
theorem parts {A : StarSubalgebra ℝ C} {J : C} (hJ : J ∈ A) (JJ : J * J = -1) (sJ : star J = -J)
    (ctr : ∀ c, J * c = c * J) {x : C} (hx : x ∈ A) :
    ∃ s ∈ A, ∃ t ∈ A, star s = s ∧ star t = t ∧ x = s + J * t := by
  refine ⟨(2⁻¹ : ℝ) • (x + star x), SMulMemClass.smul_mem _ (add_mem hx (star_mem hx)),
    (2⁻¹ : ℝ) • (J * (star x - x)),
    SMulMemClass.smul_mem _ (mul_mem hJ (sub_mem (star_mem hx) hx)), ?_, ?_, ?_⟩
  · rw [star_smul, star_add, star_star, star_trivial, add_comm]
  · rw [star_smul, star_mul, star_sub, star_star, sJ, star_trivial, mul_neg, ← ctr, ← mul_neg, neg_sub]
  · rw [mul_smul_comm, ← mul_assoc, JJ, neg_one_mul, neg_sub, ← smul_add, add_add_sub_cancel,
      ← two_smul ℝ x, smul_smul]
    norm_num

/-- Complex values of two records that share `J` multiply. -/
theorem Joint.value_mul {A B : StarSubalgebra ℝ C} (H : Joint S A B) {J : C} (hA : J ∈ A) (hB : J ∈ B)
    (JJ : J * J = -1) (sJ : star J = -J) (ctr : ∀ c, J * c = c * J) (S1 : S 1 ≠ 0) {a b : C}
    (ha : a ∈ A) (hb : b ∈ B) : value S J (a * b) = value S J a * value S J b := by
  have flat : ∀ c : C, star c = c → S (J * c) = 0 := fun c hc => by
    have := H.echo (J * c)
    rw [star_mul, sJ, hc, mul_neg, map_neg, ← ctr c] at this
    linarith
  have S1' : (S 1 : ℂ) ≠ 0 := by exact_mod_cast S1
  have real : ∀ s ∈ A, ∀ t ∈ B, star s = s → star t = t →
      value S J (s * t) = value S J s * value S J t := fun s hs t ht ss st => by
    have e : star (s * t) = s * t := by rw [star_mul, ss, st, H.comm s hs t ht]
    have h : (S (s * t) : ℂ) * S 1 = S s * S t := by exact_mod_cast H.indep s hs t ht ss st
    rw [value_apply, value_apply, value_apply, flat _ e, flat s ss, flat t st]
    field_simp
    simpa using h
  obtain ⟨s, hs, s', hs', ss, ss', rfl⟩ := parts hA JJ sJ ctr ha
  obtain ⟨t, ht, t', ht', st, st', rfl⟩ := parts hB JJ sJ ctr hb
  have e : (s + J * s') * (t + J * t') = s * t + J * (s * t') + J * (s' * t) + J * (J * (s' * t')) := by
    have e1 : s * (J * t') = J * (s * t') := by rw [← mul_assoc, ← ctr s, mul_assoc]
    have e2 : J * s' * (J * t') = J * (J * (s' * t')) := by
      rw [mul_assoc, ← mul_assoc s', ← ctr s', mul_assoc]
    rw [add_mul, mul_add, mul_add, e1, e2, mul_assoc J s' t]; abel
  rw [e]
  simp only [map_add, value_turn S JJ, real s hs t ht ss st, real s hs t' ht' ss st',
    real s' hs' t ht ss' st, real s' hs' t' ht' ss' st']
  ring

/-- **How any number of records combine.** Two or more undivided records with non-commuting readings,
none disturbing another and with the whole equal to its overlaps, form the tensor product over the
complex numbers. -/
theorem HeldAll.tensor_rule [FiniteDimensional ℝ C] (H : HeldAll S A) (hn : 2 ≤ n)
    (hA : ∀ i, NonClassical (A i)) (hU : ∀ i, Undivided (A i)) :
    ∃ J : C, (∀ i, J ∈ A i) ∧ J * J = -1 ∧ star J = -J ∧ (∀ c, J * c = c * J) ∧
      -- every joint trip is a combination of local ones, one from each record
      (∀ c, c ∈ Submodule.span ℝ {x | ∃ a : Fin n → C, (∀ i, a i ∈ A i) ∧ x = together a}) ∧
      -- values multiply as complex numbers
      (∀ a : Fin n → C, (∀ i, a i ∈ A i) → value S J (together a) = ∏ i, value S J (a i)) ∧
      -- there is no relation beyond the local ones
      ∀ (m : Fin n → ℕ) (e : ∀ i, Fin (m i) → C), (∀ i k, e i k ∈ A i) →
        (∀ i (u v : Fin (m i) → ℝ), ∑ k, (u k • e i k + v k • (J * e i k)) = 0 →
          ∀ k, u k = 0 ∧ v k = 0) →
        ∀ u v : (∀ i, Fin (m i)) → ℝ,
          ∑ k, (u k • together (fun i => e i (k i)) + v k • (J * together fun i => e i (k i))) = 0 →
          ∀ k, u k = 0 ∧ v k = 0 := by
  haveI : Nontrivial (Fin n) := Fin.nontrivial_iff_two_le.mpr hn
  have R := H.rest hU
  have hR : ∀ i, NonClassical (Rest (A i)) := fun i => by
    obtain ⟨j, hj⟩ := exists_ne i
    obtain ⟨a, ha, b, hb, h⟩ := hA j
    exact ⟨a, mem_rest.mpr fun x hx => H.comm i j hj.symm x hx a ha, b,
      mem_rest.mpr fun x hx => H.comm i j hj.symm x hx b hb, h⟩
  have one0 : (1 : C) ≠ 0 := fun h => by
    obtain ⟨a, _, b, _, _, _, hne⟩ := hA ⟨0, by omega⟩
    exact hne (by rw [← mul_one (a * b), ← mul_one (b * a), h, mul_zero, mul_zero])
  have S1 : S 1 ≠ 0 := by
    have := H.pos 1 one0
    rw [star_one, one_mul] at this; exact this.ne'
  have S1' : (S 1 : ℂ) ≠ 0 := by exact_mod_cast S1
  -- each record has an imaginary unit, and it commutes with the whole
  have units : ∀ i, ∃ J ∈ A i, J * J = -1 ∧ star J = -J ∧ ∀ c, J * c = c * J := fun i => by
    obtain ⟨J, hJ, JJ, sJ, cJ, -, -⟩ := (R i).complex (hA i) (hR i) (hU i)
    exact ⟨J, hJ, JJ, sJ, (R i).central hJ JJ sJ cJ (hA i) (hU i)⟩
  obtain ⟨o, -⟩ := exists_ne (⟨0, by omega⟩ : Fin n)
  obtain ⟨J, hJo, JJ, sJ, ctr⟩ := units o
  have hJ : ∀ i, J ∈ A i := fun i => by
    obtain ⟨K, hK, KK, sK, cK⟩ := units i
    obtain ⟨r, hr⟩ := H.undivided hU (z := K * J) (by rw [star_mul, sK, sJ, neg_mul_neg, cK]) fun j x _ => by
      rw [← mul_assoc, ← cK x, mul_assoc, ← ctr x, mul_assoc]
    have h : K * (K * J) = -J := by rw [← mul_assoc, KK, neg_one_mul]
    rw [hr, mul_smul_comm, mul_one] at h
    have : J = (-r) • K := by rw [neg_smul, h, neg_neg]
    rw [this]; exact SMulMemClass.smul_mem _ hK
  have vals : ∀ a : Fin n → C, (∀ i, a i ∈ A i) → value S J (together a) = ∏ i, value S J (a i) := by
    intro a ha
    have v1 : value S J 1 = 1 := by
      have SJ : S J = 0 := by
        have := H.echo J
        rw [sJ, map_neg] at this; linarith
      rw [value_apply, mul_one, SJ]; field_simp; simp
    have := (together_value (value S J) (fun _ => True) A H.comm a ha (fun i b _ cb => ⟨trivial,
      (R i).value_mul (hJ i) (mem_rest.mpr fun x _ => (ctr x).symm) JJ sJ ctr S1 (ha i)
        (mem_rest.mpr cb)⟩) 1 trivial fun i x _ => by rw [mul_one, one_mul]).2
    rwa [mul_one, v1, mul_one] at this
  refine ⟨J, hJ, JJ, sJ, ctr, fun c => ?_, vals, ?_⟩
  · have low : ∀ x, star x = x → x ∈ Submodule.span ℝ {x | ∃ a : Fin n → C, (∀ i, a i ∈ A i) ∧
        x = together a} := fun x hx => Submodule.span_mono
      (by rintro _ ⟨a, ha, h⟩; exact ⟨a, fun i => (ha i).1, h⟩) (H.overlaps x hx)
    have turn : ∀ x ∈ Submodule.span ℝ {x | ∃ a : Fin n → C, (∀ i, a i ∈ A i) ∧ x = together a},
        J * x ∈ Submodule.span ℝ {x | ∃ a : Fin n → C, (∀ i, a i ∈ A i) ∧ x = together a} := by
      intro x hx
      induction hx using Submodule.span_induction with
      | mem x hx =>
        obtain ⟨a, ha, rfl⟩ := hx
        have hm : ∀ i, Function.update a o (J * a o) i ∈ A i := fun i => by
          by_cases hi : i = o
          · subst hi; rw [Function.update_self]; exact mul_mem (hJ i) (ha i)
          · rw [Function.update_of_ne hi]; exact ha i
        refine Submodule.subset_span ⟨Function.update a o (J * a o), hm, ?_⟩
        rw [together_split a (fun i j hij => H.comm i j hij _ (ha i) _ (ha j)) o,
          together_split _ (fun i j hij => H.comm i j hij _ (hm i) _ (hm j)) o, Function.update_self,
          Function.update_idem, mul_assoc]
      | zero => simp
      | add x y _ _ hx hy => rw [mul_add]; exact Submodule.add_mem _ hx hy
      | smul r x _ hx => rw [mul_smul_comm]; exact Submodule.smul_mem _ _ hx
    obtain ⟨s, -, t, -, ss, st, rfl⟩ :=
      parts (A := (⊤ : StarSubalgebra ℝ C)) trivial JJ sJ ctr (x := c) trivial
    exact Submodule.add_mem _ (low s ss) (turn t (low t st))
  · intro m e he hind u v h0 j
    -- a question in each record that picks out one member
    have dual : ∀ i, ∃ f ∈ A i, ∀ k, value S J (f * e i k) = if k = j i then (S 1 : ℂ)⁻¹ else 0 := by
      intro i
      have hli : LinearIndependent ℝ (Sum.elim (e i) fun k => J * e i k) := by
        rw [Fintype.linearIndependent_iff]
        intro g hg
        rw [Fintype.sum_sum_type, ← Finset.sum_add_distrib] at hg
        have := hind i (fun k => g (Sum.inl k)) (fun k => g (Sum.inr k)) hg
        rintro (k | k)
        · exact (this k).1
        · exact (this k).2
      obtain ⟨g, hg⟩ := LinearMap.exists_extend ((Finsupp.lapply (Sum.inl (j i))).comp hli.repr)
      have hg' : ∀ q, g (Sum.elim (e i) (fun k => J * e i k) q)
          = if q = Sum.inl (j i) then (1 : ℝ) else 0 := fun q => by
        have h := LinearMap.congr_fun hg ⟨_, Submodule.subset_span ⟨q, rfl⟩⟩
        refine h.trans ?_
        rw [LinearMap.comp_apply, hli.repr_eq_single q _ rfl, Finsupp.lapply_apply,
          Finsupp.single_apply]
      obtain ⟨f, hf, key⟩ := (R i).riesz (A i).toSubalgebra.toSubmodule
        (fun x hx => star_mem (s := A i) hx) g
      refine ⟨f, hf, fun k => ?_⟩
      have k1 : S (f * e i k) = if k = j i then 1 else 0 := by
        rw [key _ (he i k)]; simpa using hg' (Sum.inl k)
      have k2 : S (J * (f * e i k)) = 0 := by
        have hm : J * e i k ∈ A i := mul_mem (hJ i) (he i k)
        rw [← mul_assoc, ctr f, mul_assoc, key _ hm]
        simpa using hg' (Sum.inr k)
      rw [value_apply, k1, k2]
      split_ifs <;> simp
    choose f hf hfe using dual
    have pick : ∀ k : ∀ i, Fin (m i), value S J (together f * together fun i => e i (k i))
        = if k = j then (S 1 : ℂ)⁻¹ ^ n else 0 := fun k => by
      rw [together_mul _ _ fun i i' hi => H.comm i i' hi _ (hf i) _ (he i' _),
        vals _ fun i => mul_mem (hf i) (he i _)]
      simp only [hfe]
      split_ifs with h
      · subst h; simp
      · obtain ⟨i, hi⟩ := Function.ne_iff.mp h
        exact Finset.prod_eq_zero (Finset.mem_univ i) (if_neg hi)
    have h1 := congrArg (fun c => value S J (together f * c)) h0
    simp only [Finset.mul_sum, mul_add, mul_smul_comm, mul_zero, map_sum, map_add, map_smul,
      map_zero] at h1
    have e2 : ∀ k : ∀ i, Fin (m i), value S J (together f * (J * together fun i => e i (k i)))
        = Complex.I * value S J (together f * together fun i => e i (k i)) := fun k => by
      rw [← mul_assoc, ← ctr, mul_assoc, value_turn S JJ]
    simp only [e2, pick] at h1
    rw [Finset.sum_eq_single j (fun k _ hk => by simp [hk]) (by simp)] at h1
    simp only [if_true, Complex.real_smul] at h1
    have h2 : ((u j : ℂ) + v j * Complex.I) * (S 1 : ℂ)⁻¹ ^ n = 0 := by linear_combination h1
    have h3 := (mul_eq_zero.mp h2).resolve_right (pow_ne_zero _ (inv_ne_zero S1'))
    exact ⟨by simpa using congrArg Complex.re h3, by simpa using congrArg Complex.im h3⟩

end Many

/-! ## The premises can be met, for every number of records -/

section Examples

open Matrix Kronecker
open scoped ComplexOrder

variable (α : Type) [Fintype α] [DecidableEq α]

/-- A new two-level record beside what is already there. -/
noncomputable def newcomer : Matrix (Fin 2) (Fin 2) ℂ →⋆ₐ[ℝ] Matrix (Fin 2 × α) (Fin 2 × α) ℂ where
  toFun x := x ⊗ₖ 1
  map_one' := Matrix.one_kronecker_one
  map_mul' x y := by rw [← Matrix.mul_kronecker_mul, one_mul]
  map_zero' := Matrix.zero_kronecker _
  map_add' x y := Matrix.add_kronecker _ _ _
  commutes' r := by
    rw [Algebra.algebraMap_eq_smul_one, Algebra.algebraMap_eq_smul_one, Matrix.smul_kronecker,
      Matrix.one_kronecker_one]
  map_star' x := by
    change xᴴ ⊗ₖ 1 = (x ⊗ₖ 1)ᴴ
    rw [Matrix.conjTranspose_kronecker, Matrix.conjTranspose_one]

/-- What was there before the new record came. -/
noncomputable def earlier : Matrix α α ℂ →⋆ₐ[ℝ] Matrix (Fin 2 × α) (Fin 2 × α) ℂ where
  toFun x := 1 ⊗ₖ x
  map_one' := Matrix.one_kronecker_one
  map_mul' x y := by rw [← Matrix.mul_kronecker_mul, one_mul]
  map_zero' := Matrix.kronecker_zero _
  map_add' x y := Matrix.kronecker_add _ _ _
  commutes' r := by
    rw [Algebra.algebraMap_eq_smul_one, Algebra.algebraMap_eq_smul_one, Matrix.kronecker_smul,
      Matrix.one_kronecker_one]
  map_star' x := by
    change 1 ⊗ₖ xᴴ = (1 ⊗ₖ x)ᴴ
    rw [Matrix.conjTranspose_kronecker, Matrix.conjTranspose_one]

variable {α}

theorem newcomer_mul_earlier (x : Matrix (Fin 2) (Fin 2) ℂ) (y : Matrix α α ℂ) :
    newcomer α x * earlier α y = x ⊗ₖ y := by
  change (x ⊗ₖ 1) * (1 ⊗ₖ y) = _
  rw [← Matrix.mul_kronecker_mul, mul_one, one_mul]

theorem earlier_mul_newcomer (x : Matrix (Fin 2) (Fin 2) ℂ) (y : Matrix α α ℂ) :
    earlier α y * newcomer α x = x ⊗ₖ y := by
  change (1 ⊗ₖ y) * (x ⊗ₖ 1) = _
  rw [← Matrix.mul_kronecker_mul, mul_one, one_mul]

theorem newcomer_inj [Nonempty α] : Function.Injective (newcomer α) := fun x y h => by
  obtain ⟨o⟩ := ‹Nonempty α›
  ext i j
  have := congrFun (congrFun h (i, o)) (j, o)
  simpa [newcomer] using this

theorem earlier_inj : Function.Injective (earlier α) := fun x y h => by
  ext i j
  have := congrFun (congrFun h (0, i)) (0, j)
  simpa [earlier] using this

variable (α) in
/-- The real part of the trace. -/
noncomputable def realTrace : Matrix α α ℂ →ₗ[ℝ] ℝ :=
  Complex.reLm.comp ((Matrix.traceLinearMap α ℂ ℂ).restrictScalars ℝ)

theorem together_map {C D : Type*} [Ring C] [Ring D] {F : Type*} [FunLike F C D]
    [MonoidHomClass F C D] (f : F) {n : ℕ} (a : Fin n → C) :
    f (together a) = together fun i => f (a i) := by
  rw [together, together, map_list_prod, List.map_ofFn]; rfl

theorem nonclassical_map {C D : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C] [Ring D]
    [Algebra ℝ D] [StarRing D] [StarModule ℝ D] (f : C →⋆ₐ[ℝ] D) (hf : Function.Injective f)
    {A : StarSubalgebra ℝ C} (h : NonClassical A) : NonClassical (A.map f) := by
  obtain ⟨a, ha, b, hb, sa, sb, hne⟩ := h
  refine ⟨f a, ⟨a, ha, rfl⟩, f b, ⟨b, hb, rfl⟩, by rw [← map_star, sa], by rw [← map_star, sb],
    fun h => hne (hf ?_)⟩
  rw [map_mul, map_mul, h]

theorem undivided_map {C D : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C] [Ring D]
    [Algebra ℝ D] [StarRing D] [StarModule ℝ D] (f : C →⋆ₐ[ℝ] D) (hf : Function.Injective f)
    {A : StarSubalgebra ℝ C} (h : Undivided A) : Undivided (A.map f) := by
  intro z hz sz cz
  obtain ⟨y, hy, rfl⟩ := StarSubalgebra.mem_map.mp hz
  obtain ⟨r, hr⟩ := h y hy (hf (by rw [map_star]; exact sz)) fun a ha => hf (by
    rw [map_mul, map_mul]; exact cz _ (StarSubalgebra.mem_map.mpr ⟨a, ha, rfl⟩))
  exact ⟨r, by rw [hr, map_smul, map_one]⟩

theorem overlap_step (x : Matrix (Fin 2) (Fin 2) ℂ) (y : Matrix α α ℂ) :
    x ⊗ₖ y + (x ⊗ₖ y)ᴴ ∈ Submodule.span ℝ {c : Matrix (Fin 2 × α) (Fin 2 × α) ℂ |
      ∃ u w, uᴴ = u ∧ wᴴ = w ∧ c = u ⊗ₖ w} := by
  have self : ∀ {β : Type} (u : Matrix β β ℂ), (u + uᴴ)ᴴ = u + uᴴ := fun u => by
    rw [conjTranspose_add, conjTranspose_conjTranspose, add_comm]
  have self' : ∀ {β : Type} (u : Matrix β β ℂ),
      (Complex.I • (u - uᴴ))ᴴ = Complex.I • (u - uᴴ) := fun u => by
    rw [conjTranspose_smul, conjTranspose_sub, conjTranspose_conjTranspose, Complex.star_def,
      Complex.conj_I, neg_smul, ← smul_neg, neg_sub]
  have e : x ⊗ₖ y + (x ⊗ₖ y)ᴴ = (2⁻¹ : ℝ) • ((x + xᴴ) ⊗ₖ (y + yᴴ)
      - (Complex.I • (x - xᴴ)) ⊗ₖ (Complex.I • (y - yᴴ))) := by
    ext ⟨i, k⟩ ⟨j, l⟩
    simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, kroneckerMap_apply,
      conjTranspose_apply, star_mul', smul_eq_mul, Complex.real_smul]
    push_cast
    linear_combination (2⁻¹ * (x i j - star (x j i)) * (y k l - star (y l k))) * Complex.I_sq
  rw [e]
  exact Submodule.smul_mem _ _ (Submodule.sub_mem _ (Submodule.subset_span ⟨_, _, self x, self y, rfl⟩)
    (Submodule.subset_span ⟨_, _, self' x, self' y, rfl⟩))

/-- A new two-level record can always be held beside the earlier ones. -/
theorem HeldAll.add_one {n : ℕ} {A : Fin n → StarSubalgebra ℝ (Matrix α α ℂ)}
    (H : HeldAll (realTrace α) A) :
    HeldAll (realTrace (Fin 2 × α)) (Fin.cons ((⊤ : StarSubalgebra ℝ _).map (newcomer α))
      fun i => (A i).map (earlier α) : Fin (n + 1) → StarSubalgebra ℝ _) where
  cyc a b := congrArg Complex.re (Matrix.trace_mul_comm a b)
  echo a := by
    change (Matrix.trace aᴴ).re = _
    rw [Matrix.trace_conjTranspose]; exact Complex.conj_re _
  pos a ha := by
    have h := Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self a).trace_nonneg
    refine lt_of_le_of_ne h.1 fun h0 => ha ?_
    exact Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp (Complex.ext h0.symm h.2.symm)
  comm i j := by
    refine Fin.cases ?_ (fun i => ?_) i <;> refine Fin.cases ?_ (fun j => ?_) j
    · intro h; exact absurd rfl h
    · rintro - _ ⟨x, -, rfl⟩ _ ⟨y, -, rfl⟩
      exact (newcomer_mul_earlier x y).trans (earlier_mul_newcomer x y).symm
    · rintro - _ ⟨y, -, rfl⟩ _ ⟨x, -, rfl⟩
      exact (earlier_mul_newcomer x y).trans (newcomer_mul_earlier x y).symm
    · rintro h _ ⟨x, hx, rfl⟩ _ ⟨y, hy, rfl⟩
      have := H.comm i j (fun h' => h (congrArg _ h')) x hx y hy
      exact (map_mul (earlier α) x y).symm.trans ((congrArg _ this).trans (map_mul (earlier α) y x))
  overlaps c hc := by
    have all : ∀ c : Matrix (Fin 2 × α) (Fin 2 × α) ℂ, c + cᴴ ∈ Submodule.span ℝ
        {c : Matrix (Fin 2 × α) (Fin 2 × α) ℂ | ∃ u w, uᴴ = u ∧ wᴴ = w ∧ c = u ⊗ₖ w} := by
      intro c
      induction c using Matrix.induction_on' with
      | h_zero => simp
      | h_add p q hp hq =>
        rw [conjTranspose_add, add_add_add_comm]; exact Submodule.add_mem _ hp hq
      | h_std_basis i j z =>
        have : (Matrix.single i j z : Matrix (Fin 2 × α) (Fin 2 × α) ℂ)
            = Matrix.single i.1 j.1 z ⊗ₖ Matrix.single i.2 j.2 1 := by
          rw [Matrix.single_kronecker_single, mul_one]
        rw [this]; exact overlap_step _ _
    have hc' : cᴴ = c := hc
    have h := Submodule.smul_mem _ (2⁻¹ : ℝ) (all c)
    rw [hc', ← two_smul ℝ c, smul_smul, inv_mul_cancel₀ two_ne_zero, one_smul] at h
    refine Submodule.span_le.mpr ?_ h
    rintro _ ⟨u, w, hu, hw, rfl⟩
    rw [← newcomer_mul_earlier]
    change newcomer α u * earlier α w ∈ Submodule.span ℝ _
    have hs := H.overlaps w hw
    clear hw
    induction hs using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨a, ha, rfl⟩ := hx
      refine Submodule.subset_span ⟨Fin.cons (newcomer α u) fun i => earlier α (a i), fun i => ?_, ?_⟩
      · refine Fin.cases ?_ (fun i => ?_) i
        · exact ⟨⟨u, trivial, rfl⟩, by
            change star (newcomer α u) = newcomer α u
            rw [← map_star]; exact congrArg _ hu⟩
        · exact ⟨⟨a i, (ha i).1, rfl⟩, by
            change star (earlier α (a i)) = earlier α (a i)
            rw [← map_star, (ha i).2]⟩
      · rw [together_succ]
        exact congrArg (newcomer α u * ·) (together_map (earlier α) a)
    | zero => simp
    | add x y _ _ hx hy => rw [map_add, mul_add]; exact Submodule.add_mem _ hx hy
    | smul r x _ hx => rw [map_smul, mul_smul_comm]; exact Submodule.smul_mem _ _ hx

/-- **The premises can be met by any number of records.** -/
theorem held_all_exists (n : ℕ) : ∃ (α : Type) (_ : Fintype α) (_ : DecidableEq α) (_ : Nonempty α)
    (A : Fin n → StarSubalgebra ℝ (Matrix α α ℂ)), HeldAll (realTrace α) A ∧
      (∀ i, NonClassical (A i)) ∧ ∀ i, Undivided (A i) := by
  induction n with
  | zero =>
    refine ⟨Unit, inferInstance, inferInstance, inferInstance, Fin.elim0, ?_, fun i => i.elim0,
      fun i => i.elim0⟩
    refine ⟨fun a b => congrArg Complex.re (Matrix.trace_mul_comm a b), fun a => ?_, fun a ha => ?_,
      fun i => i.elim0, fun c hc => ?_⟩
    · change (Matrix.trace aᴴ).re = _
      rw [Matrix.trace_conjTranspose]; exact Complex.conj_re _
    · have h := Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self a).trace_nonneg
      refine lt_of_le_of_ne h.1 fun h0 => ha ?_
      exact Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp (Complex.ext h0.symm h.2.symm)
    · have hi : (c () ()).im = 0 := by
        have := congrArg Complex.im (congrFun (congrFun hc ()) ())
        change (star (c () ())).im = _ at this
        rw [Complex.star_def, Complex.conj_im] at this; linarith
      have : c = (c () ()).re • together (Fin.elim0 : Fin 0 → Matrix Unit Unit ℂ) := by
        rw [together_zero]
        ext i j
        have h : c i j = ((c () ()).re : ℂ) := Complex.ext rfl (by simpa using hi)
        simpa using h
      rw [this]
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨_, fun i => i.elim0, rfl⟩)
  | succ n ih =>
    obtain ⟨α, _, _, _, A, H, hA, hU⟩ := ih
    refine ⟨Fin 2 × α, inferInstance, inferInstance, inferInstance, _, H.add_one, fun i => ?_,
      fun i => ?_⟩
    · refine Fin.cases ?_ (fun i => ?_) i
      · obtain ⟨X, Z, hX, hZ, h⟩ := two_readings
        exact nonclassical_map (newcomer α) newcomer_inj ⟨X, trivial, Z, trivial, hX, hZ, h⟩
      · exact nonclassical_map (earlier α) earlier_inj (hA i)
    · refine Fin.cases ?_ (fun i => ?_) i
      · refine undivided_map (newcomer α) newcomer_inj fun x _ sx cx => ?_
        obtain ⟨r, hr⟩ := pair_undivided (left x) ⟨x, rfl⟩
          (by rw [← map_star]; exact congrArg left sx) (by
            rintro _ ⟨y, rfl⟩
            exact (map_mul left x y).symm.trans ((congrArg left (cx y trivial)).trans (map_mul left y x)))
        exact ⟨r, left_inj (by rw [map_smul, map_one]; exact hr)⟩
      · exact undivided_map (earlier α) earlier_inj (hU i)

end Examples

end InsideKernel.Reconstruction
