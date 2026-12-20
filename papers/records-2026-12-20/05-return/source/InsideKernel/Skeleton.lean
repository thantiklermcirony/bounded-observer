import InsideKernel.Roads

/-!
# The skeleton

Strip everything off and this is what stays. There is one law:

> Nothing is ever less than nothing, however many alike travellers go.

And there is one choice: where the cut is. The theorems below say the rest.

* `the_whole`: what follows if the law holds for crowds of every size. A whole has no start, no arrow and no end.
* `the_cut`: what one cut through a whole does to both of its sides.
* `the_part`: what follows if the law can be asked of one traveller only, because the rest lies behind a cut. A part has exactly
  one twist, and that is its arrow.
* `the_clock`: the other half of the twist is a clock. It stands still exactly if nothing is known, and what it reads bounds
  what the part can hold.
* `time_is_between`: only the difference between the clocks of the two sides shows. So nothing shows if both run equally long,
  and if only one of them runs, what the two sides leave together shows it.
* `the_way_back`: every part is one side of a cut through a whole. If the part can do everything that fits into its room, and the
  whole is cut in two equal sides, it is the only one, up to the names on the other side. So the loop closes: from the whole to
  the part and back.
* `every_road` and `every_trajectory` in `Roads.lean`: where one can go from there.
* `gravity_from_two_rulers` in `InsideKernel.lean`: what the clock costs. This one needs premises about nature, and names them.
* `Outside.lean`: what a view from outside would take. Nothing here puts one in.

The joints between them have names too. `same_thing_iff`: the matrices are not brought in from outside. A matrix is nothing
but what can be told apart. `little_turns_quarrel`: whole numbers cannot slide, so a question that can be turned by a little
quarrels with what it was. We read that as chance. `only_one_chance_rule`: there is only one way to reckon with
chances, and it is Born's. `doubt_needs_a_cut` in `Law.lean`: if staying put counts as one, the law leaves no doubt at all. So
whoever reckons with chances sees a part, and two travellers are enough to show it. `quarrel_needs_endless_ways`: where
questions quarrel, there are endlessly many things to do, though the room is finite. `whole_is_a_chord`: whatever a whole does
again and again is a sum of pure turns. `boosts_need_a_cut`: if steps can be stretched exactly by moving, as in relativity,
then some loop has a start. So exact relativity is found only at a cut. `cut_leaves_a_part` and
`every_part_is_cut_from_a_whole`: what a cut leaves obeys the law for one traveller. And what always leaves one traveller with
more than nothing, unless nothing was done, is in finite room one side of something that obeys the law for crowds.
-/

namespace InsideKernel.Reconstruction

open Matrix

open scoped ComplexOrder Kronecker

/-! ## The joints -/

section Joints

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ} {n : ℕ}

/-- **The matrices are the things.** Two ways are the same thing if no loop can tell them apart. That is so exactly if they
have the same matrix. So the matrices of a quantum record are not a picture that is brought in from outside. A matrix is
nothing but what can be told apart from inside. -/
theorem same_thing_iff (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g) (g h : M) :
    thing (fun a b => W (a * b)) g = thing (fun a b => W (a * b)) h ↔ Q.act g = Q.act h := by
  rw [thing_eq_iff]
  constructor
  · intro e
    have d : ∀ b, trace ((Q.act g - Q.act h) * Q.act b) = 0 := fun b => by
      rw [sub_mul, Matrix.trace_sub, ← map_mul, ← map_mul, hQ, hQ, e, sub_self]
    refine sub_eq_zero.mp (Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp ?_)
    rw [Matrix.conjTranspose_sub, ← Q.echo, ← Q.echo, mul_sub, Matrix.trace_sub, d, d, sub_self]
  · intro e b
    rw [← hQ, ← hQ, map_mul, map_mul, e]

/-- A yes-or-no question is its own echo, and asking twice is asking once. So is its matrix. -/
theorem question_matrix (Q : QuantumWeb M n) {e : M} (he : star e * e = e) :
    (Q.act e)ᴴ = Q.act e ∧ Q.act e * Q.act e = Q.act e := by
  have h : (Q.act e)ᴴ * Q.act e = Q.act e := by rw [← Q.echo, ← map_mul, he]
  have self : (Q.act e)ᴴ = Q.act e := by
    have := congrArg Matrix.conjTranspose h
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, h] at this
    exact this.symm
  exact ⟨self, by rwa [self] at h⟩

/-- If something is never below zero, and doing it again and again comes back to what it was, then doing it twice is doing it
once. It is a yes-or-no question. -/
theorem question_of_return {H : Matrix (Fin n) (Fin n) ℂ} (hH : H.PosSemidef) {k m : ℕ} (h : H ^ (k + (m + 1)) = H ^ k) :
    H * H = H := by
  have self : Hᴴ = H := hH.1
  have down : ∀ (j : ℕ) (X : Matrix (Fin n) (Fin n) ℂ), H ^ (j + 1) * X = 0 → H * X = 0 := by
    intro j
    induction j with
    | zero => intro X hX; simpa using hX
    | succ j ih =>
      intro X hX
      refine ih X (Matrix.conjTranspose_mul_self_eq_zero.mp ?_)
      rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_pow, self]
      calc Xᴴ * H ^ (j + 1) * (H ^ (j + 1) * X) = Xᴴ * H ^ j * (H ^ (j + 1 + 1) * X) := by
            rw [pow_succ H j, pow_succ' H (j + 1), pow_succ H j]; simp only [mul_assoc]
        _ = 0 := by rw [hX, mul_zero]
  have first : H * (H ^ (m + 1) - 1) = 0 := down k _ (by
    rw [pow_succ', mul_assoc, mul_sub, ← pow_add, h, mul_one, sub_self, mul_zero])
  have pos : (∑ i ∈ Finset.range (m + 1), H ^ i).PosDef := by
    rw [Finset.sum_range_succ', pow_zero, add_comm]
    exact Matrix.PosDef.one.add_posSemidef (Matrix.posSemidef_sum _ fun i _ => hH.pow (i + 1))
  have com : Commute (∑ i ∈ Finset.range (m + 1), H ^ i) H := Commute.sum_left _ _ _ fun i _ => (Commute.refl H).pow_left i
  have zero : (∑ i ∈ Finset.range (m + 1), H ^ i) * (H * (H - 1)) = 0 := by
    rw [← mul_assoc, com.eq, mul_assoc, geom_sum_mul, first]
  have : H * (H - 1) = 0 := pos.isUnit.mul_right_eq_zero.mp zero
  rwa [mul_sub, mul_one, sub_eq_zero] at this

/-- **If only finitely many things can be told apart, then nothing quarrels.** Going out, back and out again is the same as
going out. And of two yes-or-no questions it never matters which one is asked first. -/
theorem no_quarrel_among_few (law : Law W) [Finite (Thing fun a b : M => W (a * b))] :
    (∀ g b, W (g * star g * g * b) = W (g * b)) ∧
      ∀ e f, star e * e = e → star f * f = f → ∀ b, W (e * f * b) = W (f * e * b) := by
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  have tell : ∀ {g h : M}, Q.act g = Q.act h → ∀ b, W (g * b) = W (h * b) := fun {g h} e b => by
    rw [← hQ, ← hQ, map_mul, map_mul, e]
  have asks : ∀ g, (Q.act g)ᴴ * Q.act g * ((Q.act g)ᴴ * Q.act g) = (Q.act g)ᴴ * Q.act g := by
    intro g
    obtain ⟨k, l, kl, e⟩ := Finite.exists_ne_map_eq_of_infinite
      fun k : ℕ => thing (fun a b : M => W (a * b)) ((star g * g) ^ k)
    wlog lt : k < l generalizing k l
    · exact this l k kl.symm e.symm (lt_of_le_of_ne (not_lt.mp lt) kl.symm)
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_lt lt
    have e' := (same_thing_iff Q hQ _ _).mp e
    rw [map_pow, map_pow, map_mul, Q.echo] at e'
    exact question_of_return (Matrix.posSemidef_conjTranspose_mul_self _) (by rw [← add_assoc]; exact e'.symm)
  refine ⟨fun g => tell ?_, fun e f he hf => tell ?_⟩
  · rw [map_mul, map_mul, Q.echo]
    refine sub_eq_zero.mp (Matrix.conjTranspose_mul_self_eq_zero.mp ?_)
    have a := asks g
    set A := Q.act g
    rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
    calc (Aᴴ * (A * Aᴴ) - Aᴴ) * (A * Aᴴ * A - A)
        = Aᴴ * A * (Aᴴ * A) * (Aᴴ * A) - Aᴴ * A * (Aᴴ * A) - (Aᴴ * A * (Aᴴ * A) - Aᴴ * A) := by noncomm_ring
      _ = 0 := by rw [a, a]; simp
  · obtain ⟨se, pe⟩ := question_matrix Q he
    obtain ⟨sf, pf⟩ := question_matrix Q hf
    have a := asks (f * e)
    rw [map_mul, Matrix.conjTranspose_mul, se, sf] at a
    set P := Q.act e
    set R := Q.act f
    have b : P * R * P * (P * R * P) = P * R * P := by
      have e1 : P * R * (R * P) = P * R * P := by rw [mul_assoc, ← mul_assoc R, pf, mul_assoc]
      rwa [e1] at a
    have c : P * R - P * R * P = 0 := by
      refine Matrix.self_mul_conjTranspose_eq_zero.mp ?_
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, se, sf]
      calc (P * R - P * R * P) * (R * P - P * (R * P))
          = P * (R * R) * P - P * R * P * (R * P) - (P * R * P * (R * P) - P * R * (P * P) * (R * P)) := by noncomm_ring
        _ = P * R * P - P * R * P * (P * R * P) := by
            rw [pf, pe]; simp only [mul_assoc, sub_self, sub_zero]; rw [← mul_assoc P P, pe]
        _ = 0 := by rw [b, sub_self]
    have d : P * R = P * R * P := sub_eq_zero.mp c
    rw [map_mul, map_mul]
    have := congrArg Matrix.conjTranspose d
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, se, sf, ← mul_assoc, ← d] at this
    exact this.symm

/-- **A quarrel needs endlessly many ways.** Let the law hold, so that a place has finite room. Suppose that two yes-or-no
questions quarrel: it matters which one is asked first, and some loop can tell. Then there are endlessly many things to do that
loops can tell apart, even if some of them differ only in how often they come off. That is what is special about a quantum
world: finite room, endless ways. -/
theorem quarrel_needs_endless_ways (law : Law W) {e f : M} (he : star e * e = e) (hf : star f * f = f)
    (quarrel : ∃ b, W (e * f * b) ≠ W (f * e * b)) : Infinite (Thing fun a b : M => W (a * b)) := by
  by_contra few
  rw [not_infinite_iff_finite] at few
  obtain ⟨b, hb⟩ := quarrel
  exact hb ((no_quarrel_among_few law).2 e f he hf b)

/-- **The meter for a quarrel.** Ask two yes-or-no questions one after the other, and then both once more. That never leaves
more than asking both once. It leaves just as much exactly if the two get along: no loop can tell which was asked first. What
is missing is chance: after a yes to the first, the second was neither sure nor excluded. -/
theorem quarrel_meter (law : Law W) {e f : M} (he : star e * e = e) (hf : star f * f = f) :
    W (e * f * (e * f)) ≤ W (e * f) ∧
      (W (e * f * (e * f)) = W (e * f) ↔ ∀ b, W (e * f * b) = W (f * e * b)) := by
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  obtain ⟨se, pe⟩ := question_matrix Q he
  obtain ⟨sf, pf⟩ := question_matrix Q hf
  set P := Q.act e with hP
  set R := Q.act f with hR
  have gap : W (e * f) - W (e * f * (e * f)) = trace ((P * R - P * R * P) * (P * R - P * R * P)ᴴ) := by
    rw [← hQ, ← hQ, ← Matrix.trace_sub]
    simp only [map_mul]
    rw [← hP, ← hR, Matrix.conjTranspose_sub, Matrix.conjTranspose_mul,
      Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, se, sf]
    have e1 : (P * R - P * R * P) * (R * P - P * (R * P)) = P * R * P - P * R * P * R * P := by
      calc (P * R - P * R * P) * (R * P - P * (R * P))
          = P * (R * R) * P - P * R * P * R * P - P * R * P * R * P + P * R * (P * P) * R * P := by noncomm_ring
        _ = P * R * P - P * R * P * R * P := by rw [pe, pf]; abel
    rw [e1, Matrix.trace_sub, Matrix.trace_sub]
    congr 1
    · rw [Matrix.trace_mul_comm (P * R) P, ← mul_assoc, pe]
    · rw [Matrix.trace_mul_comm (P * R * P * R) P]
      simp only [← mul_assoc, pe]
  have pos := (Matrix.posSemidef_self_mul_conjTranspose (P * R - P * R * P)).trace_nonneg
  refine ⟨by rw [← sub_nonneg, gap]; exact pos, fun h b => ?_, fun h => ?_⟩
  · have z : P * R - P * R * P = 0 := by
      refine Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp ?_
      rw [← gap, h, sub_self]
    have d : P * R = P * R * P := sub_eq_zero.mp z
    have d' := congrArg Matrix.conjTranspose d
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, se, sf, ← mul_assoc, ← d] at d'
    rw [← hQ, ← hQ, map_mul, map_mul, map_mul, map_mul, ← hP, ← hR, d']
  · rw [h (e * f), ← hQ, ← hQ, map_mul, map_mul, map_mul, ← hP, ← hR,
      show R * P * (P * R) = R * (P * P) * R by simp only [mul_assoc], pe, mul_assoc, Matrix.trace_mul_comm R, mul_assoc, pf]

/-- **Chance comes from the gentle turn.** Two yes-or-no questions have the same share, and they overlap in all but less than
one. Then they are one and the same question, or they quarrel. The reason is that a shared part would have to be whole. So if a
question can be turned by as little as you like, it quarrels with what it was. We read that as chance. -/
theorem little_turns_quarrel (law : Law W) {e f : M} (he : star e * e = e) (hf : star f * f = f) (same : W e = W f)
    (near : (W e).re - 1 < (W (e * f)).re) :
    (∀ b, W (e * b) = W (f * b)) ∨ ∃ b, W (e * f * b) ≠ W (f * e * b) := by
  by_contra! none
  obtain ⟨⟨b, hb⟩, along⟩ := none
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  obtain ⟨se, pe⟩ := question_matrix Q he
  obtain ⟨sf, pf⟩ := question_matrix Q hf
  have com : Q.act e * Q.act f = Q.act f * Q.act e := by
    rw [← map_mul, ← map_mul]
    exact (same_thing_iff Q hQ _ _).mp (thing_eq_iff.mpr along)
  set P := Q.act e with hP
  set R := Q.act f with hR
  -- what both questions share is a question, and what only the first has is one too
  have counts : Law fun a : Matrix (Fin n) (Fin n) ℂ => trace ((1 : Matrix (Fin n) (Fin n) ℂ) * a) :=
    (only_a_whole_can_be_counted 1).mpr ⟨1, by simp⟩
  have rest : ∀ {A B : Matrix (Fin n) (Fin n) ℂ}, Aᴴ = A → A * A = A → Bᴴ = B → B * B = B → A * B = B * A →
      trace A = W e → trace (A * B) = W (e * f) → A = A * B := by
    intro A B sA pA sB pB c tA tAB
    have q : star (A - A * B) * (A - A * B) = A - A * B := by
      rw [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, sA, sB, ← c]
      calc (A - A * B) * (A - A * B) = A * A - A * A * B - A * (B * A) + A * (B * A) * B := by noncomm_ring
        _ = A - A * B := by rw [← c, pA, ← mul_assoc, pA, mul_assoc, pB]; abel
    obtain ⟨m, hm⟩ := counts.share_whole q
    simp only [one_mul, Matrix.trace_sub, tA, tAB] at hm
    have r := congrArg Complex.re hm
    rw [Complex.sub_re, Complex.natCast_re] at r
    have m0 : m = 0 := by
      have : (m : ℝ) < 1 := by rw [← r]; linarith
      exact_mod_cast (Nat.lt_one_iff.mp (by exact_mod_cast this))
    refine sub_eq_zero.mp (Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp ?_)
    have s : (A - A * B)ᴴ = A - A * B := by
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, sA, sB, ← c]
    rw [s]
    rw [Matrix.star_eq_conjTranspose, s] at q
    rw [q, Matrix.trace_sub, tA, tAB, hm, m0, Nat.cast_zero]
  have e1 : P = P * R := rest se pe sf pf com (by rw [hP, hQ]) (by rw [hP, hR, ← map_mul, hQ])
  have e2 : R = R * P := rest sf pf se pe com.symm (by rw [hR, hQ, same]) (by rw [← com, hP, hR, ← map_mul, hQ])
  have : P = R := by rw [e1, com, ← e2]
  exact hb (by rw [← hQ, ← hQ, map_mul, map_mul, ← hP, ← hR, this])

/-- A yes-or-no question whose share is one has nothing inside it: whatever happens between asking it and asking it again is
only a number. -/
theorem smallest_question {n : ℕ} {P : Matrix (Fin n) (Fin n) ℂ} (self : Pᴴ = P) (again : P * P = P) (small : trace P = 1)
    (X : Matrix (Fin n) (Fin n) ℂ) : P * X * P = trace (P * X) • P := by
  obtain ⟨j, hj⟩ : ∃ j, P j j ≠ 0 := by
    by_contra! h
    have : trace P = 0 := Finset.sum_eq_zero fun i _ => h i
    rw [small] at this
    exact one_ne_zero this
  let u : Fin n → ℂ := fun i => P i j
  have pu : P *ᵥ u = u := funext fun i => congrFun (congrFun again i) j
  have up : star u ᵥ* P = star u := by
    have := congrArg star pu
    rwa [Matrix.star_mulVec, self] at this
  have len : star u ⬝ᵥ u = P j j := by
    conv_rhs => rw [← again, Matrix.mul_apply]
    refine Finset.sum_congr rfl fun i _ => ?_
    have : star (P i j) = P j i := congrFun (congrFun self j) i
    rw [Pi.star_apply, this]
  have real : star (P j j) = P j j := congrFun (congrFun self j) j
  obtain ⟨r, hr⟩ : ∃ r, r = P j j := ⟨_, rfl⟩
  rw [← hr] at hj len real
  have e1 : P = r⁻¹ • Matrix.vecMulVec u (star u) := by
    have l : P * (r⁻¹ • Matrix.vecMulVec u (star u)) = r⁻¹ • Matrix.vecMulVec u (star u) := by
      rw [mul_smul_comm, Matrix.mul_vecMulVec, pu]
    have m : r⁻¹ • Matrix.vecMulVec u (star u) * P = r⁻¹ • Matrix.vecMulVec u (star u) := by
      rw [smul_mul_assoc, Matrix.vecMulVec_mul, up]
    have s : r⁻¹ • Matrix.vecMulVec u (star u) * r⁻¹ • Matrix.vecMulVec u (star u) = r⁻¹ • Matrix.vecMulVec u (star u) := by
      rw [smul_mul_assoc, mul_smul_comm, Matrix.vecMulVec_mul_vecMulVec, len, Matrix.vecMulVec_smul, smul_smul r⁻¹ r,
        inv_mul_cancel₀ hj, one_smul]
    have t : (r⁻¹ • Matrix.vecMulVec u (star u))ᴴ = r⁻¹ • Matrix.vecMulVec u (star u) := by
      rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_vecMulVec, star_star, star_inv₀, real]
    have one : trace (r⁻¹ • Matrix.vecMulVec u (star u)) = 1 := by
      rw [Matrix.trace_smul, Matrix.trace_vecMulVec, dotProduct_comm, len, smul_eq_mul, inv_mul_cancel₀ hj]
    refine sub_eq_zero.mp (Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp ?_)
    rw [Matrix.conjTranspose_sub, self, t, sub_mul, mul_sub, mul_sub, again, l, m, s, sub_self, sub_zero, Matrix.trace_sub,
      small, one, sub_self]
  have e2 : P * X * P = (r⁻¹ * (star u ⬝ᵥ X *ᵥ u)) • P := by
    conv_lhs => rw [e1]
    conv_rhs => rw [e1]
    rw [smul_mul_assoc, smul_mul_assoc, mul_smul_comm, Matrix.vecMulVec_mul, Matrix.vecMulVec_mul_vecMulVec,
      Matrix.vecMulVec_smul, smul_smul, smul_smul, smul_smul, Matrix.dotProduct_mulVec]
    congr 1
    ring
  have e3 : trace (P * X) = r⁻¹ * (star u ⬝ᵥ X *ᵥ u) := by
    conv_lhs => rw [e1]
    rw [smul_mul_assoc, Matrix.trace_smul, Matrix.vecMulVec_mul, Matrix.trace_vecMulVec, dotProduct_comm,
      Matrix.dotProduct_mulVec, smul_eq_mul]
  rw [e2, e3]

/-- What two yes-or-no questions leave together lies between nothing and what the first leaves alone. So the ratio of the two
can be read as a chance. -/
theorem chance_is_a_share (law : Law W) {e f : M} (he : star e * e = e) (hf : star f * f = f) :
    0 ≤ W (e * f) ∧ W (e * f) ≤ W e := by
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  obtain ⟨se, pe⟩ := question_matrix Q he
  obtain ⟨sf, pf⟩ := question_matrix Q hf
  have a1 : (Q.act f * Q.act e)ᴴ * (Q.act f * Q.act e) = Q.act e * Q.act f * Q.act e := by
    rw [Matrix.conjTranspose_mul, se, sf, mul_assoc, ← mul_assoc (Q.act f) (Q.act f), pf, mul_assoc]
  have a2 : ((1 - Q.act f) * Q.act e)ᴴ * ((1 - Q.act f) * Q.act e) = Q.act e - Q.act e * Q.act f * Q.act e := by
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_sub, Matrix.conjTranspose_one, se, sf]
    calc Q.act e * (1 - Q.act f) * ((1 - Q.act f) * Q.act e)
        = Q.act e * Q.act e - 2 • (Q.act e * Q.act f * Q.act e) + Q.act e * (Q.act f * Q.act f) * Q.act e := by noncomm_ring
      _ = Q.act e - Q.act e * Q.act f * Q.act e := by rw [pe, pf]; abel
  have turn : trace (Q.act e * Q.act f * Q.act e) = W (e * f) := by
    rw [Matrix.trace_mul_comm, ← mul_assoc, pe, ← map_mul, hQ]
  constructor
  · rw [← turn, ← a1]
    exact (Matrix.posSemidef_conjTranspose_mul_self _).trace_nonneg
  · rw [← sub_nonneg, ← turn, ← hQ e, ← Matrix.trace_sub, ← a2]
    exact (Matrix.posSemidef_conjTranspose_mul_self _).trace_nonneg

/-- **There is only one way to reckon with chances.** Someone is sure of a smallest record `e`, and reckons with chances `p`.
Ask three things of them. Staying put counts as one. One traveller never comes back with less than nothing. And where no loop
can tell a difference, also not between mixtures, the chances cannot either. Then the chance of everything is what it leaves
together with the record. That is Born's rule. -/
theorem only_one_chance_rule (law : Law W) {e : M} (he : star e * e = e) (small : W e = 1) {p : M → ℂ} (one : p 1 = 1)
    (sure : p e = 1)
    (pos : ∀ (m : ℕ) (g : Fin m → M) (c : Fin m → ℂ), 0 ≤ ∑ i, ∑ j, star (c i) * c j * p (star (g i) * g j))
    (blind : ∀ (m : ℕ) (g : Fin m → M) (c : Fin m → ℂ), (∀ b, ∑ i, c i * W (g i * b) = 0) → ∑ i, c i * p (g i) = 0) (g : M) :
    p g = W (e * g) := by
  have self : star e = e := by
    have := congrArg star he
    rwa [star_mul, star_star, he, eq_comm] at this
  have again : e * e = e := by rwa [self] at he
  have look : ∀ (y : M) (z : ℂ), 0 ≤ p (star y * y) + z * (p (star y) - p (star y * e)) + star z * (p y - p (e * y)) :=
    fun y z => by
      have h := pos 3 ![y, 1, e] ![1, z, -z]
      simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.tail_cons, Matrix.head_cons, star_one, one_mul, mul_one, self, again, star_neg, one, sure] at h
      convert h using 1
      ring
  have after : ∀ y, p y = p (y * e) := fun y => by
    have := slope_zero _ _ _ (look (star y))
    rw [star_star] at this
    exact sub_eq_zero.mp this
  have before : ∀ y, p y = p (e * y) := fun y => sub_eq_zero.mp <| slope_zero (p (star y * y)) _ (p (star y) - p (star y * e))
    fun z => by
      have := look y (star z)
      rw [star_star] at this
      convert this using 1
      ring
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  obtain ⟨se, pe⟩ := question_matrix Q he
  have one_number := blind 2 ![e * g * e, e] ![1, -W (e * g)] fun b => by
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one, one_mul]
    rw [← hQ, ← hQ, ← hQ, map_mul, map_mul, map_mul, map_mul, smallest_question se pe (by rw [hQ, small]), smul_mul_assoc,
      Matrix.trace_smul, smul_eq_mul]
    ring
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one, one_mul, sure, mul_one]
    at one_number
  rw [before, after]
  linear_combination one_number

/-- What a loop leaves after `k` rounds, for all `k` at once: a sum of numbers to the power `k`, each counted a whole number of
times. Steps do not show. -/
theorem powers_of_a_loop (g : Matrix (Fin n) (Fin n) ℂ) : ∃ (S : Finset ℂ) (times : ℂ → ℕ),
    (∀ z ∈ S, ∃ v ≠ 0, g *ᵥ v = z • v) ∧ ∀ k : ℕ, trace (g ^ k) = ∑ z ∈ S, (times z : ℂ) * z ^ k := by
  classical
  let f : Module.End ℂ (Fin n → ℂ) := Matrix.mulVecLin g
  have int : DirectSum.IsInternal fun z : ℂ => f.maxGenEigenspace z :=
    (DirectSum.isInternal_submodule_iff_iSupIndep_and_iSup_eq_top _).mpr
      ⟨f.independent_maxGenEigenspace, Module.End.iSup_maxGenEigenspace_eq_top f⟩
  have fin : {z | f.maxGenEigenspace z ≠ ⊥}.Finite := WellFoundedGT.finite_ne_bot_of_iSupIndep int.submodule_iSupIndep
  refine ⟨fin.toFinset, fun z => Module.finrank ℂ (f.maxGenEigenspace z), fun z hz => ?_, fun k => ?_⟩
  · have hz' : f.maxGenEigenspace z ≠ ⊥ := by simpa using hz
    have e : f.HasEigenvalue z := by
      refine Module.End.hasEigenvalue_iff.mpr fun h => hz' ?_
      rw [Submodule.eq_bot_iff]
      intro v hv
      obtain ⟨j, hj⟩ := (Module.End.mem_maxGenEigenspace f z v).mp hv
      induction j with
      | zero => simpa using hj
      | succ j ih =>
        refine ih ?_
        rw [pow_succ'] at hj
        have : ((f - z • (1 : Module.End ℂ (Fin n → ℂ))) ^ j) v ∈ f.eigenspace z := by
          rw [Module.End.mem_eigenspace_iff]
          exact sub_eq_zero.mp hj
        rw [h, Submodule.mem_bot] at this
        exact this
    obtain ⟨v, hv⟩ := e.exists_hasEigenvector
    exact ⟨v, hv.2, Module.End.mem_eigenspace_iff.mp hv.1⟩
  · have keeps : ∀ z, Set.MapsTo (f ^ k) (f.maxGenEigenspace z) (f.maxGenEigenspace z) := fun z =>
      f.mapsTo_maxGenEigenspace_of_comm ((Commute.refl f).pow_right k) z
    have t : trace (g ^ k) = LinearMap.trace ℂ _ (f ^ k) := by
      rw [← Matrix.mulVecLin_pow, LinearMap.trace_eq_matrix_trace ℂ (Pi.basisFun ℂ (Fin n)), LinearMap.toMatrix_eq_toMatrix',
        Matrix.toMatrix'_mulVecLin]
    rw [t, LinearMap.trace_eq_sum_trace_restrict' int fin keeps]
    refine Finset.sum_congr rfl fun z _ => ?_
    have stay : Set.MapsTo f (f.maxGenEigenspace z) (f.maxGenEigenspace z) := f.mapsTo_maxGenEigenspace_of_comm rfl z
    have pow : (f ^ k).restrict (keeps z) = (f.restrict stay) ^ k := (Module.End.pow_restrict k stay).symm
    have nil : IsNilpotent (f.restrict stay - algebraMap ℂ (Module.End ℂ (f.maxGenEigenspace z)) z) :=
      f.isNilpotent_restrict_maxGenEigenspace_sub_algebraMap z
    have each : ∀ j : ℕ, LinearMap.trace ℂ _ ((f.restrict stay) ^ j) = z ^ j * Module.finrank ℂ (f.maxGenEigenspace z) := by
      intro j
      induction j with
      | zero => rw [pow_zero, pow_zero, one_mul]; exact LinearMap.trace_one ℂ _
      | succ j ih =>
        have := LinearMap.trace_comp_eq_mul_of_commute_of_isNilpotent z ((Commute.refl (f.restrict stay)).pow_left j) nil
        rw [pow_succ, Module.End.mul_eq_comp, this, ih, pow_succ]; ring
    rw [pow, each, mul_comm]

/-- **A whole is a chord.** Let the law hold, and let `g` be something that its echo undoes. Do it again and again. What is
left after `k` rounds is a sum of pure turns, each counted a whole number of times: finitely many notes, and none of them fades. -/
theorem whole_is_a_chord (law : Law W) {g : M} (hg : star g * g = 1) :
    ∃ (notes : Finset ℝ) (times : ℝ → ℕ), ∀ k : ℕ, W (g ^ k) = ∑ T ∈ notes, (times T : ℂ) * Complex.exp (k * T * Complex.I) := by
  classical
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  obtain ⟨S, times, eig, sum⟩ := powers_of_a_loop (Q.act g)
  have u : (Q.act g)ᴴ * Q.act g = 1 := by rw [← Q.echo, ← map_mul, hg, map_one]
  have unit : ∀ z ∈ S, ‖z‖ = 1 := fun z hz => by
    obtain ⟨v, v0, hv⟩ := eig z hz
    have e : star (Q.act g *ᵥ v) ⬝ᵥ (Q.act g *ᵥ v) = star v ⬝ᵥ v := by
      rw [Matrix.star_mulVec, ← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec, u, Matrix.one_mulVec]
    rw [hv, star_smul, smul_dotProduct, dotProduct_smul, smul_smul, smul_eq_mul] at e
    have v1 : star v ⬝ᵥ v ≠ 0 := fun h => v0 (dotProduct_star_self_eq_zero.mp h)
    have z1 : star z * z = 1 := mul_right_cancel₀ v1 (by rw [e, one_mul])
    have : (‖z‖ : ℂ) ^ 2 = 1 := by rw [← Complex.conj_mul', ← z1]; rfl
    have r : ‖z‖ ^ 2 = 1 := by exact_mod_cast this
    exact (pow_eq_one_iff_of_nonneg (norm_nonneg z) two_ne_zero).mp r
  have back : ∀ z ∈ S, Complex.exp (z.arg * Complex.I) = z := fun z hz => by
    have := Complex.norm_mul_exp_arg_mul_I z
    rwa [unit z hz, Complex.ofReal_one, one_mul] at this
  refine ⟨S.image Complex.arg, fun T => times (Complex.exp (T * Complex.I)), fun k => ?_⟩
  rw [← hQ, map_pow, sum, Finset.sum_image fun a ha b hb e => by rw [← back a ha, ← back b hb, e]]
  refine Finset.sum_congr rfl fun z hz => ?_
  change _ = (times (Complex.exp (z.arg * Complex.I)) : ℂ) * _
  rw [back z hz, mul_assoc, Complex.exp_natCast_mul, back z hz]

/-- **Exact boosts need a cut.** In relativity, who moves sees the steps along a ray of light stretched by a factor `exp s`,
for every `s`. Let something do that exactly, let its echo undo it, let staying put leave a definite number, and let small steps
leave nearly that. If the steps do anything at all, then some loop has a start: it matters where it is cut. So exact relativity
is found only in a part, at a cut, and never in a whole that has an account of itself. -/
theorem boosts_need_a_cut (W : M → ℂ) (boost step : ℝ → M) (undo : ∀ s, star (boost s) * boost s = 1) (start : step 0 = 1)
    (smooth : ContinuousAt (fun a => W (step a)) 0) (stretch : ∀ s a, boost s * step a * star (boost s) = step (Real.exp s * a))
    {a : ℝ} (real : W (step a) ≠ W 1) : ∃ g h, W (g * h) ≠ W (h * g) := by
  by_contra none
  push Not at none
  have same : ∀ s, W (step (Real.exp s * a)) = W (step a) := fun s => by
    rw [← stretch, none, ← mul_assoc, undo, one_mul]
  have shrink : Filter.Tendsto (fun s : ℝ => Real.exp s * a) Filter.atBot (nhds 0) := by
    simpa using Real.tendsto_exp_atBot.mul_const a
  have lim := smooth.tendsto.comp shrink
  rw [start] at lim
  exact real (tendsto_nhds_unique (l := (Filter.atBot : Filter ℝ)) (f := fun _ : ℝ => W (step a)) tendsto_const_nhds
    (lim.congr fun s => same s))

/-- **In a whole, exact boosts make steps do nothing.** The same, read the other way: if the law holds for crowds of every
size, and steps can be stretched exactly, then no step leaves anything but what staying put leaves. -/
theorem no_boost_in_a_whole (law : Law W) (boost step : ℝ → M) (undo : ∀ s, star (boost s) * boost s = 1) (start : step 0 = 1)
    (smooth : ContinuousAt (fun a => W (step a)) 0) (stretch : ∀ s a, boost s * step a * star (boost s) = step (Real.exp s * a))
    (a : ℝ) : W (step a) = W 1 := by
  by_contra real
  obtain ⟨g, h, start_matters⟩ := boosts_need_a_cut W boost step undo start smooth stretch real
  exact start_matters (law.start g h)

/-- **Whatever is read along a road, at all times.** Something that can be undone is done again and again, and something is read
after each round. The readings are a sum of arrows, turns and steps, and of nothing else. -/
theorem every_reading_of_a_road (Q : QuantumWeb M n) {g g' : M} (undo : g' * g = 1) (a b : Fin n → ℂ) :
    ∃ (S : Finset ℂ) (c : ℂ → ℕ → ℂ), ∀ k : ℕ,
      a ⬝ᵥ (Q.act (g ^ k) *ᵥ b) = ∑ w ∈ S, Complex.exp (k * w) * ∑ j ∈ Finset.range n, (k.choose j : ℂ) * c w j := by
  have d : (Q.act g).det ≠ 0 := fun h0 => by
    have := congrArg Matrix.det (show Q.act g' * Q.act g = 1 by rw [← map_mul, undo, map_one])
    rw [Matrix.det_mul, h0, mul_zero, Matrix.det_one] at this
    exact zero_ne_one this
  obtain ⟨S, step, road⟩ := every_trajectory (Q.act g) d b
  refine ⟨S, fun w j => a ⬝ᵥ step w j, fun k => ?_⟩
  rw [map_pow, road, dotProduct_sum]
  refine Finset.sum_congr rfl fun w _ => ?_
  rw [dotProduct_smul, smul_eq_mul, dotProduct_sum]
  congr 1
  exact Finset.sum_congr rfl fun j _ => by rw [dotProduct_smul, smul_eq_mul]

/-- **A whole has no clock.** If the law holds for crowds of every size, the clock stands still. -/
theorem no_clock_in_a_whole {p : Fin n → ℝ} (hp : ∀ i, 0 < p i)
    (law : Law fun a : Matrix (Fin n) (Fin n) ℂ => trace (Matrix.diagonal (fun i => (p i : ℂ)) * a)) :
    ∀ t a, tick p t a = a := by
  obtain ⟨m, hm⟩ := (only_a_whole_can_be_counted _).mp law
  have e : ∀ i, (p i : ℂ) = m := fun i => by simpa using congrFun (congrFun hm i) i
  exact (clock_stands_iff p hp).mpr fun i j => by exact_mod_cast (e i).trans (e j).symm

/-- **On a flat sheet every allowed number below 4 belongs to a road that comes home.** -/
theorem flat_sheet_comes_home (g : Matrix (Fin 2) (Fin 2) ℝ) (h : 0 < g.trace ^ 2 / g.det) (h' : g.trace ^ 2 / g.det < 4)
    (never : ∀ k, (∀ j ≤ k, 0 < crowd (g.trace ^ 2 / g.det) j) → 0 ≤ crowd (g.trace ^ 2 / g.det) (k + 1)) :
    ∃ m : ℕ, ∃ c : ℝ, g ^ (m + 1) = c • 1 := by
  rcases flat_sheet h never with h4 | ⟨n, n3, hn⟩
  · exact absurd h4 (not_le.mpr h')
  · obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    exact ⟨m, (closes_after_iff g h h' m).mpr ⟨1, by rw [hn]; push_cast; rw [mul_one]⟩⟩

/-- **Four readings tell whether a road comes home, and when.** Take four readings of a thing that keeps taking the same step,
through any lens. Their cross-ratio is `4 cos² (π k / m)` exactly if the thing is back after `m` steps, up to size and sign. -/
theorem home_from_four_readings (g h : Matrix (Fin 2) (Fin 2) ℝ) (hg : g.det ≠ 0) (hh : h.det ≠ 0) (ψ : ℕ → Fin 2 → ℝ)
    (move : ∀ i, ψ (i + 1) = g *ᵥ ψ i) (bottom : ∀ i < 4, (h *ᵥ ψ i) 1 ≠ 0)
    (moves : shadow (h *ᵥ ψ 1) ≠ shadow (h *ᵥ ψ 0))
    (turns : 0 < four (shadow (h *ᵥ ψ 0)) (shadow (h *ᵥ ψ 1)) (shadow (h *ᵥ ψ 2)) (shadow (h *ᵥ ψ 3)))
    (turns' : four (shadow (h *ᵥ ψ 0)) (shadow (h *ᵥ ψ 1)) (shadow (h *ᵥ ψ 2)) (shadow (h *ᵥ ψ 3)) < 4) (m : ℕ) :
    (∃ c : ℝ, g ^ (m + 1) = c • 1) ↔ ∃ k : ℤ,
      four (shadow (h *ᵥ ψ 0)) (shadow (h *ᵥ ψ 1)) (shadow (h *ᵥ ψ 2)) (shadow (h *ᵥ ψ 3))
        = 4 * Real.cos (Real.pi * k / ((m : ℝ) + 1)) ^ 2 := by
  rw [four_shadows g h hg hh ψ move bottom moves] at turns turns' ⊢
  exact closes_after_iff g turns turns' m

/-- **Every step has one course, read forwards or backwards.** The course is `w = (E + i T) / 2`: an arrow `E` and a turn `T`.
The number of the step is `4 cosh² w`, and it fixes the course up to the direction in which it is read. -/
theorem every_step_has_one_course (g : Matrix (Fin 2) (Fin 2) ℂ) (hg : g.det ≠ 0) :
    ∃ w : ℂ, g.trace ^ 2 / g.det = (2 * Complex.cosh w) ^ 2 ∧ ∀ w' : ℂ, g.trace ^ 2 / g.det = (2 * Complex.cosh w') ^ 2 →
      Complex.exp (2 * w') = Complex.exp (2 * w) ∨ Complex.exp (2 * w') = (Complex.exp (2 * w))⁻¹ := by
  obtain ⟨w, hw⟩ := every_step_has_a_course g hg
  have form : ∀ w : ℂ, (2 * Complex.cosh w) ^ 2 = Complex.exp (2 * w) + 2 + (Complex.exp (2 * w))⁻¹ := fun w => by
    rw [← Complex.exp_neg, Complex.cosh, mul_div_cancel₀ _ two_ne_zero, show 2 * w = w + w by ring, neg_add, Complex.exp_add,
      Complex.exp_add]
    have : Complex.exp w * Complex.exp (-w) = 1 := by rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
    linear_combination 2 * this
  refine ⟨w, hw, fun w' hw' => (same_road_iff (Complex.exp_ne_zero _) (Complex.exp_ne_zero _)).mp ?_⟩
  rw [← form, ← form, ← hw, ← hw']

end Joints

/-! ## From a part back to the whole -/

section WayBack

/-- If two ways always lead equally far, one is the other, turned. -/
theorem equally_far {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V] [FiniteDimensional ℂ V] (A B : V →ₗ[ℂ] V)
    (h : ∀ x, ‖A x‖ = ‖B x‖) : ∃ L : V →ₗᵢ[ℂ] V, ∀ x, L (A x) = B x := by
  have k : LinearMap.ker A ≤ LinearMap.ker B := fun x hx => by
    rw [LinearMap.mem_ker] at hx ⊢
    rw [← norm_eq_zero, ← h, hx, norm_zero]
  let f : LinearMap.range A →ₗ[ℂ] V := (LinearMap.ker A).liftQ B k ∘ₗ A.quotKerEquivRange.symm.toLinearMap
  have hf : ∀ x, f ⟨A x, LinearMap.mem_range_self A x⟩ = B x := fun x => by
    have e : A.quotKerEquivRange.symm ⟨A x, LinearMap.mem_range_self A x⟩ = (LinearMap.ker A).mkQ x := by
      rw [LinearEquiv.symm_apply_eq]; rfl
    change (LinearMap.ker A).liftQ B k (A.quotKerEquivRange.symm ⟨A x, LinearMap.mem_range_self A x⟩) = B x
    rw [e]; rfl
  let L : LinearMap.range A →ₗᵢ[ℂ] V := ⟨f, by
    rintro ⟨_, x, rfl⟩
    exact (congrArg norm (hf x)).trans (h x).symm⟩
  exact ⟨L.extend, fun x => (L.extend_apply ⟨A x, LinearMap.mem_range_self A x⟩).trans (hf x)⟩

/-- **This side cannot read the names on the other side, and nothing else is hidden from it.** Two wholes look the same from
this side exactly if one becomes the other when the things on the other side are renamed. -/
theorem same_part_iff {n : ℕ} (ψ φ : Matrix (Fin n) (Fin n) ℂ) :
    ψ * ψᴴ = φ * φᴴ ↔ ∃ U ∈ Matrix.unitaryGroup (Fin n) ℂ, φ = ψ * U := by
  constructor
  · intro h
    let T := Matrix.toEuclideanCLM (n := Fin n) (𝕜 := ℂ)
    have far : ∀ (χ : Matrix (Fin n) (Fin n) ℂ) x, ‖T χᴴ x‖ ^ 2 = RCLike.re (inner ℂ x (T (χ * χᴴ) x)) := fun χ x => by
      rw [ContinuousLinearMap.apply_norm_sq_eq_inner_adjoint_right, ← ContinuousLinearMap.star_eq_adjoint, ← map_star,
        Matrix.star_eq_conjTranspose, Matrix.conjTranspose_conjTranspose, map_mul]
      rfl
    obtain ⟨L, hL⟩ := equally_far (T ψᴴ : EuclideanSpace ℂ (Fin n) →ₗ[ℂ] EuclideanSpace ℂ (Fin n)) (T φᴴ).toLinearMap fun x =>
      (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp ((far ψ x).trans (by rw [h]; exact (far φ x).symm))
    let V := T.symm L.toContinuousLinearMap
    have hV : T V = L.toContinuousLinearMap := T.apply_symm_apply _
    have iso : star V * V = 1 := EquivLike.injective T (by
      rw [map_mul, map_star, hV, map_one, ContinuousLinearMap.star_eq_adjoint]
      exact (ContinuousLinearMap.norm_map_iff_adjoint_comp_self _).mp fun x => L.norm_map x)
    have move : V * ψᴴ = φᴴ := EquivLike.injective T (ContinuousLinearMap.ext fun x => by
      rw [map_mul, hV]; exact hL x)
    refine ⟨star V, Matrix.mem_unitaryGroup_iff.mpr (by rw [star_star]; exact iso), ?_⟩
    have := congrArg Matrix.conjTranspose move
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, Matrix.conjTranspose_conjTranspose] at this
    exact this.symm
  · rintro ⟨U, hU, rfl⟩
    rw [Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc U, ← Matrix.star_eq_conjTranspose U,
      Matrix.mem_unitaryGroup_iff.mp hU, Matrix.one_mul]

open scoped MatrixOrder Matrix.Norms.L2Operator in
/-- Whatever a part can hold, a whole can be cut so that this side holds it. -/
theorem every_part_has_a_rest {n : ℕ} {ρ : Matrix (Fin n) (Fin n) ℂ} (h : ρ.PosSemidef) :
    ∃ ψ : Matrix (Fin n) (Fin n) ℂ, ψ * ψᴴ = ρ := by
  obtain ⟨ψ, hψ⟩ := CStarAlgebra.nonneg_iff_eq_mul_star_self.mp h.nonneg
  exact ⟨ψ, hψ.symm⟩

/-- **A cut through a whole.** A whole of `n * m` things holds one smallest record: a yes-or-no question whose share is one. It
is written as a table `ψ`, with this side along one edge and the rest along the other. Then whatever is done on the two sides
leaves `trace (ψᴴ * a * ψ * x)`. The other side is read from its other end. -/
theorem cut_through_a_whole {n m : ℕ} (ψ : Matrix (Fin n) (Fin m) ℂ) (one : trace (ψ * ψᴴ) = 1) :
    let e : Matrix (Fin n × Fin m) (Fin n × Fin m) ℂ := Matrix.vecMulVec (fun i => ψ i.1 i.2) (star fun i => ψ i.1 i.2)
    star e * e = e ∧ trace e = 1 ∧
      ∀ (a : Matrix (Fin n) (Fin n) ℂ) (x : Matrix (Fin m) (Fin m) ℂ), trace (e * (a ⊗ₖ xᵀ)) = trace (ψᴴ * a * ψ * x) := by
  intro e
  have len : (star fun i : Fin n × Fin m => ψ i.1 i.2) ⬝ᵥ (fun i => ψ i.1 i.2) = 1 := by
    rw [← one]
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply, dotProduct, Pi.star_apply,
      Fintype.sum_prod_type]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _
  refine ⟨?_, ?_, fun a x => ?_⟩
  · rw [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_vecMulVec, star_star, Matrix.vecMulVec_mul_vecMulVec, len, one_smul]
  · rw [Matrix.trace_vecMulVec, dotProduct_comm, len]
  · have here : trace (e * (a ⊗ₖ xᵀ)) = ∑ i, ∑ j, ∑ k, ∑ l, star (ψ k l) * a k i * ψ i j * x j l := by
      simp only [e, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.kroneckerMap_apply,
        Matrix.transpose_apply, Pi.star_apply, Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ =>
        Finset.sum_congr rfl fun l _ => by ring
    have there : trace (ψᴴ * a * ψ * x) = ∑ l, ∑ j, ∑ i, ∑ k, star (ψ k l) * a k i * ψ i j * x j l := by
      simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply, Finset.sum_mul]
    rw [here, there, Finset.sum_comm]
    refine Eq.trans ?_ Finset.sum_comm
    refine Finset.sum_congr rfl fun j _ => ?_
    refine Eq.trans ?_ Finset.sum_comm
    exact Finset.sum_congr rfl fun i _ => Finset.sum_comm

/-- **What a cut leaves is a part.** Let the law hold for crowds of every size. Hold one record, and read only the loops that
start from it. Then one traveller still never comes back with less than nothing. -/
theorem cut_leaves_a_part {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ} (law : Law W) {e : M} (he : star e * e = e) {m : ℕ}
    (g : Fin m → M) (c : Fin m → ℂ) : 0 ≤ ∑ i, ∑ j, star (c i) * c j * W (e * (star (g i) * g j)) := by
  have self : star e = e := by
    have := congrArg star he
    rwa [star_mul, star_star, he, eq_comm] at this
  have again : e * e = e := by rwa [self] at he
  have h := law 1 m (fun _ => 1) (fun i _ => g i * e) c
  convert h using 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [inv_one, mul_one, side_one, Fin.prod_univ_one, star_mul, self]
  congr 1
  calc W (e * (star (g i) * g j)) = W (e * (e * (star (g i) * g j))) := by rw [← mul_assoc e e, again]
    _ = W (e * (star (g i) * g j) * e) := law.start _ _
    _ = W (e * star (g i) * (g j * e)) := by simp only [mul_assoc]

/-- **Every part is cut from a whole.** Let one traveller always come back with more than nothing, unless nothing was done. Then what the
traveller sees, in finite room, is one side of a whole that obeys the law for crowds of every size. One smallest record is held in it, and what each thing leaves is what that
record leaves. -/
theorem every_part_is_cut_from_a_whole {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]
    [FiniteDimensional ℂ A] (W : A →ₗ[ℂ] ℂ) (pos : ∀ a, a ≠ 0 → 0 < W (star a * a)) (one : W 1 = 1) :
    ∃ (n : ℕ) (π : A →⋆ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ) (e : Matrix (Fin n) (Fin n) ℂ), Function.Injective π ∧
      Law (fun a : Matrix (Fin n) (Fin n) ℂ => trace a) ∧ star e * e = e ∧ trace e = 1 ∧ ∀ a, W a = trace (e * π a) := by
  obtain ⟨n, π, v, inj, hv⟩ := part_is_quantum W pos
  have len : star v ⬝ᵥ v = 1 := by
    have := hv 1
    rwa [one, map_one, Matrix.one_mulVec, eq_comm] at this
  refine ⟨n, π, Matrix.vecMulVec v (star v), inj, ?_, ?_, ?_, fun a => ?_⟩
  · exact (⟨MonoidHom.id _, fun _ => rfl⟩ : QuantumWeb (Matrix (Fin n) (Fin n) ℂ) n).law
  · rw [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_vecMulVec, star_star, Matrix.vecMulVec_mul_vecMulVec, len, one_smul]
  · rw [Matrix.trace_vecMulVec, dotProduct_comm, len]
  · rw [hv, Matrix.trace_mul_comm, Matrix.mul_vecMulVec, Matrix.trace_vecMulVec, dotProduct_comm]

/-- A room of any finite size, in which everything can be done, obeys the law. What a loop leaves is its trace. -/
theorem room_is_lawful (ι : Type) [Fintype ι] [DecidableEq ι] : Law (fun a : Matrix ι ι ℂ => trace a) := by
  let f := Fintype.equivFin ι
  let Q : QuantumWeb (Matrix ι ι ℂ) (Fintype.card ι) :=
    ⟨(Matrix.reindexAlgEquiv ℂ ℂ f : Matrix ι ι ℂ →* Matrix (Fin (Fintype.card ι)) (Fin (Fintype.card ι)) ℂ), fun _ => rfl⟩
  have h := Q.law
  have e : (fun a => (Q.act a).trace) = fun a : Matrix ι ι ℂ => trace a := funext fun a => by
    change trace (a.submatrix f.symm f.symm) = trace a
    exact f.symm.sum_comp fun i => a i i
  rwa [e] at h

end WayBack

/-! ## The skeleton -/

/-- **The whole.** `M` is whatever can be done from here and back, with joining, staying put and echoes. `W` is what each loop
leaves. Let the law hold: nothing is ever less than nothing, however many alike travellers go. Then there is a whole number
`n` with the following.

* Something is carried: one matrix of size `n` for each loop, that joins by multiplying and turns over for the echo, and what
  the loop leaves is its trace.
* Two loops have the same matrix exactly if no loop can tell them apart. The matrices are nothing but what can be told.
* Whoever carries the same, carries this, up to names.
* Staying put leaves `n`.
* Loops have no starting point.
* Backwards is the mirror image of forwards. There is no arrow.
* The share of every yes-or-no question is a whole number, at most `n`.
* Whatever can be undone by its echo is a chord: a sum of pure turns, each counted a whole number of times.
* It comes back, as closely as you like, as late as you like.
* And it stretches nothing. -/
theorem the_whole {M : Type*} [Monoid M] [StarMul M] (W : M → ℂ) (law : Law W) :
    ∃ n : ℕ,
      (∃ Q : QuantumWeb M n, (∀ g, (Q.act g).trace = W g) ∧
        (∀ g h, (∀ b, W (g * b) = W (h * b)) ↔ Q.act g = Q.act h) ∧
        ∀ P : QuantumWeb M n, (∀ g, (P.act g).trace = W g) →
          ∃ U : Matrix (Fin n) (Fin n) ℂ, Uᴴ * U = 1 ∧ U * Uᴴ = 1 ∧ ∀ g, P.act g = Uᴴ * Q.act g * U) ∧
      W 1 = n ∧
      (∀ g h, W (g * h) = W (h * g)) ∧
      (∀ g, W (star g) = star (W g)) ∧
      (∀ e, star e * e = e → ∃ m : ℕ, m ≤ n ∧ W e = m) ∧
      ∀ g, star g * g = 1 →
        (∃ (notes : Finset ℝ) (times : ℝ → ℕ), ∀ k : ℕ, W (g ^ k) = ∑ T ∈ notes, (times T : ℂ) * Complex.exp (k * T * Complex.I)) ∧
        (∀ ε > 0, ∀ T : ℕ, ∃ t > T, ‖W (g ^ t) - n‖ < ε) ∧
        ∀ x (c : ℂ), (∀ b, W (g * x * star g * b) = c * W (x * b)) → ‖c‖ = 1 ∨ ∀ b, W (x * b) = 0 := by
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  refine ⟨n, ⟨Q, hQ, fun g h => thing_eq_iff.symm.trans (same_thing_iff Q hQ g h), fun P hP => Q.unique P H hQ hP⟩, H.one,
    law.start, fun g => ?_, fun e he => ?_, fun g hg => ?_⟩
  · rw [← hQ, ← hQ, Q.echo, Matrix.trace_conjTranspose]
  · obtain ⟨m, hm⟩ := law.share_whole he
    refine ⟨m, ?_, hm⟩
    have p : (Q.act e)ᴴ * Q.act e = Q.act e := by rw [← Q.echo, ← map_mul, he]
    have s : (Q.act e)ᴴ = Q.act e := by
      have := congrArg Matrix.conjTranspose p
      rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, p] at this
      exact this.symm
    have q : (1 - Q.act e)ᴴ * (1 - Q.act e) = 1 - Q.act e := by
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, sub_mul, mul_sub, mul_sub, p, s]; simp
    have pos := (Matrix.posSemidef_conjTranspose_mul_self (1 - Q.act e)).trace_nonneg
    rw [q, Matrix.trace_sub, Matrix.trace_one, hQ, hm, Fintype.card_fin, sub_nonneg] at pos
    exact_mod_cast pos
  · have u : Q.act g ∈ Matrix.unitaryGroup (Fin n) ℂ := Matrix.mem_unitaryGroup_iff'.mpr (by
      rw [Matrix.star_eq_conjTranspose, ← Q.echo, ← map_mul, hg, map_one])
    refine ⟨whole_is_a_chord law hg, fun ε hε T => ?_, fun x c h => ?_⟩
    · obtain ⟨t, ht, back⟩ := value_comes_back (Q.act g) u hε T
      exact ⟨t, ht, by rwa [← map_pow, hQ] at back⟩
    · by_cases x0 : Q.act x = 0
      · exact Or.inr fun b => by rw [← hQ, map_mul, x0, zero_mul, Matrix.trace_zero]
      left
      refine nothing_stretches (Q.act g) (Q.act x) u x0 ?_
      have e : Q.act g * Q.act x * star (Q.act g) = Q.act (g * x * star g) := by
        rw [Matrix.star_eq_conjTranspose, ← Q.echo, ← map_mul, ← map_mul]
      have d : ∀ b, trace ((Q.act (g * x * star g) - c • Q.act x) * Q.act b) = 0 := fun b => by
        rw [sub_mul, Matrix.trace_sub, smul_mul_assoc, Matrix.trace_smul, ← map_mul, ← map_mul, hQ, hQ, h, smul_eq_mul,
          sub_self]
      rw [e]
      refine sub_eq_zero.mp (Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp ?_)
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, ← Q.echo, ← Q.echo, mul_sub, Matrix.trace_sub, d,
        mul_smul_comm, Matrix.trace_smul, d, smul_zero, sub_zero]

/-- **The cut.** A whole `ψ` is cut in two: this side and the other side. Both sides carry the same number `n` of things, and
neither rules any of them out.

* What this side can tell is weighed by `ψ ψᴴ`. What the other can tell is weighed by `ψᴴ ψ`.
* The two are unsure to the same degree.
* This side has a twist.
* The other side has the opposite one. Twist both, and nothing in the whole has changed.
* There is no twist exactly if this side is equally unsure of everything.
* What this side can tell could stand as a whole of its own exactly if it is equally unsure of everything and counts in whole
  units. -/
theorem the_cut {n : ℕ} (ψ : Matrix (Fin n) (Fin n) ℂ) (h : ψ.det ≠ 0) :
    (∀ a, trace (ψᴴ * a * ψ) = trace (ψ * ψᴴ * a)) ∧
      loopPoly (ψ * ψᴴ) = loopPoly (ψᴴ * ψ) ∧
      (∀ a b, trace (ψ * ψᴴ * (a * b)) = trace (ψ * ψᴴ * (b * (ψ * ψᴴ * a * (ψ * ψᴴ)⁻¹)))) ∧
      (∀ a x, trace (ψᴴ * (ψ * ψᴴ * a * (ψ * ψᴴ)⁻¹) * ψ * (ψᴴ * ψ * x * (ψᴴ * ψ)⁻¹)) = trace (ψᴴ * a * ψ * x)) ∧
      ((∀ a b, trace (ψ * ψᴴ * (a * b)) = trace (ψ * ψᴴ * (b * a))) ↔ ∃ c : ℂ, ψ * ψᴴ = c • 1) ∧
      (Law (fun a => trace (ψ * ψᴴ * a)) ↔ ∃ m : ℕ, ψ * ψᴴ = (m : ℂ) • 1) :=
  ⟨fun a => (two_clocks_cancel ψ a 1 h).1, same_ignorance ψ,
    fun a b => part_twist _ a b (by
      rw [Matrix.det_mul, Matrix.det_conjTranspose]; exact mul_ne_zero h (star_ne_zero.mpr h)),
    fun a x => (two_clocks_cancel ψ a x h).2, no_start_iff_unsure _, only_a_whole_can_be_counted _⟩

/-- **The part.** `A` is whatever can be done on this side of a cut: a finite part that can be added, joined and echoed. `W` is
what each thing leaves. Of the law, only this much can be asked: one traveller goes out and comes back, and that leaves more
than nothing, unless nothing was done. Then the following holds.

* The part is a quantum record, and the observer stands in one state `v` of it.
* It has exactly one twist `σ`, which says what becomes of a thing that is carried round the loop, from before to after.
* The twist changes nothing that can be told of one thing alone.
* It never turns anything. It only stretches. That is the arrow.
* The echo undoes it: a film run backwards shows the arrow reversed.
* It is something that the part could do itself: `ρ`, then the thing, then `ρ` undone.
* Whoever weighs the same things differently has the same twist, up to what they can do themselves.
* Whatever leaves the part undisturbed is its mirror image.
* There is no twist exactly if loops have no starting point, and exactly if every way weighs as much as its echo.
* If the law holds for crowds of every size, there is no twist: nothing was cut off.
* If order never matters, there is no twist either. -/
theorem the_part {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] [FiniteDimensional ℂ A] (W : A →ₗ[ℂ] ℂ)
    (one : ∀ a, a ≠ 0 → 0 < W (star a * a)) :
    (∃ (n : ℕ) (π : A →⋆ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ) (v : Fin n → ℂ),
      Function.Injective π ∧ ∀ a, W a = star v ⬝ᵥ (π a *ᵥ v)) ∧
    ∃ σ : A ≃ₐ[ℂ] A, (∀ a b, W (a * b) = W (b * σ a)) ∧
      (∀ τ : A ≃ₐ[ℂ] A, (∀ a b, W (a * b) = W (b * τ a)) → τ = σ) ∧
      (∀ a, W (σ a) = W a) ∧
      (∀ a, a ≠ 0 → ∀ c : ℂ, σ a = c • a → 0 < c) ∧
      (∀ a, star (σ a) = σ.symm (star a)) ∧
      (∃ ρ : Aˣ, star (ρ : A) = ρ ∧ ∀ a, σ a = ρ * a * ↑ρ⁻¹) ∧
      (∀ (u : Aˣ) (σ' : A → A), (∀ a b, W (u * (a * b)) = W (u * (b * σ' a))) → ∀ a, σ' a = σ u * σ a * σ ↑u⁻¹) ∧
      (∀ f : A → A, (∀ a x, f (a * x) = a * f x) → ∀ x, f x = x * f 1) ∧
      [∀ a, σ a = a, ∀ a b, W (a * b) = W (b * a), ∀ a, W (a * star a) = W (star a * a)].TFAE ∧
      (Law (fun a => W a) → ∀ a, σ a = a) ∧
      ((∀ a b : A, a * b = b * a) → ∀ a, σ a = a) := by
  obtain ⟨σ, hσ, only⟩ := twist_exists W one
  have after := sharp_after W one
  have still := no_twist_iff W after (σ := σ) hσ
  refine ⟨part_is_quantum W one, σ, hσ, only, twist_keeps_the_reading W hσ, fun a ha c h => (twist_only_stretches W one hσ ha h).2,
    echo_undoes_the_twist W one σ hσ, ?_, fun u σ' h a => one_twist_for_all W after (σ := σ.toAlgHom) hσ u h a,
    fun f h => undisturbed_is_mirror h, ?_, fun law => still.mpr law.start, fun o => no_order_no_twist W o after hσ⟩
  · obtain ⟨ρ, self, hρ⟩ := twist_is_inside W one
    exact ⟨ρ, self, fun a => after _ _ fun b => by rw [← hσ, ← hρ]⟩
  · tfae_have 1 ↔ 2 := still
    tfae_have 3 ↔ 2 := whole_iff_echo_as_heavy W
    tfae_finish

/-- **The clock.** A part weighs `n` things by `p`. The evidence for one thing against another is the logarithm of the ratio of
their weights. The twist stretches each way by the exponential of the evidence. The other half of the twist turns each way by
the evidence, once in every unit of time.

* That is a clock: its times add, and it keeps joins, echoes and every value that the part can read.
* It stands still exactly if the part is equally unsure of everything.
* It stands still if the law holds for crowds of every size. So a whole has no clock.
* What it reads bounds what the part can hold: change the weights, and uncertainty grows by no more than the reading of the
  clock.
* For a small change the two are equal. -/
theorem the_clock {n : ℕ} (p : Fin n → ℝ) (hp : ∀ i, 0 < p i) :
    ((∀ s t a, tick p (s + t) a = tick p s (tick p t a)) ∧ (∀ a, tick p 0 a = a) ∧
      (∀ t a b, tick p t (a * b) = tick p t a * tick p t b) ∧ (∀ t a, tick p t aᴴ = (tick p t a)ᴴ) ∧
      (∀ t a, trace (Matrix.diagonal (fun i => (p i : ℂ)) * tick p t a) = trace (Matrix.diagonal (fun i => (p i : ℂ)) * a)) ∧
      ∀ (a : Matrix (Fin n) (Fin n) ℂ) i j, (Matrix.diagonal (fun i => (p i : ℂ)) * a * (Matrix.diagonal fun i => (p i : ℂ))⁻¹) i j
        = Complex.exp (Real.log (p i / p j)) * a i j) ∧
      ((∀ t a, tick p t a = a) ↔ ∀ i j, p i = p j) ∧
      (Law (fun a : Matrix (Fin n) (Fin n) ℂ => trace (Matrix.diagonal (fun i => (p i : ℂ)) * a)) → ∀ t a, tick p t a = a) ∧
      (∀ q : Fin n → ℝ, (∀ i, 0 ≤ q i) → ∑ i, q i = ∑ i, p i →
        ∑ i, Real.negMulLog (q i) - ∑ i, Real.negMulLog (p i) ≤ ∑ i, (q i - p i) * -Real.log (p i)) ∧
      ∀ d : Fin n → ℝ, ∑ i, d i = 0 →
        HasDerivAt (fun t : ℝ => ∑ i, Real.negMulLog (p i + t * d i)) (∑ i, d i * -Real.log (p i)) 0 :=
  ⟨part_has_a_clock p hp, clock_stands_iff p hp, no_clock_in_a_whole hp, fun q hq same => clock_bounds_the_news p q hp hq same,
    fun d same => first_law_of_the_cut p d hp same⟩

/-- **Time is between the two sides.** A whole is cut in two, and this side weighs its things by `p`. Let the clock of this side
run for `s` and the clock of the other side for `t`. What the two sides leave together depends only on the difference. So if
both run equally long, nothing in the whole shows it. If only one of them runs, what the two sides leave together shows it, unless
the clock changes nothing at all. -/
theorem time_is_between {n : ℕ} (p : Fin n → ℝ) (hp : ∀ i, 0 < p i) :
    let ψ : Matrix (Fin n) (Fin n) ℂ := Matrix.diagonal fun i => (Real.sqrt (p i) : ℂ)
    ψ * ψᴴ = Matrix.diagonal (fun i => (p i : ℂ)) ∧
      (∀ s t a x, trace (ψᴴ * tick p s a * ψ * tick p t x) = trace (ψᴴ * tick p (s - t) a * ψ * x)) ∧
      ∀ s a, (∀ x, trace (ψᴴ * tick p s a * ψ * x) = trace (ψᴴ * a * ψ * x)) ↔ tick p s a = a := by
  intro ψ
  have self : ψᴴ = ψ := by
    rw [Matrix.diagonal_conjTranspose]
    exact congrArg Matrix.diagonal (funext fun i => Complex.conj_ofReal _)
  have read : ∀ A X : Matrix (Fin n) (Fin n) ℂ,
      trace (ψᴴ * A * ψ * X) = ∑ i, ∑ j, (Real.sqrt (p i) : ℂ) * A i j * (Real.sqrt (p j) : ℂ) * X j i := fun A X => by
    rw [self]
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply (M := ψ * A * ψ), ψ, Matrix.mul_diagonal, Matrix.diagonal_mul]
  refine ⟨?_, fun s t a x => ?_, fun s a => ⟨fun h => ?_, fun h x => by rw [h]⟩⟩
  · rw [self, Matrix.diagonal_mul_diagonal]
    refine congrArg Matrix.diagonal (funext fun i => ?_)
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (hp i).le]
  · rw [read, read]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    have back : Real.log (p j / p i) = -Real.log (p i / p j) := by
      rw [← Real.log_inv, inv_div]
    have e : Complex.exp (Real.log (p i / p j) * (s - t : ℝ) * Complex.I)
        = Complex.exp (Real.log (p i / p j) * s * Complex.I) * Complex.exp (Real.log (p j / p i) * t * Complex.I) := by
      rw [← Complex.exp_add, back]
      congr 1
      push_cast
      ring
    simp only [tick, Matrix.of_apply]
    rw [e]
    ring
  · ext i j
    have := h (Matrix.single j i 1)
    rw [read, read] at this
    have pick : ∀ A : Matrix (Fin n) (Fin n) ℂ, ∑ k, ∑ l, (Real.sqrt (p k) : ℂ) * A k l * (Real.sqrt (p l) : ℂ)
        * (Matrix.single j i (1 : ℂ)) l k = (Real.sqrt (p i) : ℂ) * A i j * (Real.sqrt (p j) : ℂ) := fun A => by
      rw [Finset.sum_eq_single i, Finset.sum_eq_single j, Matrix.single_apply_same, mul_one]
      · exact fun l _ hl => by simp [hl.symm]
      · exact fun hj => (hj (Finset.mem_univ _)).elim
      · exact fun k _ hk => Finset.sum_eq_zero fun l _ => by simp [hk.symm]
      · exact fun hi => (hi (Finset.mem_univ _)).elim
    rw [pick, pick] at this
    have r : ∀ k, (Real.sqrt (p k) : ℂ) ≠ 0 := fun k => Complex.ofReal_ne_zero.mpr (Real.sqrt_pos.mpr (hp k)).ne'
    exact mul_left_cancel₀ (r i) (mul_right_cancel₀ (r j) this)

/-- **The way back.** A part holds `ρ`. That is never below zero, and staying put counts as one. Then there is a whole from which
the part is cut.

* It is a room of `n * n` things, and it obeys the law for crowds of every size.
* One smallest record `e` is held in it. The part is one side of it: what is done on this side leaves what `ρ` says.
* What is done on both sides together is read off one table `ψ`, with this side along one edge and the rest along the other.
* Any other such whole is the same, up to the names of the things on the other side.

So the mathematics always supplies a rest, and in this sense only one. That nature does too is a bet: it is the fourth rule. -/
theorem the_way_back {n : ℕ} {ρ : Matrix (Fin n) (Fin n) ℂ} (h : ρ.PosSemidef) (one : trace ρ = 1) :
    ∃ ψ : Matrix (Fin n) (Fin n) ℂ, ψ * ψᴴ = ρ ∧
      Law (fun a : Matrix (Fin n × Fin n) (Fin n × Fin n) ℂ => trace a) ∧
      (∃ e : Matrix (Fin n × Fin n) (Fin n × Fin n) ℂ, star e * e = e ∧ trace e = 1 ∧
        (∀ a : Matrix (Fin n) (Fin n) ℂ, trace (e * (a ⊗ₖ (1 : Matrix (Fin n) (Fin n) ℂ))) = trace (ρ * a)) ∧
        ∀ a x : Matrix (Fin n) (Fin n) ℂ, trace (e * (a ⊗ₖ xᵀ)) = trace (ψᴴ * a * ψ * x)) ∧
      ∀ φ : Matrix (Fin n) (Fin n) ℂ, φ * φᴴ = ρ → ∃ U ∈ Matrix.unitaryGroup (Fin n) ℂ, φ = ψ * U := by
  obtain ⟨ψ, hψ⟩ := every_part_has_a_rest h
  obtain ⟨q, t, both⟩ := cut_through_a_whole ψ (by rw [hψ, one])
  refine ⟨ψ, hψ, room_is_lawful _, ⟨_, q, t, fun a => ?_, both⟩, fun φ hφ => (same_part_iff ψ φ).mp (hψ.trans hφ.symm)⟩
  rw [← Matrix.transpose_one, both, Matrix.mul_one, Matrix.trace_mul_comm, ← Matrix.mul_assoc, hψ]

end InsideKernel.Reconstruction
