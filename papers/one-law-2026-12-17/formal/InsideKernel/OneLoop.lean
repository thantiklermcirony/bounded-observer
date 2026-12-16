import InsideKernel.Leaps

/-!
# One loop, two places to start

Why the same two readings, size and edge, work in so many fields. Let a large world be seen through a small
record. Go round the loop from the world to the record and back. Rule 1 says that a loop has no starting
point, so a loop counted from outside is the loop counted from inside.

**One polynomial**
* `signedSum_eq_coeff`: the signed sums of rule 3 are the coefficients of one polynomial, `det (1 + z A)`.
* `outside_is_inside`: a world of any size, seen through a record, has the record's own polynomial.
* `count_from_outside`: so counting from outside stops exactly at the size of the record.
* `edge_is_root`, `edge_from_outside`: the edge, where something comes back exactly as it went, is a root of
  the same polynomial, and is reached inside and outside together.
* `same_ignorance`: what the inside lacks of the whole is what the outside lacks of it.

**What outside can know of inside**
* `least_record`: whatever is seen, there is a record of the size the count gives that explains it.
* `same_table_same_record`: two smallest records that explain the same thing differ only by names.
* `same_steps_same_loops`: then every loop inside is fixed by what is seen outside.

**The rule has no rivals**
* `only_sign_rule`: weigh the ways of joining `n + 1` trips in any way at all. If the weighted sum vanishes
  for every record of size `n`, the weights are those of rule 3.
* `odds_of_the_rule`: so of all choices of plus and minus signs, two work, and they are one rule.

**Missing illusions**
* `illusion_exists`: show a record more things than it has numbers, and two different mixtures of them must
  look the same.
* `clean_share`: if what is seen tells every such pair apart by `δ`, then a share of at least `δ` of the runs
  came from something larger than the record.

**Hearing where**
* `known_places`, `unknown_places`, `unknown_places_fail`: a memory that is told where it was damaged
  survives twice the damage.
-/

namespace InsideKernel.Reconstruction

/-! ## One polynomial -/

section OnePolynomial

open Matrix Polynomial

/-- The polynomial of a loop. -/
noncomputable def loopPoly {ι : Type*} [Fintype ι] [DecidableEq ι] (A : Matrix ι ι ℂ) : ℂ[X] :=
  det (1 + (X : ℂ[X]) • A.map C)

/-- Sum over all ways of naming `k` places among `n`. Only names that are all different count, and each
choice of places is named in `k!` ways. -/
theorem sum_names {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) (k : ℕ) :
    ∑ f : Fin k → Fin n, (A.submatrix f f).det = k.factorial *
      ∑ s ∈ Finset.univ.powersetCard k, (A.submatrix (Subtype.val : s → Fin n) Subtype.val).det := by
  classical
  have zero : ∀ f : Fin k → Fin n, ¬ Function.Injective f → (A.submatrix f f).det = 0 := by
    intro f hf
    rw [Function.Injective] at hf
    push Not at hf
    obtain ⟨i, j, he, hij⟩ := hf
    exact Matrix.det_zero_of_row_eq hij (by funext b; simp only [Matrix.submatrix_apply, he])
  have only : ∑ f : Fin k → Fin n, (A.submatrix f f).det
      = ∑ f ∈ Finset.univ.filter (fun f : Fin k → Fin n => Function.Injective f), (A.submatrix f f).det := by
    symm
    refine Finset.sum_subset (Finset.filter_subset _ _) fun f _ hf => zero f ?_
    simpa using hf
  rw [only, ← Finset.sum_fiberwise_of_maps_to (t := Finset.univ.powersetCard k)
    (g := fun f : Fin k → Fin n => Finset.univ.image f), Finset.mul_sum]
  · refine Finset.sum_congr rfl fun s hs => ?_
    have hc : s.card = k := (Finset.mem_powersetCard.mp hs).2
    let e : Fin k ≃ s := (s.equivFinOfCardEq hc).symm
    have key : ∑ _π : Equiv.Perm (Fin k), (A.submatrix (Subtype.val : s → Fin n) Subtype.val).det
        = ∑ f ∈ (Finset.univ.filter fun f : Fin k → Fin n => Function.Injective f).filter
            (fun f => Finset.univ.image f = s), (A.submatrix f f).det := by
      refine Finset.sum_nbij (fun π a => (e (π a) : Fin n)) ?_ ?_ ?_ ?_
      · intro π _
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        refine ⟨fun a b h => π.injective (e.injective (Subtype.ext h)), ?_⟩
        ext x
        simp only [Finset.mem_image, Finset.mem_univ, true_and]
        constructor
        · rintro ⟨a, rfl⟩; exact (e (π a)).2
        · intro hx; exact ⟨π.symm (e.symm ⟨x, hx⟩), by simp⟩
      · intro π _ ρ _ h
        ext a
        have := congrFun h a
        exact congrArg Fin.val (e.injective (Subtype.ext this))
      · intro f hf
        have hf' : Function.Injective f ∧ Finset.univ.image f = s := by simpa using hf
        have mem : ∀ a, f a ∈ s := fun a => by
          rw [← hf'.2]; exact Finset.mem_image_of_mem f (Finset.mem_univ a)
        let g : Fin k → Fin k := fun a => e.symm ⟨f a, mem a⟩
        have hg : Function.Injective g := fun a b h => hf'.1 (by
          have := e.symm.injective h
          exact congrArg Subtype.val this)
        refine ⟨Equiv.ofBijective g (Finite.injective_iff_bijective.mp hg), by simp, ?_⟩
        funext a
        simp [g]
      · intro π _
        have : (A.submatrix (fun a => (e (π a) : Fin n)) fun a => (e (π a) : Fin n))
            = (A.submatrix (Subtype.val : s → Fin n) Subtype.val).submatrix (π.trans e) (π.trans e) := rfl
        rw [this, Matrix.det_submatrix_equiv_self]
    rw [← key, Finset.sum_const, Finset.card_univ, Fintype.card_perm, Fintype.card_fin, nsmul_eq_mul]
  · intro f hf
    have hf' : Function.Injective f := by simpa using hf
    rw [Finset.mem_powersetCard]
    exact ⟨Finset.subset_univ _, by rw [Finset.card_image_of_injective _ hf', Finset.card_univ, Fintype.card_fin]⟩

/-- **The signed sums are the coefficients of one polynomial.** Repeat one trip `k` times and add up every
way of joining, with the signs of rule 3. The result is `k!` times the coefficient of `z ^ k` in
`det (1 + z A)`. -/
theorem signedSum_eq_coeff {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) (k : ℕ) :
    signedSum trace k (fun _ => A) = k.factorial * (loopPoly A).coeff k := by
  rw [loopPoly, Matrix.coeff_det_one_add_X_smul_eq_sum_minors, ← sum_names, ← joined_eq_signedSum, joined_trace]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun f _ => ?_
  rw [← Matrix.det_transpose, Matrix.det_apply']
  rfl

/-- **Outside is inside.** `A` is how a world of any size writes on a record, `B` is how the record
answers. The loop from outside, `A * B`, and the loop from inside, `B * A`, have the same polynomial. -/
theorem outside_is_inside {m n : ℕ} (A : Matrix (Fin n) (Fin m) ℂ) (B : Matrix (Fin m) (Fin n) ℂ) :
    loopPoly (A * B) = loopPoly (B * A) := by
  have h1 : (X : ℂ[X]) • (A * B).map C = ((X : ℂ[X]) • A.map C) * B.map C := by
    rw [Matrix.map_mul, Matrix.smul_mul]
  have h2 : (X : ℂ[X]) • (B * A).map C = B.map C * ((X : ℂ[X]) • A.map C) := by
    rw [Matrix.map_mul, Matrix.mul_smul]
  rw [loopPoly, loopPoly, h1, h2, Matrix.det_one_add_mul_comm]

/-- Every signed sum agrees, whichever side it is taken from. -/
theorem same_count {m n : ℕ} (A : Matrix (Fin n) (Fin m) ℂ) (B : Matrix (Fin m) (Fin n) ℂ) (k : ℕ) :
    signedSum trace k (fun _ => A * B) = signedSum trace k (fun _ => B * A) := by
  rw [signedSum_eq_coeff, signedSum_eq_coeff, outside_is_inside]

/-- **The count from outside stops at the size of the record.** However large the world, its signed sums
vanish above the size `m` of the record it is seen through. At `m` the sum is not zero if every part of the
record is used. -/
theorem count_from_outside {m n : ℕ} (A : Matrix (Fin n) (Fin m) ℂ) (B : Matrix (Fin m) (Fin n) ℂ) :
    (∀ k, m < k → signedSum trace k (fun _ => A * B) = 0) ∧
      ((B * A).det ≠ 0 → signedSum trace m (fun _ => A * B) ≠ 0) := by
  refine ⟨fun k hk => ?_, fun h => ?_⟩
  · rw [same_count, ← joined_eq_signedSum]
    exact joined_trace_zero_of_lt hk _
  · rw [same_count]
    exact (meter_reads_size (B * A) h).1

/-- **The edge is a root of the same polynomial.** Something comes back exactly as it went out if and only
if the polynomial vanishes at `-1`. -/
theorem edge_is_root {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) :
    (loopPoly A).eval (-1) = 0 ↔ ∃ v ≠ 0, A *ᵥ v = v := by
  have h : (loopPoly A).eval (-1) = (1 - A).det := by
    rw [loopPoly, ← Polynomial.coe_evalRingHom, RingHom.map_det]
    congr 1
    ext i j
    simp [Matrix.one_apply, apply_ite, sub_eq_add_neg]
  rw [h, ← Matrix.exists_mulVec_eq_zero_iff]
  refine exists_congr fun v => and_congr_right fun _ => ?_
  rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_eq_zero, eq_comm]

/-- **The edge is reached inside and outside together.** -/
theorem edge_from_outside {m n : ℕ} (A : Matrix (Fin n) (Fin m) ℂ) (B : Matrix (Fin m) (Fin n) ℂ) :
    (∃ v ≠ 0, (A * B) *ᵥ v = v) ↔ ∃ u ≠ 0, (B * A) *ᵥ u = u := by
  rw [← edge_is_root, ← edge_is_root, outside_is_inside]

/-- **Ignorance is mutual.** Write the whole, inside and outside together, as one table `ψ`. What the inside
has of it and what the outside has of it have the same polynomial. So neither side can be surer of the
whole than the other. -/
theorem same_ignorance {inside outside : ℕ} (ψ : Matrix (Fin inside) (Fin outside) ℂ) :
    loopPoly (ψ * ψᴴ) = loopPoly (ψᴴ * ψ) :=
  outside_is_inside ψ ψᴴ

end OnePolynomial

/-! ## What outside can know of inside -/

section Names

open Matrix

variable {K : Type*} [Field K] {P F : Type*} [Fintype P] [Fintype F] [DecidableEq F]

omit [Fintype P] in
/-- **A record of the size that is counted explains everything seen.** -/
theorem least_record (T : Matrix P F K) :
    ∃ (A : Matrix P (Fin T.rank) K) (B : Matrix (Fin T.rank) F K), T = A * B := by
  classical
  let S := LinearMap.range T.mulVecLin
  have hS : Module.finrank K S = T.rank := (Matrix.finrank_range_mulVecLin T)
  let b : Module.Basis (Fin T.rank) K S := Module.finBasisOfFinrankEq K S hS
  have mem : ∀ j, T *ᵥ Pi.single j 1 ∈ S := fun j => ⟨Pi.single j 1, rfl⟩
  refine ⟨Matrix.of fun p r => (b r : P → K) p, Matrix.of fun r j => b.repr ⟨_, mem j⟩ r, ?_⟩
  ext p j
  have h := congrArg (fun s : S => (s : P → K) p) (b.sum_repr ⟨_, mem j⟩)
  simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at h
  have h0 : (T *ᵥ Pi.single j 1) p = T p j := by simp
  refine (h0.symm.trans h.symm).trans ?_
  rw [Matrix.mul_apply]
  exact Finset.sum_congr rfl fun r _ => mul_comm _ _
omit [Fintype P] [DecidableEq F] in
/-- **What is seen fixes the record, up to names.** Suppose two records of the same size explain the same
table, and neither has a part that is never written or never read. Then one is the other with its parts
renamed by `g`. -/
theorem same_table_same_record {m : ℕ} {A A' : Matrix P (Fin m) K} {B B' : Matrix (Fin m) F K}
    (h : A * B = A' * B') {L L' : Matrix (Fin m) P K} {R R' : Matrix F (Fin m) K} [Fintype P]
    (hL : L * A = 1) (hR : B * R = 1) (hL' : L' * A' = 1) (hR' : B' * R' = 1) :
    ∃ g h' : Matrix (Fin m) (Fin m) K, g * h' = 1 ∧ h' * g = 1 ∧ A' = A * g ∧ B' = h' * B := by
  have e1 : B = (L * A') * B' := by
    rw [Matrix.mul_assoc, ← h, ← Matrix.mul_assoc, hL, Matrix.one_mul]
  have e2 : B' = (L' * A) * B := by
    rw [Matrix.mul_assoc, h, ← Matrix.mul_assoc, hL', Matrix.one_mul]
  have g1 : (L * A') * (L' * A) = 1 := by
    have : (L * A') * (L' * A) * B * R = B * R := by
      rw [Matrix.mul_assoc (L * A') (L' * A) B, ← e2, ← e1]
    rwa [Matrix.mul_assoc _ B R, hR, Matrix.mul_one] at this
  refine ⟨L * A', L' * A, g1, mul_eq_one_comm.mp g1, ?_, e2⟩
  have : A' * B' * R' = A * (L * A') * B' * R' := by
    rw [Matrix.mul_assoc A (L * A') B', ← e1, h]
  rwa [Matrix.mul_assoc, hR', Matrix.mul_one, Matrix.mul_assoc _ B' R', hR', Matrix.mul_one] at this

omit [Fintype P] [DecidableEq F] in
/-- **And it fixes every loop inside.** If the two records also agree on what is seen after one more step,
`S` in one and `S'` in the other, then those steps are the same up to names. So every closed loop of the
hidden step has the same value, and neither record can be told from the other. -/
theorem same_steps_same_loops {m : ℕ} {A A' : Matrix P (Fin m) K} {B B' : Matrix (Fin m) F K}
    (h : A * B = A' * B') {L L' : Matrix (Fin m) P K} {R R' : Matrix F (Fin m) K} [Fintype P]
    (hL : L * A = 1) (hR : B * R = 1) (hL' : L' * A' = 1) (hR' : B' * R' = 1)
    {S S' : Matrix (Fin m) (Fin m) K} (hS : A * S * B = A' * S' * B') (k : ℕ) :
    trace (S' ^ k) = trace (S ^ k) := by
  obtain ⟨g, g', h1, h2, hA, hB⟩ := same_table_same_record h hL hR hL' hR'
  have e : S = g * S' * g' := by
    have h3 : L * (A * S * B) * R = L * (A' * S' * B') * R := by rw [hS]
    rw [hA, hB] at h3
    have l1 : L * (A * S * B) * R = S := by
      rw [Matrix.mul_assoc A S B, ← Matrix.mul_assoc L, hL, Matrix.one_mul, Matrix.mul_assoc, hR, Matrix.mul_one]
    have l2 : L * (A * g * S' * (g' * B)) * R = g * S' * g' := by
      rw [show A * g * S' * (g' * B) = A * (g * S' * g') * B by simp only [Matrix.mul_assoc],
        Matrix.mul_assoc A _ B, ← Matrix.mul_assoc L, hL, Matrix.one_mul, Matrix.mul_assoc _ B R, hR,
        Matrix.mul_one]
    rw [← l1, h3, l2]
  have p : ∀ k : ℕ, S ^ k = g * S' ^ k * g' := by
    intro k
    induction k with
    | zero => rw [pow_zero, pow_zero, Matrix.mul_one, h1]
    | succ k ih =>
      rw [pow_succ, ih, e, pow_succ]
      calc g * S' ^ k * g' * (g * S' * g') = g * S' ^ k * (g' * g) * S' * g' := by
            simp only [Matrix.mul_assoc]
        _ = g * (S' ^ k * S') * g' := by rw [h2]; simp only [Matrix.mul_assoc, Matrix.mul_one]
  rw [p k, Matrix.mul_assoc, Matrix.trace_mul_comm, Matrix.mul_assoc, h2, Matrix.mul_one]

end Names

/-! ## The rule has no rivals -/

section Rivals

open Matrix

/-- Trips that each go straight from one named place to another. -/
theorem side_single {n k : ℕ} (σ : Equiv.Perm (Fin k)) (p q : Fin k → Fin n) :
    side trace σ (fun i => Matrix.single (p i) (q i) (1 : ℂ)) = if (fun i => p (σ i)) = q then 1 else 0 := by
  classical
  rw [side_trace, Finset.sum_eq_single p]
  · simp only [Matrix.single_apply, true_and]
    split_ifs with h
    · exact Finset.prod_eq_one fun i _ => ite_eq_left (congrFun h i).symm
    · obtain ⟨i, hi⟩ := Function.ne_iff.mp h
      exact Finset.prod_eq_zero (Finset.mem_univ i) (ite_eq_right fun h' => hi h'.symm)
  · intro f _ hf
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hf
    exact Finset.prod_eq_zero (Finset.mem_univ i) (by
      rw [Matrix.single_apply, ite_eq_right]; exact fun h => hi h.1.symm)
  · intro h; exact absurd (Finset.mem_univ p) h

/-- Any two of `n + 1` places can be given one name while all others keep names of their own. -/
theorem one_shared_name {n : ℕ} {x y : Fin (n + 1)} (hxy : x ≠ y) :
    ∃ p : Fin (n + 1) → Fin n, ∀ a b, p a = p b ↔ a = b ∨ (a = x ∧ b = y) ∨ (a = y ∧ b = x) := by
  classical
  have hc : Fintype.card {a : Fin (n + 1) // a ≠ y} = n := by
    rw [Fintype.card_subtype_compl, Fintype.card_fin, Fintype.card_unique]; simp
  let e : {a : Fin (n + 1) // a ≠ y} ≃ Fin n := Fintype.equivFinOfCardEq hc
  let r : Fin (n + 1) → {a : Fin (n + 1) // a ≠ y} := fun a => if h : a = y then ⟨x, hxy⟩ else ⟨a, h⟩
  have r1 : (r y : Fin (n + 1)) = x := by simp [r]
  have r2 : ∀ a, a ≠ y → (r a : Fin (n + 1)) = a := fun a h => by simp [r, h]
  refine ⟨fun a => e (r a), fun a b => ?_⟩
  rw [e.apply_eq_iff_eq, Subtype.ext_iff]
  by_cases ha : a = y
  · by_cases hb : b = y
    · simp [ha, hb]
    · rw [ha, r1, r2 b hb]
      refine ⟨fun h => Or.inr (Or.inr ⟨rfl, h.symm⟩), ?_⟩
      rintro (h | h | h)
      · exact absurd h.symm hb
      · exact absurd h.2 hb
      · exact h.2.symm
  · by_cases hb : b = y
    · rw [hb, r1, r2 a ha]
      refine ⟨fun h => Or.inr (Or.inl ⟨h, rfl⟩), ?_⟩
      rintro (h | h | h)
      · exact absurd h ha
      · exact h.1
      · exact absurd h.1 ha
    · rw [r2 a ha, r2 b hb]
      refine ⟨Or.inl, ?_⟩
      rintro (h | h | h)
      · exact h
      · exact absurd h.2 hb
      · exact absurd h.1 ha
/-- **Rule 3 has no rivals.** Weigh the ways of joining `n + 1` trips in any way at all. If the weighted sum
vanishes for every record of size `n`, then the weights are the signs of rule 3, up to one overall factor.
So the rule is not one choice among many. It is the only rule of its kind. -/
theorem only_sign_rule {n : ℕ} (w : Equiv.Perm (Fin (n + 1)) → ℂ)
    (h : ∀ a : Fin (n + 1) → Matrix (Fin n) (Fin n) ℂ, ∑ σ, w σ * side trace σ a = 0)
    (σ : Equiv.Perm (Fin (n + 1))) : w σ = ((Equiv.Perm.sign σ : ℤ) : ℂ) * w 1 := by
  classical
  have flip : ∀ (τ : Equiv.Perm (Fin (n + 1))) (x y : Fin (n + 1)), x ≠ y →
      w (Equiv.swap x y * τ) = -w τ := by
    intro τ x y hxy
    obtain ⟨p, hp⟩ := one_shared_name hxy
    have h1 := h fun i => Matrix.single (p i) (p (τ i)) 1
    simp only [side_single] at h1
    have hs : ∀ σ : Equiv.Perm (Fin (n + 1)),
        (fun i => p (σ i)) = (fun i => p (τ i)) ↔ σ = τ ∨ σ = Equiv.swap x y * τ := by
      intro σ
      constructor
      · intro he
        have he' : ∀ i, p (σ i) = p (τ i) := fun i => congrFun he i
        by_cases hi : σ (τ.symm x) = x
        · left
          ext i
          rcases (hp _ _).mp (he' i) with h2 | h2 | h2
          · rw [h2]
          · -- σ i = x, so i is the place that τ sends to x
            have : i = τ.symm x := σ.injective (h2.1.trans hi.symm)
            rw [this, hi, Equiv.apply_symm_apply]
          · have h3 : i = τ.symm x := by rw [← h2.2, Equiv.symm_apply_apply]
            rw [h3, hi, Equiv.apply_symm_apply]
        · right
          have hx : σ (τ.symm x) = y := by
            rcases (hp _ _).mp (he' (τ.symm x)) with h2 | h2 | h2
            · rw [Equiv.apply_symm_apply] at h2; exact absurd h2 hi
            · exact absurd h2.1 hi
            · exact h2.1
          have hy : σ (τ.symm y) = x := by
            rcases (hp _ _).mp (he' (τ.symm y)) with h2 | h2 | h2
            · rw [Equiv.apply_symm_apply] at h2
              exact absurd (τ.symm.injective (σ.injective (hx.trans h2.symm))) hxy
            · exact h2.1
            · rw [Equiv.apply_symm_apply] at h2; exact absurd h2.2.symm hxy
          ext i
          rw [Equiv.Perm.mul_apply]
          rcases (hp _ _).mp (he' i) with h2 | h2 | h2
          · by_cases h3 : τ i = x
            · have : i = τ.symm x := by rw [← h3, Equiv.symm_apply_apply]
              exact absurd (by rw [← this, h2, h3]) hi
            · by_cases h4 : τ i = y
              · have : i = τ.symm y := by rw [← h4, Equiv.symm_apply_apply]
                rw [this, hy, Equiv.apply_symm_apply, Equiv.swap_apply_right]
              · rw [Equiv.swap_apply_of_ne_of_ne h3 h4, h2]
          · rw [h2.1, h2.2, Equiv.swap_apply_right]
          · rw [h2.1, h2.2, Equiv.swap_apply_left]
      · rintro (rfl | rfl)
        · rfl
        · funext i
          rw [Equiv.Perm.mul_apply, hp]
          by_cases h3 : τ i = x
          · rw [h3, Equiv.swap_apply_left]; exact Or.inr (Or.inr ⟨rfl, rfl⟩)
          · by_cases h4 : τ i = y
            · rw [h4, Equiv.swap_apply_right]; exact Or.inr (Or.inl ⟨rfl, rfl⟩)
            · exact Or.inl (Equiv.swap_apply_of_ne_of_ne h3 h4)
    simp only [hs, mul_ite, mul_one, mul_zero] at h1
    have hne : τ ≠ Equiv.swap x y * τ := fun h' => by
      have : Equiv.swap x y = 1 := by
        have := congrArg (· * τ⁻¹) h'
        simpa [mul_assoc] using this.symm
      exact hxy (by simpa using congrArg (fun q : Equiv.Perm (Fin (n + 1)) => q y) this)
    rw [← Finset.sum_filter, show (Finset.univ.filter fun σ : Equiv.Perm (Fin (n + 1)) =>
        σ = τ ∨ σ = Equiv.swap x y * τ) = {τ, Equiv.swap x y * τ} by ext; simp, Finset.sum_pair hne] at h1
    linear_combination h1
  induction σ using Equiv.Perm.swap_induction_on with
  | one => simp
  | swap_mul σ x y hxy ih => rw [flip σ x y hxy, ih, Equiv.Perm.sign_mul, Equiv.Perm.sign_swap hxy]; push_cast; ring

/-- **The odds of the rule.** Give each way of joining `n + 1` trips a plus or a minus. There are
`2 ^ (n + 1)!` choices. Two of them vanish on every record of size `n`: rule 3, and rule 3 with every sign
turned over. -/
theorem odds_of_the_rule (n : ℕ) :
    Nat.card {f : Equiv.Perm (Fin (n + 1)) → ℤˣ //
      ∀ a : Fin (n + 1) → Matrix (Fin n) (Fin n) ℂ, ∑ σ, ((f σ : ℤ) : ℂ) * side trace σ a = 0} = 2 ∧
    Nat.card (Equiv.Perm (Fin (n + 1)) → ℤˣ) = 2 ^ (n + 1).factorial := by
  classical
  constructor
  · have works : ∀ a : Fin (n + 1) → Matrix (Fin n) (Fin n) ℂ,
        ∑ σ : Equiv.Perm (Fin (n + 1)), ((Equiv.Perm.sign σ : ℤ) : ℂ) * side trace σ a = 0 := fun a => by
      rw [← signedSum_side, ← joined_eq_signedSum]
      exact joined_trace_zero a
    let e : {f : Equiv.Perm (Fin (n + 1)) → ℤˣ //
        ∀ a : Fin (n + 1) → Matrix (Fin n) (Fin n) ℂ, ∑ σ, ((f σ : ℤ) : ℂ) * side trace σ a = 0} ≃ ℤˣ :=
      { toFun := fun f => f.1 1
        invFun := fun u => ⟨fun σ => Equiv.Perm.sign σ * u, fun a => by
          have := works a
          simp only [Units.val_mul, Int.cast_mul, mul_right_comm _ ((u : ℤ) : ℂ)]
          rw [← Finset.sum_mul, this, zero_mul]⟩
        left_inv := fun f => by
          refine Subtype.ext (funext fun σ => ?_)
          have := only_sign_rule (fun σ => ((f.1 σ : ℤ) : ℂ)) f.2 σ
          exact Units.ext (by exact_mod_cast this.symm)
        right_inv := fun u => by simp }
    rw [Nat.card_congr e, Nat.card_eq_fintype_card, Fintype.card_units_int]
  · rw [Nat.card_eq_fintype_card, Fintype.card_fun, Fintype.card_units_int, Fintype.card_perm, Fintype.card_fin]

end Rivals

/-! ## Missing illusions -/

section Illusions

open Matrix

variable {n : ℕ}

/-- A choice by lot among `n` things. -/
def Mix (p : Fin n → ℝ) : Prop := (∀ j, 0 ≤ p j) ∧ ∑ j, p j = 1

/-- **Every small record has illusions.** Show a record more things than it has numbers. Then there are two
choices by lot, with nothing in common, that the record cannot tell apart. `B` says what each thing leaves
on the record, and `sure` says that some answer always comes. -/
theorem illusion_exists {d : ℕ} (hd : d < n) (B : Matrix (Fin d) (Fin n) ℝ) (u : Fin d → ℝ)
    (sure : ∀ j, ∑ k, u k * B k j = 1) :
    ∃ p q : Fin n → ℝ, Mix p ∧ Mix q ∧ (∀ j, p j = 0 ∨ q j = 0) ∧ B *ᵥ p = B *ᵥ q := by
  obtain ⟨x, hx, h0⟩ : ∃ x, B *ᵥ x = 0 ∧ x ≠ 0 := by
    have h : LinearMap.ker B.mulVecLin ≠ ⊥ := LinearMap.ker_ne_bot_of_finrank_lt (by simpa using hd)
    obtain ⟨x, hx, h0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot h
    exact ⟨x, by simpa using hx, h0⟩
  have sum0 : ∑ j, x j = 0 := by
    have h1 : ∑ j, x j = ∑ k, u k * (B *ᵥ x) k := by
      simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => ?_
      calc x j = (∑ k, u k * B k j) * x j := by rw [sure j, one_mul]
        _ = ∑ k, u k * (B k j * x j) := by
          rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun k _ => by ring
    rw [h1, hx]; simp
  have split : ∀ j, max (x j) 0 - max (-x j) 0 = x j := fun j => by
    rcases le_total 0 (x j) with h | h
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  set s := ∑ j, max (x j) 0 with hs
  have hs' : ∑ j, max (-x j) 0 = s := by
    have h1 : ∑ j, (max (x j) 0 - max (-x j) 0) = 0 := by
      rw [Finset.sum_congr rfl fun j _ => split j, sum0]
    rw [Finset.sum_sub_distrib] at h1
    linarith
  have pos : 0 < s := by
    obtain ⟨j, hj⟩ := Function.ne_iff.mp h0
    have h1 : 0 ≤ s := Finset.sum_nonneg fun j _ => le_max_right _ _
    refine lt_of_le_of_ne h1 fun h => hj ?_
    have z1 : max (x j) 0 = 0 := (Finset.sum_eq_zero_iff_of_nonneg fun j _ => le_max_right _ _).mp
      h.symm j (Finset.mem_univ j)
    have z2 : max (-x j) 0 = 0 := (Finset.sum_eq_zero_iff_of_nonneg fun j _ => le_max_right _ _).mp
      (hs'.trans h.symm) j (Finset.mem_univ j)
    have := split j
    rw [z1, z2] at this
    simpa using this.symm
  refine ⟨fun j => max (x j) 0 / s, fun j => max (-x j) 0 / s, ⟨fun j => ?_, ?_⟩, ⟨fun j => ?_, ?_⟩,
    fun j => ?_, ?_⟩
  · exact div_nonneg (le_max_right _ _) pos.le
  · rw [← Finset.sum_div, ← hs, div_self pos.ne']
  · exact div_nonneg (le_max_right _ _) pos.le
  · rw [← Finset.sum_div, hs', div_self pos.ne']
  · rcases le_total 0 (x j) with h | h
    · right
      have h1 : max (-x j) 0 = 0 := max_eq_right (by linarith)
      simp only [h1, zero_div]
    · left
      have h1 : max (x j) 0 = 0 := max_eq_right h
      simp only [h1, zero_div]
  · have e : (fun j => max (x j) 0 / s) = (fun j => max (-x j) 0 / s) + (1 / s) • x := by
      funext j
      have h1 : max (x j) 0 = max (-x j) 0 + x j := by linarith [split j]
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      rw [h1]
      ring
    rw [e, Matrix.mulVec_add, Matrix.mulVec_smul, hx, smul_zero, add_zero]

/-- **The share that cannot be clean.** Say a share `1 - ε` of the runs closes on a record of `d` numbers,
and nothing at all is assumed about the other runs. If what is seen, `T`, tells every pair of choices by lot
apart by at least `δ`, then `ε` is at least `δ`. So the size of a missing illusion is a floor on the share
of runs that needed something more, whatever that was. -/
theorem clean_share {d r : ℕ} (hd : d < n) (A : Matrix (Fin r) (Fin d) ℝ) (B : Matrix (Fin d) (Fin n) ℝ)
    (u : Fin d → ℝ) (sure : ∀ j, ∑ k, u k * B k j = 1) (T other : Matrix (Fin r) (Fin n) ℝ)
    (chance : ∀ i j, 0 ≤ other i j ∧ other i j ≤ 1) {ε δ : ℝ} (hε : 0 ≤ ε)
    (seen : T = (1 - ε) • (A * B) + ε • other)
    (tells : ∀ p q, Mix p → Mix q → (∀ j, p j = 0 ∨ q j = 0) →
      ∃ i, δ ≤ |(T *ᵥ p) i - (T *ᵥ q) i|) : δ ≤ ε := by
  obtain ⟨p, q, hp, hq, hpq, h⟩ := illusion_exists hd B u sure
  obtain ⟨i, hi⟩ := tells p q hp hq hpq
  have bound : ∀ p, Mix p → 0 ≤ (other *ᵥ p) i ∧ (other *ᵥ p) i ≤ 1 := fun p hp => by
    simp only [Matrix.mulVec, dotProduct]
    refine ⟨Finset.sum_nonneg fun j _ => mul_nonneg (chance i j).1 (hp.1 j), ?_⟩
    calc ∑ j, other i j * p j ≤ ∑ j, 1 * p j :=
          Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (chance i j).2 (hp.1 j)
      _ = 1 := by simp only [one_mul]; exact hp.2
  have e : (T *ᵥ p) i - (T *ᵥ q) i = ε * ((other *ᵥ p) i - (other *ᵥ q) i) := by
    rw [seen]
    simp only [Matrix.add_mulVec, Matrix.smul_mulVec, ← Matrix.mulVec_mulVec, h, Pi.add_apply, Pi.smul_apply,
      smul_eq_mul]
    ring
  rw [e, abs_mul, abs_of_nonneg hε] at hi
  have h1 := bound p hp
  have h2 := bound q hq
  have h3 : |(other *ᵥ p) i - (other *ᵥ q) i| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  exact hi.trans (by nlinarith [abs_nonneg ((other *ᵥ p) i - (other *ᵥ q) i)])

end Illusions

/-! ## Hearing where -/

section Where

variable {n : ℕ} {S : Type*} [DecidableEq S]

/-- A memory keeps its words at least `d` places apart. -/
def Apart (d : ℕ) (memory : Set (Fin n → S)) : Prop :=
  ∀ x ∈ memory, ∀ y ∈ memory, x ≠ y → d ≤ hammingDist x y

/-- **Told where.** If fewer than `d` places are damaged, and the memory is told which, then what is left
still fixes the word. -/
theorem known_places {d : ℕ} {memory : Set (Fin n → S)} (h : Apart d memory) (damaged : Finset (Fin n))
    (hl : damaged.card < d) {x y : Fin n → S} (hx : x ∈ memory) (hy : y ∈ memory)
    (same : ∀ i ∉ damaged, x i = y i) : x = y := by
  by_contra hne
  have h1 := h x hx y hy hne
  have h2 : hammingDist x y ≤ damaged.card := by
    refine Finset.card_le_card fun i hi => ?_
    by_contra hi'
    exact (Finset.mem_filter.mp hi).2 (same i hi')
  omega

/-- **Not told where.** Then only damage to fewer than half as many places is sure to be mended. -/
theorem unknown_places {d t : ℕ} (ht : 2 * t < d) {memory : Set (Fin n → S)} (h : Apart d memory)
    {x y z : Fin n → S} (hx : x ∈ memory) (hy : y ∈ memory) (h1 : hammingDist x z ≤ t)
    (h2 : hammingDist y z ≤ t) : x = y := by
  by_contra hne
  have h3 := h x hx y hy hne
  have h4 := hammingDist_triangle_right x y z
  omega

/-- **No cleverness gets round it.** Two words no more than `2 t` apart can be damaged in `t` places each
and come out the same. -/
theorem unknown_places_fail {t : ℕ} (x y : Fin n → S) (h : hammingDist x y ≤ 2 * t) :
    ∃ z, hammingDist x z ≤ t ∧ hammingDist y z ≤ t := by
  classical
  set D := Finset.univ.filter fun i => x i ≠ y i with hD
  have hc : D.card ≤ 2 * t := h
  obtain ⟨E, hE, hcard⟩ := Finset.exists_subset_card_eq (Nat.div_le_self D.card 2)
  refine ⟨fun i => if i ∈ E then y i else x i, ?_, ?_⟩
  · have : hammingDist x (fun i => if i ∈ E then y i else x i) ≤ E.card := by
      refine Finset.card_le_card fun i hi => ?_
      by_contra hi'
      exact (Finset.mem_filter.mp hi).2 (by simp [hi'])
    omega
  · have : hammingDist y (fun i => if i ∈ E then y i else x i) ≤ (D \ E).card := by
      refine Finset.card_le_card fun i hi => ?_
      have h1 := (Finset.mem_filter.mp hi).2
      by_cases hi' : i ∈ E
      · simp [hi'] at h1
      · simp only [hi', ite_false] at h1
        exact Finset.mem_sdiff.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ i, fun h => h1 h.symm⟩, hi'⟩
    rw [Finset.card_sdiff_of_subset hE] at this
    omega

end Where

end InsideKernel.Reconstruction
