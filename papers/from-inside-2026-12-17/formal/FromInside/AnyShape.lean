import FromInside.Larger

/-!
# A space of any shape

`Larger.lean` speaks of places in one row. Here the places may lie to each other as you like. A *shape* says which doors each place has and where each of them leads, and nothing else: no distances, no directions, no number of dimensions. There is one record at each door of each place. In each tick all the records at a place meet, and anything may happen there. Then each goes through its door. I stay at one place and ask there, from `h` ticks before the middle of a note to `h` ticks after it. The *ball* of this note is made of the places at most `h` doors away.

* My questions never leave the ball, whatever happens (`my_questions_never_leave`).
* In almost every web they fill it, whatever the shape (`in_almost_every_space`). Then what is left for others is just the outside (`the_outside_is_for_others`).
* The reason is that two looks are enough (`two_looks`). A new place shows me one of its doors in two ways: as it comes to me, and as I have left it. If what happens there mixes all a little, then these two give away everything that is at the place. So there is one law that tells all: if the same thing happens at every place and at every tick, and it is the right one, then it is so in each shape, at each place and for each note (`one_law_that_tells_all`). And almost every law is of this kind (`for_almost_every_law`).
* If all only pass by and nothing happens between them, I learn of what comes by and of nothing else (`only_what_comes_by`). That is at most one record for each door and tick. So as soon as the ball has more places than a row would have, something in it stays hidden (`passing_by_is_enough_only_in_a_row`).

* Two who look leave each other alone, whatever happens, if their balls have no place in common (`far_away_is_left_alone`). If both fill their balls, then they disturb each other exactly if the balls touch. So how many doors are between them can be read from their notes alone (`how_far_you_are`).

That only what happens next door reaches a place in one tick is how quantum cellular automata on graphs are made, and each evolution of that kind is built from happenings at places (Arrighi, Nesme and Werner, 2007, 0711.3975). That questions which cannot reach each other do not disturb each other is the old rule of fields (Haag and Kastler, 1964). That the places can be found from what commutes or from the spectrum is asked by Cotler, Penington and Ranard (2017, 1702.06142). We have not found the statements here in this form.

**What is not shown.** The shape is put in, with as many doors at each place (some of them may be walls). It is the same at each tick, and so is what happens at each place. That the ticks are the same for all places is put in too. *Can be asked* is said of all that can be made out of my questions, as if the same moment could be had again and again. *Almost every* is said of nearness, not of chances.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator Pointwise Kronecker

namespace InsideKernel.AnyShape

open MyLine Almost Meetings Larger

/-! ## Two looks are enough -/

section Two

/-- All mixed with all, a little. -/
noncomputable def mix (n : Type*) [Fintype n] [DecidableEq n] : Matrix n n ℂ := of fun i j => (if i = j then 1 else 0) + (Complex.I - 1) / Fintype.card n

theorem mix_not_zero {n : Type*} [Fintype n] [DecidableEq n] (i j : n) : mix n i j ≠ 0 := fun h => by
  have N : (Fintype.card n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Fintype.card_pos_iff.mpr ⟨i⟩).ne'
  have := congrArg Complex.im h
  rw [mix, of_apply, Complex.add_im, apply_ite Complex.im, ← Complex.ofReal_natCast, Complex.div_ofReal_im] at this
  simp at this
  exact N (by exact_mod_cast this)

theorem mix_mem (n : Type*) [Fintype n] [DecidableEq n] : mix n ∈ unitary (Matrix n n ℂ) := by
  refine mem_unitaryGroup_iff.mpr ?_
  ext i j
  have N : (Fintype.card n : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Fintype.card_pos_iff.mpr ⟨i⟩).ne'
  set c : ℂ := (Complex.I - 1) / Fintype.card n with hc
  have hs : star c = (-Complex.I - 1) / Fintype.card n := by rw [hc]; simp
  have zero : star c + c + Fintype.card n * (c * star c) = 0 := by
    rw [hs, hc]; field_simp; ring_nf; rw [Complex.I_sq]; ring
  have term : ∀ k, mix n i k * star (mix n) k j = (if i = k then if j = k then (1 : ℂ) else 0 else 0) + (if i = k then star c else 0) + (if j = k then c else 0) + c * star c := fun k => by
    change ((if i = k then 1 else 0) + c) * star ((if j = k then 1 else 0) + c) = _
    rw [star_add]
    split_ifs <;> simp <;> ring
  rw [Matrix.mul_apply, Finset.sum_congr rfl fun k _ => term k, Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_add_distrib]
  simp only [Finset.sum_ite_eq, Finset.mem_univ, ite_true, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  rw [Matrix.one_apply, add_assoc, add_assoc, ← add_assoc (star c), zero, add_zero]
  exact if_congr eq_comm rfl rfl

/-- There are as many phases as you like. -/
theorem phases (R : Type*) [Finite R] : ∃ θ : R → ℂ, Function.Injective θ ∧ ∀ r, θ r * star (θ r) = 1 := by
  have : Fintype R := Fintype.ofFinite R
  have inf : Infinite (Set.Ico (0 : ℝ) (2 * Real.pi)) := (Set.Ico_infinite (by positivity)).to_subtype
  let t : R → Set.Ico (0 : ℝ) (2 * Real.pi) := fun r => Infinite.natEmbedding _ (Fintype.equivFin R r : ℕ)
  have ht : Function.Injective t := fun r s h => (Fintype.equivFin R).injective (Fin.ext ((Infinite.natEmbedding _).injective h))
  refine ⟨fun r => (Circle.exp (t r) : ℂ), fun r s h => ht (Subtype.ext (Circle.exp_injOn_Ico (a := 0) (b := 2 * Real.pi) (by simp) (t r).2 (t s).2 (Circle.ext h))), fun r => ?_⟩
  have := Complex.mul_conj (Circle.exp (t r) : ℂ); rw [Circle.normSq_coe] at this; simpa using this

variable {R κ : Type*} [Fintype R] [DecidableEq R] [Fintype κ] [DecidableEq κ]

/-- What leaves one record alone is about the rest. -/
theorem about_the_rest [Nonempty κ] {z : Matrix (R × κ) (R × κ) ℂ} (c : ∀ m : Matrix κ κ ℂ, ((1 : Matrix R R ℂ) ⊗ₖ m) * z = z * ((1 : Matrix R R ℂ) ⊗ₖ m)) : ∃ y : Matrix R R ℂ, z = y ⊗ₖ (1 : Matrix κ κ ℂ) := by
  obtain ⟨o⟩ := ‹Nonempty κ›
  have left : ∀ (a b : κ) (r : R) (a' : κ) (s : R) (b' : κ), (((1 : Matrix R R ℂ) ⊗ₖ single a b (1 : ℂ)) * z) (r, a') (s, b') = if a = a' then z (r, b) (s, b') else 0 := fun a b r a' s b' => by
    rw [Matrix.mul_apply, Finset.sum_eq_single (r, b)]
    · simp [kroneckerMap_apply, single_apply]
    · rintro ⟨t, d⟩ _ h
      rw [kroneckerMap_apply, single_apply, Matrix.one_apply]
      split_ifs with h1 h2
      · exact absurd (show ((t, d) : R × κ) = (r, b) from Prod.ext h1.symm h2.2.symm) h
      all_goals simp
    · simp
  have right : ∀ (a b : κ) (r : R) (a' : κ) (s : R) (b' : κ), (z * ((1 : Matrix R R ℂ) ⊗ₖ single a b (1 : ℂ))) (r, a') (s, b') = if b = b' then z (r, a') (s, a) else 0 := fun a b r a' s b' => by
    rw [Matrix.mul_apply, Finset.sum_eq_single (s, a)]
    · simp [kroneckerMap_apply, single_apply]
    · rintro ⟨t, d⟩ _ h
      rw [kroneckerMap_apply, single_apply, Matrix.one_apply]
      split_ifs with h1 h2
      · exact absurd (show ((t, d) : R × κ) = (s, a) from Prod.ext h1 h2.1.symm) h
      all_goals simp
    · simp
  have key : ∀ (a b : κ) (r : R) (a' : κ) (s : R) (b' : κ), (if a = a' then z (r, b) (s, b') else 0) = if b = b' then z (r, a') (s, a) else 0 := fun a b r a' s b' => by rw [← left, ← right, c]
  refine ⟨of fun r s => z (r, o) (s, o), ?_⟩
  ext ⟨r, a⟩ ⟨s, b⟩
  rw [kroneckerMap_apply, of_apply, Matrix.one_apply]
  split_ifs with h
  · subst h
    have := key o a r o s a
    rw [ite_eq_left rfl, ite_eq_left rfl] at this
    rw [mul_one, this]
  · have := key b b r a s b
    rw [ite_eq_right (Ne.symm h), ite_eq_left rfl] at this
    rw [mul_zero, this]

/-- **Two looks are enough.** There is something that can happen between one record and all the rest, such that the one record, looked at before it and after it, gives away everything about all of them. -/
theorem two_looks_pair [Nontrivial κ] [Nonempty R] : ∃ G ∈ unitary (Matrix (R × κ) (R × κ) ℂ), ∀ z : Matrix (R × κ) (R × κ) ℂ, (∀ m : Matrix κ κ ℂ, ((1 : Matrix R R ℂ) ⊗ₖ m) * z = z * ((1 : Matrix R R ℂ) ⊗ₖ m)) →
    (∀ m : Matrix κ κ ℂ, G * ((1 : Matrix R R ℂ) ⊗ₖ m) * star G * z = z * (G * ((1 : Matrix R R ℂ) ⊗ₖ m) * star G)) → ∃ c : ℂ, z = c • (1 : Matrix (R × κ) (R × κ) ℂ) := by
  obtain ⟨a0, a1, a01⟩ := exists_pair_ne κ
  obtain ⟨θ, inj, unit⟩ := phases R
  let D : Matrix R R ℂ := diagonal θ
  have hD : D ∈ unitary (Matrix R R ℂ) := mem_unitaryGroup_iff.mpr (by
    change diagonal θ * star (diagonal θ) = 1
    rw [star_eq_conjTranspose, diagonal_conjTranspose, diagonal_mul_diagonal, ← diagonal_one]; congr 1; exact funext unit)
  let A : κ → Matrix R R ℂ := fun a => if a = a1 then D else 1
  let B : κ → Matrix R R ℂ := fun a => if a = a1 then mix R else 1
  have blocks : ∀ C : κ → Matrix R R ℂ, (∀ a, C a ∈ unitary (Matrix R R ℂ)) → blockDiagonal C ∈ unitary (Matrix (R × κ) (R × κ) ℂ) := fun C hC => mem_unitaryGroup_iff.mpr (by
    rw [star_eq_conjTranspose, blockDiagonal_conjTranspose, ← blockDiagonal_mul, ← blockDiagonal_one]; congr 1; exact funext fun a => mem_unitaryGroup_iff.mp (hC a))
  have hA : ∀ a, A a ∈ unitary (Matrix R R ℂ) := fun a => by simp only [A]; split_ifs; exacts [hD, one_mem _]
  have hB : ∀ a, B a ∈ unitary (Matrix R R ℂ) := fun a => by simp only [B]; split_ifs; exacts [mix_mem R, one_mem _]
  let G : Matrix (R × κ) (R × κ) ℂ := blockDiagonal B * ((1 : Matrix R R ℂ) ⊗ₖ mix κ) * blockDiagonal A
  have hG : G ∈ unitary (Matrix (R × κ) (R × κ) ℂ) := mul_mem (mul_mem (blocks B hB) (kronecker_mem_unitary (one_mem _) (mix_mem κ))) (blocks A hA)
  have entry : ∀ r a s b, G (r, a) (s, b) = mix κ a b * (B a * A b) r s := fun r a s b => by
    change (blockDiagonal B * ((1 : Matrix R R ℂ) ⊗ₖ mix κ) * blockDiagonal A) (r, a) (s, b) = _
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Matrix.mul_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Finset.sum_eq_single b (fun d _ hd => by rw [blockDiagonal_apply_ne _ _ _ hd, mul_zero]) (by simp), blockDiagonal_apply_eq, Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_eq_single t]
    · rw [Finset.sum_eq_single a (fun d _ hd => by rw [blockDiagonal_apply_ne _ _ _ hd.symm, zero_mul]) (by simp), blockDiagonal_apply_eq, kroneckerMap_apply, Matrix.one_apply_eq]; ring
    · intro d _ hd
      exact Finset.sum_eq_zero fun e _ => by rw [kroneckerMap_apply, Matrix.one_apply_ne hd]; ring
    · simp
  clear_value G
  refine ⟨G, hG, fun z c1 c2 => ?_⟩
  have GG : star G * G = 1 := Unitary.star_mul_self_of_mem hG
  have GG' : G * star G = 1 := Unitary.mul_star_self_of_mem hG
  obtain ⟨y, hy⟩ := about_the_rest c1
  obtain ⟨y', hy'⟩ := about_the_rest (z := star G * z * G) fun m => by
    have := congrArg (fun x => star G * x * G) (c2 m)
    simp only at this
    calc _ = (star G * G) * ((1 : Matrix R R ℂ) ⊗ₖ m) * (star G * z * G) := by rw [GG, one_mul]
      _ = star G * (G * ((1 : Matrix R R ℂ) ⊗ₖ m) * star G * z) * G := by simp only [mul_assoc]
      _ = _ := this
      _ = (star G * z * G) * ((1 : Matrix R R ℂ) ⊗ₖ m) * (star G * G) := by simp only [mul_assoc]
      _ = _ := by rw [GG, mul_one]
  have e : z * G = G * (y' ⊗ₖ (1 : Matrix κ κ ℂ)) := by rw [← hy', ← mul_assoc, ← mul_assoc, GG', one_mul]
  rw [hy] at e
  have block : ∀ a b, y * (B a * A b) = B a * A b * y' := fun a b => by
    ext r s
    have := congrFun (congrFun e (r, a)) (s, b)
    rw [Matrix.mul_apply, Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_prod_type] at this
    have l : ∀ t, ∑ d, (y ⊗ₖ (1 : Matrix κ κ ℂ)) (r, a) (t, d) * G (t, d) (s, b) = mix κ a b * (y r t * (B a * A b) t s) := fun t => by
      rw [Finset.sum_eq_single a (fun d _ hd => by rw [kroneckerMap_apply, Matrix.one_apply_ne hd.symm]; ring) (by simp), kroneckerMap_apply, Matrix.one_apply_eq, entry]; ring
    have r' : ∀ t, ∑ d, G (r, a) (t, d) * (y' ⊗ₖ (1 : Matrix κ κ ℂ)) (t, d) (s, b) = mix κ a b * ((B a * A b) r t * y' t s) := fun t => by
      rw [Finset.sum_eq_single b (fun d _ hd => by rw [kroneckerMap_apply, Matrix.one_apply_ne hd]; ring) (by simp), kroneckerMap_apply, Matrix.one_apply_eq, entry]; ring
    rw [Finset.sum_congr rfl fun t _ => l t, Finset.sum_congr rfl fun t _ => r' t, ← Finset.mul_sum, ← Finset.mul_sum] at this
    rw [Matrix.mul_apply, Matrix.mul_apply]; exact mul_left_cancel₀ (mix_not_zero a b) this
  have A0 : A a0 = 1 := ite_eq_right a01
  have A1 : A a1 = D := ite_eq_left rfl
  have B0 : B a0 = 1 := ite_eq_right a01
  have B1 : B a1 = mix R := ite_eq_left rfl
  have same : y = y' := by have := block a0 a0; rwa [A0, B0, one_mul, mul_one, one_mul] at this
  have d1 : y * D = D * y := by have := block a0 a1; rwa [A1, B0, one_mul, ← same] at this
  have d2 : y * mix R = mix R * y := by have := block a1 a0; rwa [A0, B1, mul_one, ← same] at this
  have off : ∀ r s, r ≠ s → y r s = 0 := fun r s h => by
    have := congrFun (congrFun d1 r) s
    change (y * diagonal θ) r s = (diagonal θ * y) r s at this
    rw [mul_diagonal, diagonal_mul] at this
    have : y r s * (θ s - θ r) = 0 := by rw [mul_sub, this]; ring
    exact (mul_eq_zero.mp this).resolve_right (sub_ne_zero.mpr fun q => h (inj q).symm)
  have eq : ∀ r s, y r r = y s s := fun r s => by
    have := congrFun (congrFun d2 r) s
    rw [Matrix.mul_apply, Matrix.mul_apply, Finset.sum_eq_single r (fun t _ ht => by rw [off r t ht.symm, zero_mul]) (by simp), Finset.sum_eq_single s (fun t _ ht => by rw [off t s ht, mul_zero]) (by simp), mul_comm] at this
    exact mul_left_cancel₀ (mix_not_zero r s) this
  obtain ⟨o⟩ := ‹Nonempty R›
  refine ⟨y o o, ?_⟩
  have : y = y o o • (1 : Matrix R R ℂ) := by
    ext r s
    rw [Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
    split_ifs with h
    · subst h; rw [mul_one]; exact eq r o
    · rw [mul_zero]; exact off r s h
  rw [hy, this, smul_kronecker, one_kronecker_one]; simp

/-- The same for one record among any number of records. -/
theorem two_looks {K : Type*} [Fintype K] [DecidableEq K] [Nonempty κ] (k : K) : ∃ G : unitary (Matrix (K → κ) (K → κ) ℂ), Asked {q | ∃ m, q = site k m ∨ q = (G : Matrix (K → κ) (K → κ) ℂ) * site k m * star (G : Matrix (K → κ) (K → κ) ℂ)} = ⊤ := by
  rcases subsingleton_or_nontrivial κ with sub | non
  · refine ⟨1, (nothing_hidden_iff _).mpr fun h _ => ?_⟩
    obtain ⟨o⟩ := ‹Nonempty κ›
    refine ⟨h (fun _ => o) fun _ => o, ?_⟩
    ext f g
    rw [Subsingleton.elim f fun _ => o, Subsingleton.elim g fun _ => o]; simp
  · let e : (K → κ) ≃ ({j // j ≠ k} → κ) × κ := (Equiv.funSplitAt k κ).trans (Equiv.prodComm _ _)
    have one : ∀ m : Matrix κ κ ℂ, site k m = ((1 : Matrix ({j // j ≠ k} → κ) ({j // j ≠ k} → κ) ℂ) ⊗ₖ m).submatrix e e := fun m => by
      ext f g
      have h : (∀ j, j ≠ k → f j = g j) ↔ (e f).1 = (e g).1 := ⟨fun h => funext fun j => h j j.2, fun h j hj => congrFun h ⟨j, hj⟩⟩
      rw [submatrix_apply, kroneckerMap_apply, Matrix.one_apply, ite_mul, one_mul, zero_mul]
      exact if_congr h rfl rfl
    obtain ⟨G, hG, two⟩ := two_looks_pair (R := {j // j ≠ k} → κ) (κ := κ)
    have su : star (G.submatrix e e) = (star G).submatrix e e := rfl
    refine ⟨⟨G.submatrix e e, mem_unitaryGroup_iff.mpr (by rw [su, submatrix_mul_equiv, Unitary.mul_star_self_of_mem hG, submatrix_one_equiv])⟩, (nothing_hidden_iff _).mpr fun h hh => ?_⟩
    have back : ∀ x : Matrix (({j // j ≠ k} → κ) × κ) (({j // j ≠ k} → κ) × κ) ℂ, x.submatrix e e * h = h * x.submatrix e e → x * h.submatrix e.symm e.symm = h.submatrix e.symm e.symm * x := fun x hx => by
      have hs : h = (h.submatrix e.symm e.symm).submatrix e e := by simp
      rw [hs, submatrix_mul_equiv, submatrix_mul_equiv] at hx
      have := congrArg (fun y => y.submatrix e.symm e.symm) hx
      simpa using this
    have mem := (StarSubalgebra.mem_centralizer_iff ℂ).mp hh
    obtain ⟨c, hc⟩ := two (h.submatrix e.symm e.symm) (fun m => back _ (by rw [← one]; exact (mem _ ⟨m, Or.inl rfl⟩).1)) fun m => back _ (by
      have := (mem _ ⟨m, Or.inr rfl⟩).1
      change G.submatrix e e * site k m * star (G.submatrix e e) * h = h * (G.submatrix e e * site k m * star (G.submatrix e e)) at this
      rwa [su, one, submatrix_mul_equiv, submatrix_mul_equiv] at this)
    refine ⟨c, ?_⟩
    have : h = (c • (1 : Matrix (({j // j ≠ k} → κ) × κ) (({j // j ≠ k} → κ) × κ) ℂ)).submatrix e e := by rw [← hc]; simp
    rw [this]; ext f g; simp [Matrix.one_apply]

/-- What is almost everywhere so for each of a few questions is almost everywhere so for all of them at once. -/
theorem all_at_once {Y I : Type*} [TopologicalSpace Y] [Finite I] {V : I → Set Y} (h : ∀ i, IsOpen (V i) ∧ Dense (V i)) : IsOpen (⋂ i, V i) ∧ Dense (⋂ i, V i) := by
  classical
  have := Fintype.ofFinite I
  refine ⟨isOpen_iInter_of_finite fun i => (h i).1, ?_⟩
  have : ∀ F : Finset I, Dense (⋂ i ∈ F, V i) := fun F => by
    induction F using Finset.induction_on with
    | empty => simp
    | insert a F _ ih => rw [Finset.set_biInter_insert]; exact (h a).2.inter_of_isOpen_left ih (h a).1
  simpa using this Finset.univ

/-- **One thing for all doors.** There is something that can happen at a place such that each single record there, looked at before and after, gives away everything. -/
theorem two_looks_at_any_door {K : Type*} [Fintype K] [DecidableEq K] [Nonempty κ] : ∃ G : unitary (Matrix (K → κ) (K → κ) ℂ), ∀ k : K, Asked {q | ∃ m, q = site k m ∨ q = (G : Matrix (K → κ) (K → κ) ℂ) * site k m * star (G : Matrix (K → κ) (K → κ) ℂ)} = ⊤ := by
  let Q : K → (Unit → unitary (Matrix (K → κ) (K → κ) ℂ)) → Set (Matrix (K → κ) (K → κ) ℂ) := fun k u => {q | ∃ m, q = site k m ∨ q = (u () : Matrix (K → κ) (K → κ) ℂ) * site k m * star (u () : Matrix (K → κ) (K → κ) ℂ)}
  let f : K → Bool × Matrix κ κ ℂ → Sides (K → κ) Unit → Matrix (K → κ) (K → κ) ℂ := fun k i s => if i.1 then s.1 () * site k i.2 * s.2 () else site k i.2
  have smooth : ∀ k i, Differentiable ℂ (f k i) := fun k ⟨b, m⟩ => by
    cases b
    · exact differentiable_const _
    · have h1 : Differentiable ℂ fun s : Sides (K → κ) Unit => s.1 () := by fun_prop
      have h2 : Differentiable ℂ fun s : Sides (K → κ) Unit => s.2 () := by fun_prop
      exact (h1.mul_const _).mul h2
  have same : ∀ k u, Set.range (fun i => f k i (sides u)) = Q k u ∪ star (Q k u) := fun k u => by
    have st : star (Q k u) ⊆ Q k u := by
      rintro x ⟨m, e | e⟩
      · exact ⟨star m, Or.inl (by rw [← site_star, ← e, star_star])⟩
      · exact ⟨star m, Or.inr (by rw [← site_star, ← star_star x, e, star_mul, star_mul, star_star, mul_assoc])⟩
    rw [Set.union_eq_left.mpr st]
    ext x
    constructor
    · rintro ⟨⟨b, m⟩, rfl⟩
      cases b
      · exact ⟨m, Or.inl rfl⟩
      · exact ⟨m, Or.inr rfl⟩
    · rintro ⟨m, rfl | rfl⟩
      · exact ⟨(false, m), rfl⟩
      · exact ⟨(true, m), rfl⟩
  have each : ∀ k, IsOpen {u | Asked (Q k u) = ⊤} ∧ Dense {u | Asked (Q k u) = ⊤} := fun k => by
    obtain ⟨G, hG⟩ := two_looks (κ := κ) k
    exact ⟨near_it (smooth k) (same k) fun _ _ _ => trivial, almost_every (smooth k) (same k) (fun _ _ _ => trivial) (fun _ => G) hG⟩
  obtain ⟨u, hu⟩ := (all_at_once each).2.nonempty
  exact ⟨u (), fun k => Set.mem_iInter.mp hu k⟩

end Two
/-! ## Places with doors -/

section Place

variable {X K κ : Type*} [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] [Fintype κ] [DecidableEq κ]

/-- What happens to all the records at the place `x`, told in the whole room. There is one record at each door of each place. -/
def atPlace (x : X) : Matrix (K → κ) (K → κ) ℂ →⋆ₐ[ℂ] Matrix (X × K → κ) (X × K → κ) ℂ where
  toFun a := of fun f g => if ∀ i : X × K, i.1 ≠ x → f i = g i then a (fun k => f (x, k)) (fun k => g (x, k)) else 0
  map_one' := by
    ext f g
    by_cases fg : f = g
    · subst fg; simp
    · rw [Matrix.one_apply_ne fg, of_apply]
      split_ifs with h
      · refine Matrix.one_apply_ne fun e => fg (funext fun i => ?_)
        by_cases hi : i.1 = x
        · rw [show i = (x, i.2) from Prod.ext hi rfl]; exact congrFun e i.2
        · exact h i hi
      · rfl
  map_mul' a b := by
    ext f g
    let up : (K → κ) → X × K → κ := fun p i => if i.1 = x then p i.2 else g i
    have ux : ∀ p, (fun k => up p (x, k)) = p := fun p => funext fun k => ite_eq_left rfl
    have ul : ∀ p (i : X × K), i.1 ≠ x → up p i = g i := fun p i hi => ite_eq_right hi
    rw [Matrix.mul_apply]
    simp only [of_apply]
    rw [← Fintype.sum_of_injective up (fun p q h => by rw [← ux p, ← ux q, h])
      (fun p => (if ∀ i : X × K, i.1 ≠ x → f i = up p i then a (fun k => f (x, k)) (fun k => up p (x, k)) else 0) * (if ∀ i : X × K, i.1 ≠ x → up p i = g i then b (fun k => up p (x, k)) (fun k => g (x, k)) else 0))
      _ (fun e he => ?_) (fun p => rfl)]
    · have e2 : ∀ p, (∀ i : X × K, i.1 ≠ x → f i = up p i) ↔ ∀ i : X × K, i.1 ≠ x → f i = g i := fun p => forall₂_congr fun i hi => by rw [ul p i hi]
      simp only [e2, ite_eq_left (ul _), ux]
      split_ifs
      · rw [Matrix.mul_apply]
      · simp
    · by_cases h : ∀ i : X × K, i.1 ≠ x → e i = g i
      · refine absurd ⟨fun k => e (x, k), funext fun i => ?_⟩ he
        by_cases hi : i.1 = x
        · rw [show i = (x, i.2) from Prod.ext hi rfl]; exact ite_eq_left rfl
        · exact (ul (fun k => e (x, k)) i hi).trans (h i hi).symm
      · rw [ite_eq_right h, mul_zero]
  map_zero' := by ext f g; simp
  map_add' a b := by ext f g; simp only [of_apply, Matrix.add_apply]; split_ifs <;> simp
  commutes' r := by
    ext f g
    rw [Algebra.algebraMap_eq_smul_one, Algebra.algebraMap_eq_smul_one]
    by_cases fg : f = g
    · subst fg; simp
    · rw [Matrix.smul_apply, Matrix.one_apply_ne fg, smul_zero, of_apply]
      split_ifs with h
      · rw [Matrix.smul_apply, Matrix.one_apply_ne, smul_zero]
        refine fun e => fg (funext fun i => ?_)
        by_cases hi : i.1 = x
        · rw [show i = (x, i.2) from Prod.ext hi rfl]; exact congrFun e i.2
        · exact h i hi
      · rfl
  map_star' a := by
    ext f g
    simp only [of_apply, star_apply]
    have : (∀ i : X × K, i.1 ≠ x → f i = g i) ↔ ∀ i : X × K, i.1 ≠ x → g i = f i := forall₂_congr fun i _ => eq_comm
    rw [if_congr this rfl rfl]
    split_ifs <;> simp

theorem atPlace_site (x : X) (k : K) (m : Matrix κ κ ℂ) : atPlace x (site k m) = site (x, k) m := by
  ext f g
  change (if ∀ i : X × K, i.1 ≠ x → f i = g i then (if ∀ j, j ≠ k → f (x, j) = g (x, j) then m (f (x, k)) (g (x, k)) else 0) else 0) = if ∀ i : X × K, i ≠ (x, k) → f i = g i then m (f (x, k)) (g (x, k)) else 0
  rw [← ite_and]
  refine if_congr ⟨fun ⟨h1, h2⟩ i hi => ?_, fun h => ⟨fun i hi => h i fun e => hi (congrArg Prod.fst e), fun j hj => h (x, j) fun e => hj (congrArg Prod.snd e)⟩⟩ rfl rfl
  by_cases hx : i.1 = x
  · obtain ⟨y, j⟩ := i
    subst hx
    exact h2 j fun e => hi (by rw [e])
  · exact h1 i hx

/-- If some questions make up all that can be asked at a place, then whoever has them has the place. -/
theorem has_the_place {B : StarSubalgebra ℂ (Matrix (X × K → κ) (X × K → κ) ℂ)} {x : X} {Q : Set (Matrix (K → κ) (K → κ) ℂ)} (all : Asked Q = ⊤) (h : ∀ q ∈ Q, atPlace x q ∈ B) (a : Matrix (K → κ) (K → κ) ℂ) : atPlace x a ∈ B := by
  have : Asked Q ≤ B.comap (atPlace x) := StarAlgebra.adjoin_le h
  exact this (all ▸ trivial)

theorem single_questions_are_all {J : Type*} [Fintype J] [DecidableEq J] : Asked {q : Matrix (J → κ) (J → κ) ℂ | ∃ i m, q = site i m} = ⊤ :=
  (nothing_hidden_iff _).mpr fun h hh => only_the_trivial_is_hidden h fun i m => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hh (site i m) ⟨i, m, rfl⟩).1

/-- All the records at some places. -/
def At (P : Set X) : Set (X × K) := {i | i.1 ∈ P}

variable [Nonempty κ]

/-- What happens at a place is about this place, and leaves all others alone. -/
theorem here_or_elsewhere (P : Set X) (x : X) (a : Matrix (K → κ) (K → κ) ℂ) : (x ∈ P → atPlace x a ∈ On (κ := κ) (At (K := K) P)) ∧ (x ∉ P → ∀ y ∈ On (κ := κ) (At (K := K) P), y * atPlace x a = atPlace x a * y) := by
  constructor
  · exact fun hx => has_the_place single_questions_are_all (fun q ⟨k, m, e⟩ => by rw [e, atPlace_site]; exact site_on (S := At P) hx m) a
  · intro hx y hy
    have : atPlace x a ∈ Hidden (On (κ := κ) (At (K := K) P) : Set (Matrix (X × K → κ) (X × K → κ) ℂ)) :=
      has_the_place single_questions_are_all (fun q ⟨k, m, e⟩ => by rw [e, atPlace_site]; exact (only_the_outside_is_hidden _ _).mpr (site_on (S := (At P)ᶜ) hx m)) a
    exact ((StarSubalgebra.mem_centralizer_iff ℂ).mp this y hy).1

/-- So what happens at the places does not lead out of them. -/
theorem places_stay (o : List X) (P : Set X) (v : X → unitary (Matrix (K → κ) (K → κ) ℂ)) {y : Matrix (X × K → κ) (X × K → κ) ℂ} (hy : y ∈ On (κ := κ) (At (K := K) P)) : tick atPlace o v y ∈ On (κ := κ) (At (K := K) P) := by
  change turn atPlace o _ _ y ∈ _
  induction o generalizing y with
  | nil => exact hy
  | cons x o ih =>
    refine ih ?_
    change atPlace x (v x : Matrix (K → κ) (K → κ) ℂ) * y * atPlace x (star (v x : Matrix (K → κ) (K → κ) ℂ)) ∈ _
    by_cases hx : x ∈ P
    · exact mul_mem (mul_mem ((here_or_elsewhere P x _).1 hx) hy) ((here_or_elsewhere P x _).1 hx)
    · rw [← (here_or_elsewhere P x _).2 hx y hy, mul_assoc, ← map_mul, Unitary.mul_star_self_of_mem (v x).2, map_one, mul_one]
      exact hy

/-- Of all that happens in a tick, a question about one place meets only what happens there. -/
theorem only_what_happens_there (o : List X) (nd : o.Nodup) (v : X → unitary (Matrix (K → κ) (K → κ) ℂ)) (x : X) (a : Matrix (K → κ) (K → κ) ℂ) : tick atPlace o v (atPlace x a) = if x ∈ o then atPlace x ((v x : Matrix (K → κ) (K → κ) ℂ) * a * star (v x : Matrix (K → κ) (K → κ) ℂ)) else atPlace x a := by
  change turn atPlace o _ _ _ = _
  induction o generalizing a with
  | nil => rfl
  | cons y o ih =>
    obtain ⟨hy, nd'⟩ := List.nodup_cons.mp nd
    rw [turn_cons]
    by_cases xy : x = y
    · subst xy
      rw [← map_mul, ← map_mul, ih nd']
      simp [hy]
    · have : atPlace x a * atPlace y (v y : Matrix (K → κ) (K → κ) ℂ) = atPlace y (v y : Matrix (K → κ) (K → κ) ℂ) * atPlace x a := (here_or_elsewhere {x} y _).2 (fun h => xy (Set.mem_singleton_iff.mp h).symm) _ ((here_or_elsewhere {x} x a).1 rfl)
      rw [← this, mul_assoc, ← map_mul, Unitary.mul_star_self_of_mem (v y).2, map_one, mul_one, ih nd']
      simp [xy]

end Place

/-! ## A space of any shape -/

/-- **A shape:** places with doors, and for each door the one that it leads to. What goes through a door and turns back is where it was. A door may also lead to itself: then it is a wall. Nothing is said of distances, of directions, or of how many dimensions there are. -/
structure Shape (X K : Type*) where
  door : Equiv.Perm (X × K)
  both_ways : ∀ i, door (door i) = i

section Space

variable {X K κ : Type*} [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] [Fintype κ] [DecidableEq κ]

/-- The places at most `h` doors away from `o`. -/
def near (S : Shape X K) (o : X) : ℕ → Set X
  | 0 => {o}
  | h + 1 => near S o h ∪ {y | ∃ k, (S.door (y, k)).1 ∈ near S o h}

theorem near_mono (S : Shape X K) (o : X) {h h' : ℕ} (le : h ≤ h') : near S o h ⊆ near S o h' := by
  induction le with
  | refl => exact subset_rfl
  | step _ ih => exact ih.trans Set.subset_union_left

theorem through_a_door (S : Shape X K) (o : X) (h : ℕ) {i : X × K} (hi : i ∈ At (K := K) (near S o h)) : S.door i ∈ At (K := K) (near S o (h + 1)) :=
  Or.inr ⟨(S.door i).2, by change (S.door (S.door i)).1 ∈ _; rw [S.both_ways]; exact hi⟩

/-- One tick: at each place all records meet, and anything may happen there. Then each goes through its door. -/
noncomputable def fore (S : Shape X K) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) : Matrix (X × K → κ) (X × K → κ) ℂ →⋆ₐ[ℂ] Matrix (X × K → κ) (X × K → κ) ℂ := (reroll S.door).comp (tick atPlace Finset.univ.toList u)

/-- One tick back. -/
noncomputable def aft (S : Shape X K) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) : Matrix (X × K → κ) (X × K → κ) ℂ →⋆ₐ[ℂ] Matrix (X × K → κ) (X × K → κ) ℂ := (back atPlace Finset.univ.toList u).comp (reroll S.door)

theorem doors_twice (S : Shape X K) (x : Matrix (X × K → κ) (X × K → κ) ℂ) : reroll S.door (reroll S.door x) = x := by
  ext f g
  change x ((f ∘ S.door) ∘ S.door) ((g ∘ S.door) ∘ S.door) = x f g
  congr 1 <;> exact funext fun i => congrArg _ (S.both_ways i)

theorem aft_fore (S : Shape X K) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) (x : Matrix (X × K → κ) (X × K → κ) ℂ) : aft S u (fore S u x) = x := by
  change back _ _ u (reroll _ (reroll _ (tick _ _ u x))) = x
  rw [doors_twice, back_undoes]

theorem tick_undoes (o : List X) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) (x : Matrix (X × K → κ) (X × K → κ) ℂ) : tick atPlace o u (back atPlace o u x) = x := by
  have := back_undoes atPlace o.reverse (fun l => star (u l)) x
  simpa only [back, List.reverse_reverse, star_star] using this

theorem fore_aft (S : Shape X K) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) (x : Matrix (X × K → κ) (X × K → κ) ℂ) : fore S u (aft S u x) = x := by
  change reroll _ (tick _ _ u (back _ _ u (reroll _ x))) = x
  rw [tick_undoes, doors_twice]

/-- What I can ask at my own place `o`, from `h` ticks before to `h` ticks after the middle of a note. -/
def MyNote (S : Shape X K) (o : X) (h : ℕ) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) : Set (Matrix (X × K → κ) (X × K → κ) ℂ) :=
  {x | ∃ t ≤ h, ∃ k m, x = (fore S u)^[t] (site (o, k) m) ∨ x = (aft S u)^[t] (site (o, k) m)}

/-- The same questions for any two sides of what happens at the places. -/
noncomputable def put (S : Shape X K) (o : X) (h : ℕ) (i : Bool × Fin (h + 1) × K × Matrix κ κ ℂ) (s : Sides (K → κ) X) : Matrix (X × K → κ) (X × K → κ) ℂ :=
  if i.1 then (fun x => reroll S.door (turn atPlace Finset.univ.toList s.1 s.2 x))^[i.2.1] (site (o, i.2.2.1) i.2.2.2)
  else (fun x => turn atPlace Finset.univ.toList.reverse s.2 s.1 (reroll S.door x))^[i.2.1] (site (o, i.2.2.1) i.2.2.2)

theorem put_smooth (S : Shape X K) (o : X) (h : ℕ) (i : Bool × Fin (h + 1) × K × Matrix κ κ ℂ) : Differentiable ℂ (put S o h i) := by
  obtain ⟨d, t, k, m⟩ := i
  have r : Differentiable ℂ fun x : Matrix (X × K → κ) (X × K → κ) ℂ => reroll S.door x := (LinearMap.toContinuousLinearMap (reroll S.door).toAlgHom.toLinearMap).differentiable
  cases d
  · have : ∀ t : ℕ, Differentiable ℂ fun s : Sides (K → κ) X => (fun x => turn atPlace Finset.univ.toList.reverse s.2 s.1 (reroll S.door x))^[t] (site (o, k) m) := fun t => by
      induction t with
      | zero => exact differentiable_const _
      | succ t ih => simp only [Function.iterate_succ_apply']; exact (turn_smooth atPlace _ _ (r.comp ih)).2
    exact this t
  · have : ∀ t : ℕ, Differentiable ℂ fun s : Sides (K → κ) X => (fun x => reroll S.door (turn atPlace Finset.univ.toList s.1 s.2 x))^[t] (site (o, k) m) := fun t => by
      induction t with
      | zero => exact differentiable_const _
      | succ t ih => simp only [Function.iterate_succ_apply']; exact r.comp (turn_smooth atPlace _ _ ih).1
    exact this t

theorem put_range (S : Shape X K) (o : X) (h : ℕ) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) : Set.range (fun i => put (κ := κ) S o h i (sides u)) = MyNote S o h u ∪ star (MyNote S o h u) := by
  have it : ∀ (T : Matrix (X × K → κ) (X × K → κ) ℂ →⋆ₐ[ℂ] Matrix (X × K → κ) (X × K → κ) ℂ) j y, T^[j] (star y) = star (T^[j] y) := fun T j => by
    induction j with
    | zero => intro y; rfl
    | succ j ih => intro y; rw [Function.iterate_succ_apply, Function.iterate_succ_apply, map_star, ih]
  have a1 : ∀ t k m, put S o h (true, t, k, m) (sides u) = (fore S u)^[t] (site (o, k) m) := fun _ _ _ => rfl
  have a2 : ∀ t k m, put S o h (false, t, k, m) (sides u) = (aft S u)^[t] (site (o, k) m) := fun _ _ _ => by
    have : (aft S u : Matrix (X × K → κ) (X × K → κ) ℂ → Matrix (X × K → κ) (X × K → κ) ℂ) = fun x => turn atPlace Finset.univ.toList.reverse (sides u).2 (sides u).1 (reroll S.door x) := funext fun x => congrFun (back_eq atPlace Finset.univ.toList u) _
    rw [this]; rfl
  have st : star (MyNote S o h u) ⊆ MyNote S o h u := by
    rintro x ⟨t, ht, k, m, e | e⟩
    · exact ⟨t, ht, k, star m, Or.inl (by rw [← site_star, it, ← e, star_star])⟩
    · exact ⟨t, ht, k, star m, Or.inr (by rw [← site_star, it, ← e, star_star])⟩
  rw [Set.union_eq_left.mpr st]
  ext x
  constructor
  · rintro ⟨⟨d, t, k, m⟩, rfl⟩
    cases d
    · exact ⟨t, Nat.le_of_lt_succ t.2, k, m, Or.inr (a2 _ _ _)⟩
    · exact ⟨t, Nat.le_of_lt_succ t.2, k, m, Or.inl (a1 _ _ _)⟩
  · rintro ⟨t, ht, k, m, rfl | rfl⟩
    · exact ⟨(true, ⟨t, Nat.lt_succ_of_le ht⟩, k, m), a1 _ _ _⟩
    · exact ⟨(false, ⟨t, Nat.lt_succ_of_le ht⟩, k, m), a2 _ _ _⟩

variable [Nonempty κ]

/-- In one tick, forth or back, whatever happens at the places, what is asked goes through one door and no further. -/
theorem one_tick_one_door (S : Shape X K) (o : X) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) (h : ℕ) {x : Matrix (X × K → κ) (X × K → κ) ℂ} (hx : x ∈ On (κ := κ) (At (K := K) (near S o h))) :
    fore S u x ∈ On (κ := κ) (At (K := K) (near S o (h + 1))) ∧ aft S u x ∈ On (κ := κ) (At (K := K) (near S o (h + 1))) := by
  have r : ∀ y ∈ On (κ := κ) (At (K := K) (near S o h)), reroll S.door y ∈ On (κ := κ) (At (K := K) (near S o (h + 1))) := fun y hy =>
    (StarAlgebra.adjoin_le (s := sites (At (near S o h))) fun q ⟨i, hi, m, e⟩ => by
      change reroll S.door q ∈ On (κ := κ) (At (K := K) (near S o (h + 1)))
      rw [e, reroll_site]; exact site_on (through_a_door S o h hi) m : On (κ := κ) (At (K := K) (near S o h)) ≤ (On (κ := κ) (At (K := K) (near S o (h + 1)))).comap (reroll S.door)) hy
  exact ⟨r _ (places_stay _ _ u hx), places_stay _ _ (fun l => star (u l)) (r _ hx)⟩

/-- **My questions never leave the ball,** whatever the shape of the space and whatever happens in it. -/
theorem my_questions_never_leave (S : Shape X K) (o : X) (h : ℕ) (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) : MyNote S o h u ⊆ On (κ := κ) (At (K := K) (near S o h)) := by
  rintro x ⟨t, ht, k, m, e⟩
  have z : site (o, k) m ∈ On (κ := κ) (At (K := K) (near S o 0)) := site_on (S := At (near S o 0)) rfl m
  have b : ∀ t, (fore S u)^[t] (site (o, k) m) ∈ On (κ := κ) (At (K := K) (near S o t)) ∧ (aft S u)^[t] (site (o, k) m) ∈ On (κ := κ) (At (K := K) (near S o t)) := fun t => by
    induction t with
    | zero => exact ⟨z, z⟩
    | succ t ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply']; exact ⟨(one_tick_one_door S o u t ih.1).1, (one_tick_one_door S o u t ih.2).2⟩
  have up : On (κ := κ) (At (K := K) (near S o t)) ≤ On (At (K := K) (near S o h)) := on_mono fun i hi => near_mono S o ht hi
  rcases e with rfl | rfl
  · exact up (b t).1
  · exact up (b t).2

variable (X K κ) in
/-- **There is one law that tells all.** If one and the same thing happens at each place and at each tick, and it is the right one, then I can ask on my own line all that is in the ball: in each shape, at each place, and however long or short the note. Each new place shows me one of its doors twice: once as it is, and once mixed with all its others. Two looks are enough. -/
theorem one_law_that_tells_all : ∃ G : unitary (Matrix (K → κ) (K → κ) ℂ), ∀ (S : Shape X K) (o : X) (h : ℕ), Asked (MyNote S o h fun _ => G) = On (κ := κ) (At (K := K) (near S o h)) := by
  obtain ⟨G, hG⟩ := two_looks_at_any_door (κ := κ) (K := K)
  refine ⟨star G, fun S o h => ?_⟩
  let w : X → unitary (Matrix (K → κ) (K → κ) ℂ) := fun _ => star G
  change Asked (MyNote S o h w) = _
  refine le_antisymm (StarAlgebra.adjoin_le (my_questions_never_leave S o h w)) ?_
  induction h with
  | zero =>
    refine StarAlgebra.adjoin_le (s := sites (At (near S o 0))) ?_
    rintro _ ⟨⟨y, j⟩, hy, m, rfl⟩
    obtain rfl : y = o := hy
    exact StarAlgebra.subset_adjoin ℂ _ ⟨0, le_rfl, j, m, Or.inl rfl⟩
  | succ h ih =>
    have F : Asked (MyNote S o h w) ≤ (Asked (MyNote S o (h + 1) w)).comap (fore S w) := StarAlgebra.adjoin_le (by
      rintro _ ⟨t, ht, j, m, rfl | rfl⟩
      · exact StarAlgebra.subset_adjoin ℂ _ ⟨t + 1, by omega, j, m, Or.inl (Function.iterate_succ_apply' _ _ _).symm⟩
      · cases t with
        | zero => exact StarAlgebra.subset_adjoin ℂ _ ⟨1, by omega, j, m, Or.inl rfl⟩
        | succ t =>
          change fore S w ((aft S w)^[t + 1] (site (o, j) m)) ∈ Asked (MyNote S o (h + 1) w)
          rw [Function.iterate_succ_apply', fore_aft]
          exact StarAlgebra.subset_adjoin ℂ _ ⟨t, by omega, j, m, Or.inr rfl⟩)
    have B : Asked (MyNote S o h w) ≤ (Asked (MyNote S o (h + 1) w)).comap (aft S w) := StarAlgebra.adjoin_le (by
      rintro _ ⟨t, ht, j, m, rfl | rfl⟩
      · cases t with
        | zero => exact StarAlgebra.subset_adjoin ℂ _ ⟨1, by omega, j, m, Or.inr rfl⟩
        | succ t =>
          change aft S w ((fore S w)^[t + 1] (site (o, j) m)) ∈ Asked (MyNote S o (h + 1) w)
          rw [Function.iterate_succ_apply', aft_fore]
          exact StarAlgebra.subset_adjoin ℂ _ ⟨t, by omega, j, m, Or.inl rfl⟩
      · exact StarAlgebra.subset_adjoin ℂ _ ⟨t + 1, by omega, j, m, Or.inr (Function.iterate_succ_apply' _ _ _).symm⟩)
    refine StarAlgebra.adjoin_le (s := sites (At (near S o (h + 1)))) ?_
    rintro _ ⟨⟨y, j⟩, hy, m, rfl⟩
    by_cases old : y ∈ near S o h
    · exact (StarAlgebra.adjoin_mono fun x ⟨t, ht, r⟩ => ⟨t, by omega, r⟩ : Asked (MyNote S o h w) ≤ Asked (MyNote S o (h + 1) w)) (ih (site_on (S := At (near S o h)) old m))
    · obtain ⟨k, hd⟩ := hy.resolve_left old
      change S.door (y, k) ∈ At (K := K) (near S o h) at hd
      rw [← atPlace_site]
      refine has_the_place (hG k) ?_ _
      rintro q ⟨m', rfl | rfl⟩
      · have := F (ih (places_stay Finset.univ.toList.reverse _ (fun l => star (w l)) (site_on hd m')))
        change reroll S.door (tick atPlace Finset.univ.toList w (back atPlace Finset.univ.toList w (site (S.door (y, k)) m'))) ∈ Asked (MyNote S o (h + 1) w) at this
        rw [tick_undoes, reroll_site, S.both_ways] at this
        rw [atPlace_site]; exact this
      · have := B (ih (site_on hd m'))
        change back atPlace Finset.univ.toList w (reroll S.door (site (S.door (y, k)) m')) ∈ Asked (MyNote S o (h + 1) w) at this
        rw [reroll_site, S.both_ways, ← atPlace_site, back, only_what_happens_there _ (List.nodup_reverse.mpr Finset.univ.nodup_toList)] at this
        simpa [w] using this

/-- **In almost every web, whatever the shape of the space, my own line asks the whole ball and nothing else.** The webs in which it is so lie all round each of them, and as near as you like to every web. -/
theorem in_almost_every_space (S : Shape X K) (o : X) (h : ℕ) :
    IsOpen {u | Asked (MyNote S o h u) = On (κ := κ) (At (K := K) (near S o h))} ∧ Dense {u | Asked (MyNote S o h u) = On (κ := κ) (At (K := K) (near S o h))} := by
  obtain ⟨G, hG⟩ := one_law_that_tells_all X K κ
  exact ⟨near_it (put_smooth S o h) (put_range S o h) (my_questions_never_leave S o h), almost_every (put_smooth S o h) (put_range S o h) (my_questions_never_leave S o h) (fun _ => G) (hG S o h)⟩

/-- **One law is enough.** Let one and the same thing happen at each place and at each tick. For almost everything that this may be, whoever is at any place can ask on their own line all that is in the ball round them, and nothing else. -/
theorem for_almost_every_law (S : Shape X K) (h : ℕ) :
    IsOpen {G | ∀ o, Asked (MyNote S o h fun _ => G) = On (κ := κ) (At (K := K) (near S o h))} ∧ Dense {G | ∀ o, Asked (MyNote S o h fun _ => G) = On (κ := κ) (At (K := K) (near S o h))} := by
  obtain ⟨G, hG⟩ := one_law_that_tells_all X K κ
  let Q : X → (Unit → unitary (Matrix (K → κ) (K → κ) ℂ)) → Set (Matrix (X × K → κ) (X × K → κ) ℂ) := fun o v => MyNote S o h fun _ => v ()
  let f : X → Bool × Fin (h + 1) × K × Matrix κ κ ℂ → Sides (K → κ) Unit → Matrix (X × K → κ) (X × K → κ) ℂ := fun o i s => put S o h i (fun _ => s.1 (), fun _ => s.2 ())
  have d : Differentiable ℂ fun s : Sides (K → κ) Unit => ((fun _ => s.1 (), fun _ => s.2 ()) : Sides (K → κ) X) := by fun_prop
  have smooth : ∀ o i, Differentiable ℂ (f o i) := fun o i => (put_smooth S o h i).comp d
  have same : ∀ o v, Set.range (fun i => f o i (sides v)) = Q o v ∪ star (Q o v) := fun o v => put_range S o h fun _ => v ()
  have inside : ∀ o v, Q o v ⊆ On (κ := κ) (At (K := K) (near S o h)) := fun o v => my_questions_never_leave S o h _
  have each : ∀ o, IsOpen {G : unitary (Matrix (K → κ) (K → κ) ℂ) | Asked (MyNote S o h fun _ => G) = On (κ := κ) (At (K := K) (near S o h))} ∧ Dense {G : unitary (Matrix (K → κ) (K → κ) ℂ) | Asked (MyNote S o h fun _ => G) = On (κ := κ) (At (K := K) (near S o h))} := fun o => by
    constructor
    · exact (near_it (smooth o) (same o) (inside o)).preimage (continuous_pi fun _ : Unit => continuous_id)
    · have := almost_every (smooth o) (same o) (inside o) (fun _ => G) (hG S o h)
      have onto : Function.Surjective fun v : Unit → unitary (Matrix (K → κ) (K → κ) ℂ) => v () := fun G => ⟨fun _ => G, rfl⟩
      exact (onto.denseRange.dense_image (continuous_apply ()) this).mono (by rintro _ ⟨v, hv, rfl⟩; exact hv)
  have := all_at_once each
  rwa [← Set.ofPred_forall] at this

/-- **So only the outside is left for others,** whatever the shape. -/
theorem the_outside_is_for_others {S : Shape X K} {o : X} {h : ℕ} {u : X → unitary (Matrix (K → κ) (K → κ) ℂ)} (fills : Asked (MyNote S o h u) = On (κ := κ) (At (K := K) (near S o h))) (x : Matrix (X × K → κ) (X × K → κ) ℂ) :
    x ∈ Reconstruction.Rest (mine (MyNote S o h u)) ↔ x ∈ On (κ := κ) (At (K := K) (near S o h))ᶜ := by
  rw [← only_the_outside_is_hidden, ← fills, Reconstruction.mem_rest]
  exact ⟨fun c => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g (hg : g ∈ Asked (MyNote S o h u)) => ⟨c g hg, c _ (star_mem hg)⟩, fun hx g hg => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hx g hg).1⟩

/-- **The ball of a moment.** Let a note last from the tick `-h` to the tick `h` and no longer. A place belongs to the ball exactly if an echo from it, sent and heard at ticks equally far from the middle, goes out and is back within the one note. -/
theorem the_ball_of_a_moment {Note' : Type*} {note : ℝ → Note'} {a b c d : ℝ} {i : Note'} (mo : Moment.IsMoment note a b i c d) {h : ℕ} (ends : d < h + 1) (all : ∀ t : ℤ, -h ≤ t → t ≤ h → (t : ℝ) ∈ Set.Icc a b ∧ note t = i) (S : Shape X K) (o y : X) :
    y ∈ near S o h ↔ ∃ t : ℕ, y ∈ near S o t ∧ ((-t : ℤ) : ℝ) ∈ Moment.during note a b i ∧ ((t : ℤ) : ℝ) ∈ Moment.during note a b i := by
  constructor
  · exact fun hy => ⟨h, hy, all _ le_rfl (by omega), all _ (by omega) le_rfl⟩
  · rintro ⟨t, hy, -, h2⟩
    have : ((t : ℤ) : ℝ) < h + 1 := (mo.ends.1 h2).trans_lt ends
    have : t < h + 1 := by exact_mod_cast this
    exact near_mono S o (by omega) hy

/-! ## Two who look -/

omit [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] [Fintype κ] [DecidableEq κ] [Nonempty κ] in
theorem near_trans (S : Shape X K) {o y z : X} {a b : ℕ} (hz : z ∈ near S o a) (hy : y ∈ near S z b) : y ∈ near S o (a + b) := by
  induction b generalizing y with
  | zero => obtain rfl : y = z := hy; exact hz
  | succ b ih => exact hy.imp ih fun ⟨k, hk⟩ => ⟨k, ih hk⟩

omit [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] [Fintype κ] [DecidableEq κ] [Nonempty κ] in
theorem near_split (S : Shape X K) {o y : X} (a b : ℕ) (hy : y ∈ near S o (a + b)) : ∃ z ∈ near S o a, y ∈ near S z b := by
  induction b generalizing y with
  | zero => exact ⟨y, hy, rfl⟩
  | succ b ih =>
    rcases hy with hy | ⟨k, hk⟩
    · obtain ⟨z, h1, h2⟩ := ih hy; exact ⟨z, h1, Or.inl h2⟩
    · obtain ⟨z, h1, h2⟩ := ih hk; exact ⟨z, h1, Or.inr ⟨k, h2⟩⟩

omit [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] [Fintype κ] [DecidableEq κ] [Nonempty κ] in
/-- As near as you are to me, I am to you. -/
theorem near_symm (S : Shape X K) {o y : X} {h : ℕ} (hy : y ∈ near S o h) : o ∈ near S y h := by
  induction h generalizing y with
  | zero => exact (show y = o from hy).symm
  | succ h ih =>
    rcases hy with hy | ⟨k, hk⟩
    · exact Or.inl (ih hy)
    · have one : (S.door (y, k)).1 ∈ near S y 1 := Or.inr ⟨(S.door (y, k)).2, by change (S.door (S.door (y, k))).1 = y; rw [S.both_ways]⟩
      have := near_trans S one (ih hk)
      rwa [add_comm] at this

/-- **Who is far away leaves me alone.** If the balls of our notes have no place in common, then nothing that you ask disturbs anything that I ask, whatever happens in the web. -/
theorem far_away_is_left_alone (S : Shape X K) {o o' : X} {h h' : ℕ} (u : X → unitary (Matrix (K → κ) (K → κ) ℂ)) (apart : Disjoint (near S o h) (near S o' h')) : ∀ a ∈ Asked (MyNote S o h u), ∀ b ∈ Asked (MyNote S o' h' u), a * b = b * a := by
  intro a ha b hb
  have ha' : a ∈ On (κ := κ) (At (K := K) (near S o h)) := (StarAlgebra.adjoin_le (my_questions_never_leave S o h u) : Asked (MyNote S o h u) ≤ On (κ := κ) (At (K := K) (near S o h))) ha
  have hb' : b ∈ On (κ := κ) (At (K := K) (near S o' h')) := (StarAlgebra.adjoin_le (my_questions_never_leave S o' h' u) : Asked (MyNote S o' h' u) ≤ On (κ := κ) (At (K := K) (near S o' h'))) hb
  have sub : At (K := K) (near S o' h') ⊆ (At (K := K) (near S o h))ᶜ := fun i hi no => Set.disjoint_left.mp apart no hi
  have : b ∈ On (κ := κ) (At (K := K) (near S o h))ᶜ := on_mono sub hb'
  exact ((StarSubalgebra.mem_centralizer_iff ℂ).mp ((only_the_outside_is_hidden _ _).mpr this) a ha').1

/-- **How far you are is how long it takes until we disturb each other.** Let both of us fill our balls, as it is for almost every law (`for_almost_every_law`), and let our notes have the same middle. Mine goes `h` ticks to each side and yours `h'`. Then there is something that I ask and something that you ask for which the order matters, exactly if you are at most `h + h'` doors away. So the number of doors between us can be read from our notes alone: it is the smallest `h + h'` at which we disturb each other. -/
theorem how_far_you_are [Nonempty K] [Nontrivial κ] (S : Shape X K) {h h' : ℕ} {o o' : X} {u : X → unitary (Matrix (K → κ) (K → κ) ℂ)} (mine : Asked (MyNote S o h u) = On (κ := κ) (At (K := K) (near S o h))) (yours : Asked (MyNote S o' h' u) = On (κ := κ) (At (K := K) (near S o' h'))) :
    (∃ a ∈ Asked (MyNote S o h u), ∃ b ∈ Asked (MyNote S o' h' u), a * b ≠ b * a) ↔ o' ∈ near S o (h + h') := by
  constructor
  · rintro ⟨a, ha, b, hb, ne⟩
    by_contra far
    refine ne (far_away_is_left_alone S u (Set.disjoint_left.mpr fun z h1 h2 => far (near_trans S h1 (near_symm S h2))) a ha b hb)
  · intro close
    obtain ⟨z, h1, h2⟩ := near_split S h h' close
    obtain ⟨c, d, cd⟩ := exists_pair_ne κ
    obtain ⟨k⟩ := ‹Nonempty K›
    refine ⟨site (z, k) (single c d 1), by rw [mine]; exact site_on (S := At (near S o h)) h1 _, site (z, k) (single d c 1), by rw [yours]; exact site_on (S := At (near S o' h')) (near_symm S h2) _, fun e => ?_⟩
    rw [site_mul, site_mul, single_mul_single_same, single_mul_single_same] at e
    have := congrFun (congrFun e fun _ => c) fun _ => c
    simp [site, cd.symm] at this

end Space
/-! ## Passing by is not enough -/

section Passing

variable {X K κ : Type*} [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] [Fintype κ] [DecidableEq κ]

/-- The records at a place pass each other and go to other doors, and nothing else happens. -/
def passing (π : X → Equiv.Perm K) (x : X) : unitary (Matrix (K → κ) (K → κ) ℂ) := ⟨roll (π x), mem_unitaryGroup_iff.mpr (by
  ext f g
  rw [mul_roll]
  change (if g ∘ π x = f ∘ π x then (1 : ℂ) else 0) = _
  rw [Matrix.one_apply]
  exact if_congr ((π x).surjective.injective_comp_right.eq_iff.trans eq_comm) rfl rfl)⟩

/-- The way of what passes by: over to another door, and out. -/
def way (S : Shape X K) (π : X → Equiv.Perm K) : Equiv.Perm (X × K) := (Equiv.prodCongrRight π).trans S.door

/-- The records that come by my place within the note. -/
def comes_by (S : Shape X K) (π : X → Equiv.Perm K) (o : X) (h : ℕ) : Set (X × K) := {i | ∃ t ≤ h, ∃ k, i = (way S π)^[t] (o, k) ∨ i = (way S π).symm^[t] (o, k)}

variable [Nonempty κ]

theorem it_goes_its_way (S : Shape X K) (π : X → Equiv.Perm K) (i : X × K) (m : Matrix κ κ ℂ) : fore S (passing π) (site i m) = site (way S π i) m ∧ aft S (passing π) (site i m) = site ((way S π).symm i) m := by
  have f : ∀ i, fore S (passing π) (site i m) = site (way S π i) m := fun ⟨x, k⟩ => by
    change reroll S.door (tick atPlace _ _ _) = _
    rw [← atPlace_site, only_what_happens_there _ Finset.univ.nodup_toList, ite_eq_left (Finset.mem_toList.mpr (Finset.mem_univ x))]
    change reroll S.door (atPlace x (roll (π x) * site k m * star (roll (π x)))) = _
    rw [roll_site, atPlace_site, reroll_site]; rfl
  refine ⟨f i, ?_⟩
  have := aft_fore S (passing π) (site ((way S π).symm i) m)
  rwa [f, Equiv.apply_symm_apply] at this

/-- **If all only pass by, I learn of what comes by, and of nothing else.** -/
theorem only_what_comes_by (S : Shape X K) (π : X → Equiv.Perm K) (o : X) (h : ℕ) : Asked (MyNote S o h (passing π)) = On (κ := κ) (comes_by S π o h) := by
  have f : ∀ (t : ℕ) i (m : Matrix κ κ ℂ), (fore S (passing π))^[t] (site i m) = site ((way S π)^[t] i) m ∧ (aft S (passing π))^[t] (site i m) = site ((way S π).symm^[t] i) m := fun t i m => by
    induction t with
    | zero => exact ⟨rfl, rfl⟩
    | succ t ih => simp only [Function.iterate_succ_apply', ih.1, ih.2]; exact ⟨(it_goes_its_way S π _ m).1, (it_goes_its_way S π _ m).2⟩
  have : MyNote S o h (passing π) = sites (κ := κ) (comes_by S π o h) := by
    ext x
    constructor
    · rintro ⟨t, ht, k, m, rfl | rfl⟩
      · exact ⟨_, ⟨t, ht, k, Or.inl rfl⟩, m, (f _ _ _).1⟩
      · exact ⟨_, ⟨t, ht, k, Or.inr rfl⟩, m, (f _ _ _).2⟩
    · rintro ⟨_, ⟨t, ht, k, rfl | rfl⟩, m, rfl⟩
      · exact ⟨t, ht, k, m, Or.inl (f _ _ _).1.symm⟩
      · exact ⟨t, ht, k, m, Or.inr (f _ _ _).2.symm⟩
  rw [this]; rfl

omit [DecidableEq κ] [Fintype κ] [Nonempty κ] [Fintype X] in
/-- At each tick no more can come by than I have doors. -/
theorem few_come_by (S : Shape X K) (π : X → Equiv.Perm K) (o : X) (h : ℕ) : (comes_by S π o h).ncard ≤ (2 * h + 1) * Fintype.card K := by
  let A : Finset (X × K) := (Finset.range (h + 1) ×ˢ (Finset.univ : Finset K)).image fun p => (way S π)^[p.1] (o, p.2)
  let B : Finset (X × K) := (Finset.range h ×ˢ (Finset.univ : Finset K)).image fun p => (way S π).symm^[p.1 + 1] (o, p.2)
  have sub : comes_by S π o h ⊆ ((A ∪ B : Finset (X × K)) : Set (X × K)) := by
    rintro i ⟨t, ht, k, rfl | rfl⟩
    · exact Finset.mem_coe.mpr (Finset.mem_union_left _ (Finset.mem_image.mpr ⟨(t, k), by simp; omega, rfl⟩))
    · cases t with
      | zero => exact Finset.mem_coe.mpr (Finset.mem_union_left _ (Finset.mem_image.mpr ⟨(0, k), by simp, rfl⟩))
      | succ t => exact Finset.mem_coe.mpr (Finset.mem_union_right _ (Finset.mem_image.mpr ⟨(t, k), by simp; omega, rfl⟩))
  have a : A.card ≤ (h + 1) * Fintype.card K := Finset.card_image_le.trans (by rw [Finset.card_product, Finset.card_range]; rfl)
  have b : B.card ≤ h * Fintype.card K := Finset.card_image_le.trans (by rw [Finset.card_product, Finset.card_range]; rfl)
  calc _ ≤ (A ∪ B).card := by rw [← Set.ncard_coe_finset]; exact Set.ncard_le_ncard sub (Finset.finite_toSet _)
    _ ≤ A.card + B.card := Finset.card_union_le _ _
    _ ≤ _ := by linarith

/-- **Passing by is enough only where space is as thin as a row.** Within a note of `2h + 1` ticks, a row has `2h + 1` places. As soon as the ball of the note has more places than that, something in it stays hidden from me if all only pass by, whatever way they take: there is a record in the ball that I disturb with none of my questions, and I cannot ask about all that is in the ball. -/
theorem passing_by_is_enough_only_in_a_row [Nonempty K] (S : Shape X K) (π : X → Equiv.Perm K) (o : X) (h : ℕ) (more : 2 * h + 1 < (near S o h).ncard) :
    ∃ i : X × K, i.1 ∈ near S o h ∧ (∀ m : Matrix κ κ ℂ, site i m ∈ Hidden (MyNote S o h (passing (κ := κ) π))) ∧ (Nontrivial κ → Asked (MyNote S o h (passing (κ := κ) π)) ≠ On (At (K := K) (near S o h))) := by
  have big : (comes_by S π o h).ncard < (At (K := K) (near S o h)).ncard := by
    have : At (K := K) (near S o h) = near S o h ×ˢ (Set.univ : Set K) := by ext i; simp [At]
    rw [this, Set.ncard_prod, Set.ncard_univ, Nat.card_eq_fintype_card]
    exact (few_come_by S π o h).trans_lt (Nat.mul_lt_mul_of_pos_right more Fintype.card_pos)
  obtain ⟨i, hi, no⟩ := Set.exists_mem_notMem_of_ncard_lt_ncard big
  have hid : ∀ m : Matrix κ κ ℂ, ∀ y ∈ On (κ := κ) (comes_by S π o h), y * site i m = site i m * y := fun m y hy =>
    ((StarSubalgebra.mem_centralizer_iff ℂ).mp ((only_the_outside_is_hidden _ _).mpr (site_on (S := (comes_by S π o h)ᶜ) no m)) y hy).1
  refine ⟨i, hi, fun m => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun y hy => ?_, fun two e => ?_⟩
  · have : y ∈ On (κ := κ) (comes_by S π o h) := by rw [← only_what_comes_by]; exact StarAlgebra.subset_adjoin ℂ _ hy
    exact ⟨hid m y this, hid m _ (star_mem this)⟩
  · obtain ⟨a, b, ab⟩ := exists_pair_ne κ
    have : site i (single a b 1) ∈ On (κ := κ) (comes_by S π o h) := by rw [← only_what_comes_by, e]; exact site_on hi _
    have := hid (single b a 1) _ this
    rw [site_mul, site_mul, single_mul_single_same, single_mul_single_same] at this
    have := congrFun (congrFun this fun _ => a) fun _ => a
    simp [site, ab.symm] at this

end Passing
end InsideKernel.AnyShape