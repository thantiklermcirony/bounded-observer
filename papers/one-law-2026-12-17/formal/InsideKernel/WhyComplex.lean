import InsideKernel.Capacity

/-!
# Where complex numbers come from

Everything here starts from real numbers: real values, real weights, and an echo that has the same
value as its trip. Two records are held together. The readings of each are independent, and every
joint reading is fixed by pairs of local ones ("the whole equals its overlaps").

* `Joint.directed`: if both records have readings that do not commute, the first contains something
  that commutes with all of it and changes sign under the echo.
* `Joint.complex`: if that record is also undivided, it contains `J` with `J * J = -1`, unique up to
  sign, and everything in it is a reading plus `J` times a reading. These are the complex numbers,
  with the echo as conjugation.
* `Joint.shared`: the two records have the same `J`, up to sign.
* `RealWeb.quantum`: with real values and real weights the rules already give the quantum form.
* `pair_joint`, `pair_nonclassical`, `pair_undivided`: two two-level records meet every premise.
-/

namespace InsideKernel.Reconstruction

theorem riesz_aux {E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
    (b : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (P : Submodule ℝ E) (h : ∀ j ∈ P, (∀ x ∈ P, b j x = 0) → j = 0)
    (g : E →ₗ[ℝ] ℝ) : ∃ j ∈ P, ∀ x ∈ P, b j x = g x := by
  let f : P →ₗ[ℝ] Module.Dual ℝ P :=
    { toFun := fun j => (b j).comp P.subtype
      map_add' := fun x y => by ext z; simp
      map_smul' := fun r x => by ext z; simp }
  have hf : Function.Injective f := by
    rw [injective_iff_map_eq_zero]
    intro j hj
    refine Subtype.ext (h j j.2 fun x hx => ?_)
    exact LinearMap.congr_fun hj ⟨x, hx⟩
  have hs : Function.Surjective f :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank
      (Subspace.dual_finrank_eq (K := ℝ) (V := P)).symm).mp hf
  obtain ⟨j, hj⟩ := hs (g.comp P.subtype)
  exact ⟨j, j.2, fun x hx => LinearMap.congr_fun hj ⟨x, hx⟩⟩

section Joint

variable {C : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C]

/-- Two records `A` and `B` held together in `C`, with real values `S`. -/
structure Joint (S : C →ₗ[ℝ] ℝ) (A B : StarSubalgebra ℝ C) : Prop where
  /-- Rule 1. -/
  cyc : ∀ a b, S (a * b) = S (b * a)
  /-- A trip and its echo have the same value. -/
  echo : ∀ a, S (star a) = S a
  /-- Rule 2, with real weights, once things nothing can tell apart are identified. -/
  pos : ∀ a, a ≠ 0 → 0 < S (star a * a)
  /-- The two records do not disturb each other. -/
  comm : ∀ a ∈ A, ∀ b ∈ B, a * b = b * a
  /-- Their readings are independent. -/
  indep : ∀ a ∈ A, ∀ b ∈ B, star a = a → star b = b → S (a * b) * S 1 = S a * S b
  /-- The whole equals its overlaps: joint readings are combinations of pairs of local ones. -/
  overlaps : ∀ c, star c = c →
    c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, star a = a ∧ star b = b ∧ x = a * b}

/-- Some readings do not commute. A classical record has no such pair. -/
def NonClassical (A : StarSubalgebra ℝ C) : Prop :=
  ∃ a ∈ A, ∃ b ∈ A, star a = a ∧ star b = b ∧ a * b ≠ b * a

/-- No reading splits the record into separate sectors. -/
def Undivided (A : StarSubalgebra ℝ C) : Prop :=
  ∀ z ∈ A, star z = z → (∀ a ∈ A, z * a = a * z) → ∃ r : ℝ, z = r • (1 : C)

variable {S : C →ₗ[ℝ] ℝ} {A B : StarSubalgebra ℝ C} (H : Joint S A B)
include H

theorem Joint.zero {d : C} (h : S (star d * d) = 0) : d = 0 := by
  by_contra h0; exact absurd h (H.pos d h0).ne'

theorem Joint.flip (H' : ∀ c, star c = c →
    c ∈ Submodule.span ℝ {x | ∃ b ∈ B, ∃ a ∈ A, star b = b ∧ star a = a ∧ x = b * a}) :
    Joint S B A where
  cyc := H.cyc
  echo := H.echo
  pos := H.pos
  comm b hb a ha := (H.comm a ha b hb).symm
  indep b hb a ha h1 h2 := by rw [← H.comm a ha b hb, H.indep a ha b hb h2 h1, mul_comm]
  overlaps := H'

theorem Joint.symm : Joint S B A := by
  refine H.flip fun c hc => ?_
  refine Submodule.span_mono ?_ (H.overlaps c hc)
  rintro x ⟨a, ha, b, hb, h1, h2, rfl⟩
  exact ⟨b, hb, a, ha, h2, h1, H.comm a ha b hb⟩

/-- Every linear question about a part of `C` is asked by some member of that part. -/
theorem Joint.riesz [FiniteDimensional ℝ C] (P : Submodule ℝ C) (hP : ∀ x ∈ P, star x ∈ P)
    (g : C →ₗ[ℝ] ℝ) : ∃ j ∈ P, ∀ x ∈ P, S (j * x) = g x := by
  refine riesz_aux ((LinearMap.mul ℝ C).compr₂ S) P (fun j hj h => H.zero ?_) g
  rw [H.cyc]
  exact h (star j) (hP j hj)

/-- Whatever in `B` changes sign under the echo, and is seen from `A`, leaves a mark inside `A`. -/
theorem Joint.mark [FiniteDimensional ℝ C] {y : C} (hy : y ∈ B) (hs : star y = -y) :
    ∃ j ∈ A, star j = -j ∧ (∀ a ∈ A, j * a = a * j) ∧ ∀ x ∈ A, S (j * x) = S (x * y) := by
  obtain ⟨j, hj, key⟩ := H.riesz A.toSubalgebra.toSubmodule (fun x hx => star_mem (s := A) hx)
    (S.comp (LinearMap.mulRight ℝ y))
  change j ∈ A at hj
  replace key : ∀ x ∈ A, S (j * x) = S (x * y) := key
  refine ⟨j, hj, ?_, fun a ha => ?_, key⟩
  · have hd : star j + j ∈ A := add_mem (star_mem hj) hj
    have h0 : ∀ x ∈ A, S ((star j + j) * x) = 0 := fun x hx => by
      have e : S (star j * x) = - S (x * y) := by
        rw [← H.echo, star_mul, star_star, H.cyc, key _ (star_mem hx), ← H.echo, star_mul, star_star,
          hs, H.cyc, mul_neg, map_neg]
      rw [add_mul, map_add, e, key x hx, neg_add_cancel]
    have := H.zero (d := star j + j) (by rw [H.cyc]; exact h0 _ (star_mem hd))
    exact eq_neg_of_add_eq_zero_left this
  · have hd : j * a - a * j ∈ A := sub_mem (mul_mem hj ha) (mul_mem ha hj)
    have h0 : ∀ x ∈ A, S ((j * a - a * j) * x) = 0 := fun x hx => by
      have e1 : S (j * a * x) = S (a * x * y) := by rw [mul_assoc, key _ (mul_mem ha hx)]
      have e2 : S (a * j * x) = S (a * x * y) := by
        rw [mul_assoc, H.cyc, mul_assoc, key _ (mul_mem hx ha), mul_assoc, H.cyc, mul_assoc,
          ← H.comm x hx y hy, ← mul_assoc]
      rw [sub_mul, map_sub, e1, e2, sub_self]
    exact sub_eq_zero.mp (H.zero (by rw [H.cyc]; exact h0 _ (star_mem hd)))

/-- **Direction is forced.** If two records with non-commuting readings can be held together so that
the whole equals its overlaps, each contains something central that the echo reverses. -/
theorem Joint.directed [FiniteDimensional ℝ C] (hA : NonClassical A) (hB : NonClassical B) :
    ∃ j ∈ A, j ≠ 0 ∧ star j = -j ∧ ∀ a ∈ A, j * a = a * j := by
  obtain ⟨a, ha, a', ha', sa, sa', hne⟩ := hA
  obtain ⟨b, hb, b', hb', sb, sb', hne'⟩ := hB
  by_contra hno
  push Not at hno
  have claim : ∀ x ∈ A, ∀ y ∈ B, star y = -y → S (x * y) = 0 := by
    intro x hx y hy hs
    obtain ⟨j, hj, h1, h2, h3⟩ := H.mark hy hs
    have : j = 0 := by
      by_contra h0
      obtain ⟨w, hw, hw'⟩ := hno j hj h0 h1
      exact hw' (h2 w hw)
    rw [← h3 x hx, this, zero_mul, map_zero]
  set k := a * a' - a' * a with hk
  set l := b * b' - b' * b with hl
  have kA : k ∈ A := sub_mem (mul_mem ha ha') (mul_mem ha' ha)
  have lB : l ∈ B := sub_mem (mul_mem hb hb') (mul_mem hb' hb)
  have sk : star k = -k := by rw [hk, star_sub, star_mul, star_mul, sa, sa', neg_sub]
  have sl : star l = -l := by rw [hl, star_sub, star_mul, star_mul, sb, sb', neg_sub]
  have k0 : k ≠ 0 := sub_ne_zero.mpr hne
  have l0 : l ≠ 0 := sub_ne_zero.mpr hne'
  have one0 : (1 : C) ≠ 0 := fun h => k0 (by rw [← mul_one k, h, mul_zero])
  have S1 : S 1 ≠ 0 := by
    have := H.pos 1 one0
    rw [star_one, one_mul] at this; exact this.ne'
  have ckl := H.comm k kA l lB
  have skl : star (k * l) = k * l := by rw [star_mul, sk, sl, neg_mul_neg, ckl]
  have pairs : ∀ s ∈ A, ∀ t ∈ B, star s = s → star t = t → S (k * l * (s * t)) = 0 := by
    intro s hs t ht ss st
    obtain ⟨p, dp⟩ : ∃ p, p = k * s - s * k := ⟨_, rfl⟩
    obtain ⟨q, dq⟩ : ∃ q, q = k * s + s * k := ⟨_, rfl⟩
    obtain ⟨p', dp'⟩ : ∃ p', p' = l * t - t * l := ⟨_, rfl⟩
    obtain ⟨q', dq'⟩ : ∃ q', q' = l * t + t * l := ⟨_, rfl⟩
    have hp : p ∈ A := dp ▸ sub_mem (mul_mem kA hs) (mul_mem hs kA)
    have hq : q ∈ A := dq ▸ add_mem (mul_mem kA hs) (mul_mem hs kA)
    have hp' : p' ∈ B := dp' ▸ sub_mem (mul_mem lB ht) (mul_mem ht lB)
    have hq' : q' ∈ B := dq' ▸ add_mem (mul_mem lB ht) (mul_mem ht lB)
    have sp : star p = p := by
      simp only [dp, star_sub, star_mul, sk, ss, mul_neg, neg_mul]; abel
    have sq : star q = -q := by
      simp only [dq, star_add, star_mul, sk, ss, mul_neg, neg_mul]; abel
    have sp' : star p' = p' := by
      simp only [dp', star_sub, star_mul, sl, st, mul_neg, neg_mul]; abel
    have sq' : star q' = -q' := by
      simp only [dq', star_add, star_mul, sl, st, mul_neg, neg_mul]; abel
    have e1 : S (p * p') = 0 := by
      have := H.indep p hp p' hp' sp sp'
      have hSp : S p = 0 := by rw [dp, map_sub, H.cyc k s, sub_self]
      rw [hSp, zero_mul] at this
      exact (mul_eq_zero.mp this).resolve_right S1
    have e2 : S (p * q') = 0 := claim p hp q' hq' sq'
    have e3 : S (q * q') = 0 := claim q hq q' hq' sq'
    have e4 : S (q * p') = 0 := by
      have := H.echo (q * p')
      rw [star_mul, sq, sp', mul_neg, map_neg, H.cyc] at this
      linarith
    have e5 : k * l * (s * t) = k * s * (l * t) := by
      rw [mul_assoc, ← mul_assoc l, ← H.comm s hs l lB]; simp only [mul_assoc]
    have e6 : (4 : ℝ) • (k * s * (l * t)) = p * p' + p * q' + q * p' + q * q' := by
      have h1 : (2 : ℝ) • (k * s) = p + q := by rw [dp, dq, two_smul]; abel
      have h2 : (2 : ℝ) • (l * t) = p' + q' := by rw [dp', dq', two_smul]; abel
      calc (4 : ℝ) • (k * s * (l * t)) = ((2 : ℝ) • (k * s)) * ((2 : ℝ) • (l * t)) := by
            rw [smul_mul_smul_comm]; norm_num
        _ = _ := by rw [h1, h2, mul_add, add_mul, add_mul]; abel
    have e7 := congrArg S e6
    rw [map_smul, map_add, map_add, map_add, e1, e2, e3, e4, smul_eq_mul] at e7
    rw [e5]; linarith
  have all : ∀ c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, star a = a ∧ star b = b ∧ x = a * b},
      S (k * l * c) = 0 := by
    intro c hc
    induction hc using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨s, hs, t, ht, ss, st, rfl⟩ := hx
      exact pairs s hs t ht ss st
    | zero => simp
    | add x y _ _ hx hy => rw [mul_add, map_add, hx, hy, add_zero]
    | smul r x _ hx => rw [mul_smul_comm, map_smul, hx, smul_zero]
  have kl0 : k * l = 0 := H.zero (by rw [skl]; exact all _ (H.overlaps _ skl))
  have hkk := H.pos k k0
  have hll := H.pos l l0
  have := H.indep (star k * k) (mul_mem (star_mem kA) kA) (star l * l) (mul_mem (star_mem lB) lB)
    (by simp) (by simp)
  have e : star k * k * (star l * l) = 0 := by
    have : k * k * (l * l) = 0 := by rw [mul_assoc, ← mul_assoc k l, kl0, zero_mul, mul_zero]
    rw [sk, sl, neg_mul k k, neg_mul l l, neg_mul_neg, this]
  rw [e, map_zero, zero_mul] at this
  exact (mul_pos hkk hll).ne this

/-- **Complex numbers.** An undivided record with non-commuting readings, held together with another
such record so that the whole equals its overlaps, contains the imaginary unit. -/
theorem Joint.complex [FiniteDimensional ℝ C] (hA : NonClassical A) (hB : NonClassical B)
    (hU : Undivided A) :
    ∃ J ∈ A, J * J = -1 ∧ star J = -J ∧ (∀ a ∈ A, J * a = a * J) ∧
      (∀ a ∈ A, ∃ s ∈ A, ∃ t ∈ A, star s = s ∧ star t = t ∧ a = s + J * t) ∧
      ∀ J' ∈ A, J' * J' = -1 → star J' = -J' → (∀ a ∈ A, J' * a = a * J') → J' = J ∨ J' = -J := by
  obtain ⟨j, hj, j0, sj, cj⟩ := H.directed hA hB
  have one0 : (1 : C) ≠ 0 := fun h => j0 (by rw [← mul_one j, h, mul_zero])
  have S1 : 0 < S 1 := by
    have := H.pos 1 one0
    rwa [star_one, one_mul] at this
  obtain ⟨r, hr⟩ := hU (j * j) (mul_mem hj hj) (by rw [star_mul, sj, neg_mul_neg]) fun a ha => by
    rw [mul_assoc, cj a ha, ← mul_assoc, cj a ha, mul_assoc]
  have hr0 : r < 0 := by
    have := H.pos j j0
    rw [sj, neg_mul, hr, map_neg, map_smul, smul_eq_mul] at this
    nlinarith
  set q := (Real.sqrt (-r))⁻¹ with hq
  have hqq : q * q * r = -1 := by
    have h1 : Real.sqrt (-r) * Real.sqrt (-r) = -r := Real.mul_self_sqrt (by linarith)
    have h2 : Real.sqrt (-r) ≠ 0 := (Real.sqrt_pos.mpr (by linarith)).ne'
    rw [hq]; field_simp; nlinarith
  have hJJ : (q • j) * (q • j) = -1 := by
    rw [smul_mul_smul_comm, hr, smul_smul, hqq, neg_one_smul]
  have sJ : star (q • j) = -(q • j) := by rw [star_smul, sj, smul_neg, star_trivial]
  have cJ : ∀ a ∈ A, (q • j) * a = a * (q • j) := fun a ha => by
    rw [smul_mul_assoc, mul_smul_comm, cj a ha]
  have hJ : q • j ∈ A := SMulMemClass.smul_mem q hj
  generalize q • j = J at *
  refine ⟨J, hJ, hJJ, sJ, cJ, fun a ha => ?_, fun J' hJ' h1 h2 h3 => ?_⟩
  · refine ⟨(2⁻¹ : ℝ) • (a + star a), SMulMemClass.smul_mem _ (add_mem ha (star_mem ha)),
      (2⁻¹ : ℝ) • (J * (star a - a)),
      SMulMemClass.smul_mem _ (mul_mem hJ (sub_mem (star_mem ha) ha)), ?_, ?_, ?_⟩
    · rw [star_smul, star_add, star_star, star_trivial, add_comm]
    · rw [star_smul, star_mul, star_sub, star_star, sJ, star_trivial,
        ← cJ _ (sub_mem ha (star_mem ha)) |> fun h => (by
          rw [mul_neg, ← h, ← mul_neg, neg_sub] : (a - star a) * -J = J * (star a - a))]
    · rw [mul_smul_comm, ← mul_assoc, hJJ, neg_one_mul, neg_sub, ← smul_add, add_add_sub_cancel,
        ← two_smul ℝ a, smul_smul]
      norm_num
  · obtain ⟨r, hr⟩ := hU (J * J') (mul_mem hJ hJ')
      (by rw [star_mul, sJ, h2, neg_mul_neg, cJ J' hJ']) fun a ha => by
        rw [mul_assoc, h3 a ha, ← mul_assoc, cJ a ha, mul_assoc]
    have e : J' = (-r) • J := by
      have : J * (J * J') = -J' := by rw [← mul_assoc, hJJ, neg_one_mul]
      rw [hr, mul_smul_comm, mul_one] at this
      rw [neg_smul, this, neg_neg]
    have hrr : (r * r) • (1 : C) = 1 := by
      have := h1
      rw [e, smul_mul_smul_comm, hJJ, neg_mul_neg, smul_neg, neg_inj] at this
      exact this
    have : r * r = 1 := by
      have h := congrArg S hrr
      rw [map_smul, smul_eq_mul] at h
      exact mul_right_cancel₀ S1.ne' (by rw [h, one_mul])
    rcases mul_self_eq_one_iff.mp this with h | h
    · right; rw [e, h, neg_one_smul]
    · left; rw [e, h, neg_neg, one_smul]

/-- **One shared unit.** If every joint trip is made of local ones and the pair is undivided, the two
records have the same imaginary unit, up to sign. -/
theorem Joint.shared (made : ∀ c : C, c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, x = a * b})
    (hU : Undivided (⊤ : StarSubalgebra ℝ C)) (hne : (1 : C) ≠ 0) {I J : C} (hI : I ∈ A) (hJ : J ∈ B)
    (I2 : I * I = -1) (J2 : J * J = -1) (sI : star I = -I) (sJ : star J = -J)
    (cI : ∀ a ∈ A, I * a = a * I) (cJ : ∀ b ∈ B, J * b = b * J) : J = I ∨ J = -I := by
  have central : ∀ c : C, I * J * c = c * (I * J) := by
    intro c
    induction made c using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨a, ha, b, hb, rfl⟩ := hx
      calc I * J * (a * b) = I * (J * a) * b := by simp only [mul_assoc]
        _ = (I * a) * (J * b) := by rw [← H.comm a ha J hJ]; simp only [mul_assoc]
        _ = a * (I * b) * J := by rw [cI a ha, cJ b hb]; simp only [mul_assoc]
        _ = a * b * (I * J) := by rw [H.comm I hI b hb]; simp only [mul_assoc]
    | zero => simp
    | add x y _ _ hx hy => rw [mul_add, add_mul, hx, hy]
    | smul r x _ hx => rw [mul_smul_comm, smul_mul_assoc, hx]
  obtain ⟨r, hr⟩ := hU (I * J) trivial
    (by rw [star_mul, sI, sJ, neg_mul_neg, H.comm I hI J hJ]) fun a _ => central a
  have S1 : 0 < S 1 := by
    have := H.pos 1 hne
    rwa [star_one, one_mul] at this
  have e : J = (-r) • I := by
    have : I * (I * J) = -J := by rw [← mul_assoc, I2, neg_one_mul]
    rw [hr, mul_smul_comm, mul_one] at this
    rw [neg_smul, this, neg_neg]
  have : r * r = 1 := by
    have h := J2
    rw [e, smul_mul_smul_comm, I2, neg_mul_neg, smul_neg, neg_inj] at h
    have h := congrArg S h
    rw [map_smul, smul_eq_mul] at h
    exact mul_right_cancel₀ S1.ne' (by rw [h, one_mul])
  rcases mul_self_eq_one_iff.mp this with h | h
  · right; rw [e, h, neg_one_smul]
  · left; rw [e, h, neg_neg, one_smul]

end Joint

open scoped ComplexOrder

/-! ## Records made of trips meet the first three premises -/

/-- For records inside any web of trips, rule 1, the echo and rule 2 hold already. Only the three
conditions on holding two records together are asked. -/
theorem Joint.of_matrix {n : ℕ} {C : StarSubalgebra ℝ (Matrix (Fin n) (Fin n) ℂ)}
    {A B : StarSubalgebra ℝ C} (S : C →ₗ[ℝ] ℝ)
    (hS : ∀ c : C, S c = (Matrix.trace (c : Matrix (Fin n) (Fin n) ℂ)).re)
    (comm : ∀ a ∈ A, ∀ b ∈ B, a * b = b * a)
    (indep : ∀ a ∈ A, ∀ b ∈ B, star a = a → star b = b → S (a * b) * S 1 = S a * S b)
    (overlaps : ∀ c : C, star c = c →
      c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, star a = a ∧ star b = b ∧ x = a * b}) :
    Joint S A B where
  cyc a b := by
    rw [hS, hS]
    exact congrArg Complex.re (Matrix.trace_mul_comm (a : Matrix (Fin n) (Fin n) ℂ) b)
  echo a := by
    rw [hS, hS]
    change (Matrix.trace (a : Matrix (Fin n) (Fin n) ℂ).conjTranspose).re = _
    rw [Matrix.trace_conjTranspose]; exact Complex.conj_re _
  pos a ha := by
    rw [hS]
    change 0 < (Matrix.trace ((a : Matrix (Fin n) (Fin n) ℂ).conjTranspose * (a : Matrix (Fin n) (Fin n) ℂ))).re
    have h := (Complex.nonneg_iff.mp
      (Matrix.posSemidef_conjTranspose_mul_self (a : Matrix (Fin n) (Fin n) ℂ)).trace_nonneg)
    refine lt_of_le_of_ne h.1 fun h0 => ha (Subtype.ext ?_)
    exact Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp (Complex.ext h0.symm h.2.symm)
  comm := comm
  indep := indep
  overlaps := overlaps

/-! ## Real weights are enough for the quantum form -/

section RealWeights

universe u v

/-- The rules with nothing but real numbers: real values, real weights, and an echo that has the same
value as its trip. -/
structure RealWeb {V : Type u} (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℝ) : Prop where
  cyc : ∀ {x y} (g : L.Hom y x) (h : L.Hom x y), W x (L.comp g h) = W y (L.comp h g)
  echo : ∀ {x} (g : L.Hom x x), W x (L.echo g) = W x g
  pos : ∀ {x y} (k : ℕ) (g : Fin k → L.Hom x y) (c : Fin k → ℝ),
    0 ≤ ∑ i, ∑ j, c i * c j * W x (L.comp (L.echo (g i)) (g j))
  bounded : ∀ x, ∃ k : ℕ, ∀ a : Fin (k + 1) → L.Hom x x,
    signedSum (fun g => (W x g : ℂ)) (k + 1) a = 0

theorem RealWeb.bounded_web {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℝ}
    (H : RealWeb L W) : BoundedWeb L fun x g => (W x g : ℂ) where
  cyc g h := by exact_mod_cast H.cyc g h
  bounded := H.bounded
  pos {x y} k g c := by
    have sym : ∀ i j, W x (L.comp (L.echo (g i)) (g j)) = W x (L.comp (L.echo (g j)) (g i)) :=
      fun i j => by rw [← H.echo, L.echo_comp, L.echo_echo]
    have h1 := H.pos k g fun i => (c i).re
    have h2 := H.pos k g fun i => (c i).im
    have hsw : ∑ i, ∑ j, (c i).re * (c j).im * W x (L.comp (L.echo (g i)) (g j))
        = ∑ i, ∑ j, (c i).im * (c j).re * W x (L.comp (L.echo (g i)) (g j)) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [sym j i]; ring
    rw [Complex.nonneg_iff]
    constructor
    · refine (add_nonneg h1 h2).trans_eq ?_
      simp only [Complex.re_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      simp [Complex.mul_re, Complex.mul_im]; ring
    · have : (∑ i, ∑ j, star (c i) * c j * (W x (L.comp (L.echo (g i)) (g j)) : ℂ)).im
          = ∑ i, ∑ j, (c i).re * (c j).im * W x (L.comp (L.echo (g i)) (g j))
            - ∑ i, ∑ j, (c i).im * (c j).re * W x (L.comp (L.echo (g i)) (g j)) := by
        simp only [Complex.im_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        simp [Complex.mul_re, Complex.mul_im]; ring
      rw [this, hsw, sub_self]

/-- **Real numbers are enough to get the quantum form.** -/
theorem RealWeb.quantum {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℝ}
    (H : RealWeb L W) :
    ∃ (n : V → ℕ) (Q : RecordWeb L n), ∀ x g, (Q.act g).trace = (W x g : ℂ) :=
  (bounded_web_iff_quantum L _).mp H.bounded_web

end RealWeights

/-! ## The premises can be met -/

section Witness

open Matrix Kronecker

/-- Two two-level records held together. -/
abbrev Pair := Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ

/-- The first record in the pair. -/
noncomputable def left : Matrix (Fin 2) (Fin 2) ℂ →⋆ₐ[ℝ] Pair where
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

/-- The second record in the pair. -/
noncomputable def right : Matrix (Fin 2) (Fin 2) ℂ →⋆ₐ[ℝ] Pair where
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

theorem left_mul_right (x y : Matrix (Fin 2) (Fin 2) ℂ) : left x * right y = x ⊗ₖ y := by
  change (x ⊗ₖ 1) * (1 ⊗ₖ y) = _
  rw [← Matrix.mul_kronecker_mul, mul_one, one_mul]

theorem right_mul_left (x y : Matrix (Fin 2) (Fin 2) ℂ) : right y * left x = x ⊗ₖ y := by
  change (1 ⊗ₖ y) * (x ⊗ₖ 1) = _
  rw [← Matrix.mul_kronecker_mul, mul_one, one_mul]

/-- The real part of the trace. -/
noncomputable def reTrace : Pair →ₗ[ℝ] ℝ :=
  Complex.reLm.comp ((Matrix.traceLinearMap (Fin 2 × Fin 2) ℂ ℂ).restrictScalars ℝ)

theorem reTrace_apply (c : Pair) : reTrace c = c.trace.re := rfl

theorem overlap_pair (x y : Matrix (Fin 2) (Fin 2) ℂ) :
    x ⊗ₖ y + (x ⊗ₖ y)ᴴ ∈ Submodule.span ℝ {c : Pair | ∃ a ∈ left.range, ∃ b ∈ right.range,
      star a = a ∧ star b = b ∧ c = a * b} := by
  have self : ∀ u : Matrix (Fin 2) (Fin 2) ℂ, (u + uᴴ)ᴴ = u + uᴴ := fun u => by
    rw [conjTranspose_add, conjTranspose_conjTranspose, add_comm]
  have self' : ∀ u : Matrix (Fin 2) (Fin 2) ℂ,
      (Complex.I • (u - uᴴ))ᴴ = Complex.I • (u - uᴴ) := fun u => by
    rw [conjTranspose_smul, conjTranspose_sub, conjTranspose_conjTranspose, Complex.star_def,
      Complex.conj_I, neg_smul, ← smul_neg, neg_sub]
  have mem : ∀ u w : Matrix (Fin 2) (Fin 2) ℂ, uᴴ = u → wᴴ = w →
      u ⊗ₖ w ∈ Submodule.span ℝ {c : Pair | ∃ a ∈ left.range, ∃ b ∈ right.range,
        star a = a ∧ star b = b ∧ c = a * b} := fun u w hu hw =>
    Submodule.subset_span ⟨left u, ⟨u, rfl⟩, right w, ⟨w, rfl⟩,
      by rw [← map_star]; exact congrArg left hu, by rw [← map_star]; exact congrArg right hw,
      (left_mul_right u w).symm⟩
  have e : x ⊗ₖ y + (x ⊗ₖ y)ᴴ = (2⁻¹ : ℝ) • ((x + xᴴ) ⊗ₖ (y + yᴴ)
      - (Complex.I • (x - xᴴ)) ⊗ₖ (Complex.I • (y - yᴴ))) := by
    ext ⟨i, k⟩ ⟨j, l⟩
    simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, kroneckerMap_apply,
      conjTranspose_apply, star_mul', smul_eq_mul, Complex.real_smul]
    push_cast
    linear_combination (2⁻¹ * (x i j - star (x j i)) * (y k l - star (y l k))) * Complex.I_sq
  rw [e]
  exact Submodule.smul_mem _ _ (Submodule.sub_mem _ (mem _ _ (self x) (self y))
    (mem _ _ (self' x) (self' y)))

/-- Two two-level quantum records meet every premise of `Joint`. -/
theorem pair_joint : Joint reTrace left.range right.range where
  cyc a b := congrArg Complex.re (Matrix.trace_mul_comm a b)
  echo a := by
    change (Matrix.trace aᴴ).re = _
    rw [Matrix.trace_conjTranspose]; exact Complex.conj_re _
  pos a ha := by
    have h := Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self a).trace_nonneg
    refine lt_of_le_of_ne h.1 fun h0 => ha ?_
    exact Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp (Complex.ext h0.symm h.2.symm)
  comm := by
    rintro _ ⟨x, rfl⟩ _ ⟨y, rfl⟩
    exact (left_mul_right x y).trans (right_mul_left x y).symm
  indep := by
    rintro _ ⟨x, rfl⟩ _ ⟨y, rfl⟩ hx hy
    have tx : (left x).trace = x.trace * 2 := by
      change (x ⊗ₖ (1 : Matrix (Fin 2) (Fin 2) ℂ)).trace = _
      rw [Matrix.trace_kronecker, Matrix.trace_one]; simp
    have ty : (right y).trace = 2 * y.trace := by
      change ((1 : Matrix (Fin 2) (Fin 2) ℂ) ⊗ₖ y).trace = _
      rw [Matrix.trace_kronecker, Matrix.trace_one]; simp
    have hx' : x.trace.im = 0 := by
      have := congrArg (fun c : Pair => c.trace.im) hx
      change (Matrix.trace (left x)ᴴ).im = (left x).trace.im at this
      rw [Matrix.trace_conjTranspose, tx] at this
      simp at this; linarith
    change (Matrix.trace (left x * right y)).re * (Matrix.trace (1 : Pair)).re
      = (left x).trace.re * (right y).trace.re
    rw [left_mul_right, Matrix.trace_kronecker, tx, ty, Matrix.trace_one]
    simp [Complex.mul_re, hx']; ring
  overlaps c hc := by
    have all : ∀ c : Pair, c + cᴴ ∈ Submodule.span ℝ {c : Pair | ∃ a ∈ left.range,
        ∃ b ∈ right.range, star a = a ∧ star b = b ∧ c = a * b} := by
      intro c
      induction c using Matrix.induction_on' with
      | h_zero => simp
      | h_add p q hp hq =>
        rw [conjTranspose_add, add_add_add_comm]; exact Submodule.add_mem _ hp hq
      | h_std_basis i j z =>
        have : (Matrix.single i j z : Pair) = Matrix.single i.1 j.1 z ⊗ₖ Matrix.single i.2 j.2 1 := by
          rw [Matrix.single_kronecker_single, mul_one]
        rw [this]; exact overlap_pair _ _
    have hc' : cᴴ = c := hc
    have h := Submodule.smul_mem _ (2⁻¹ : ℝ) (all c)
    rwa [hc', ← two_smul ℝ c, smul_smul, inv_mul_cancel₀ two_ne_zero, one_smul] at h

theorem two_readings : ∃ X Z : Matrix (Fin 2) (Fin 2) ℂ, Xᴴ = X ∧ Zᴴ = Z ∧ X * Z ≠ Z * X := by
  refine ⟨!![0, 1; 1, 0], !![1, 0; 0, -1], ?_, ?_, fun h => ?_⟩
  · ext i j; fin_cases i <;> fin_cases j <;> simp
  · ext i j; fin_cases i <;> fin_cases j <;> simp
  · have := congrFun (congrFun h 0) 1
    simp [Matrix.mul_apply, Fin.sum_univ_two] at this
    norm_num [Complex.ext_iff] at this

theorem left_inj {x y : Matrix (Fin 2) (Fin 2) ℂ} (h : left x = left y) : x = y := by
  ext i j
  have := congrFun (congrFun h (i, 0)) (j, 0)
  simpa [left] using this

theorem right_inj {x y : Matrix (Fin 2) (Fin 2) ℂ} (h : right x = right y) : x = y := by
  ext i j
  have := congrFun (congrFun h (0, i)) (0, j)
  simpa [right] using this

theorem pair_nonclassical : NonClassical left.range ∧ NonClassical right.range := by
  obtain ⟨X, Z, hX, hZ, hXZ⟩ := two_readings
  constructor
  · refine ⟨left X, ⟨_, rfl⟩, left Z, ⟨_, rfl⟩, by rw [← map_star]; exact congrArg left hX,
      by rw [← map_star]; exact congrArg left hZ, fun h => hXZ (left_inj ?_)⟩
    rw [map_mul, map_mul, h]
  · refine ⟨right X, ⟨_, rfl⟩, right Z, ⟨_, rfl⟩, by rw [← map_star]; exact congrArg right hX,
      by rw [← map_star]; exact congrArg right hZ, fun h => hXZ (right_inj ?_)⟩
    rw [map_mul, map_mul, h]

theorem pair_undivided : Undivided left.range := by
  rintro _ ⟨x, rfl⟩ hs hc
  have ent : ∀ i j, left x (i, 0) (j, 0) = x i j := fun i j => by simp [left]
  have com : ∀ y : Matrix (Fin 2) (Fin 2) ℂ, x * y = y * x := fun y => by
    have h := hc (left y) ⟨y, rfl⟩
    exact left_inj (by rw [map_mul, map_mul]; exact h)
  have h01 := congrFun (congrFun (com !![1, 0; 0, -1]) 0) 1
  have h10 := congrFun (congrFun (com !![1, 0; 0, -1]) 1) 0
  have hd := congrFun (congrFun (com !![0, 1; 1, 0]) 0) 1
  simp [Matrix.mul_apply, Fin.sum_univ_two] at h01 h10 hd
  have z01 : x 0 1 = 0 := by linear_combination (-1 / 2 : ℂ) * h01
  have z10 : x 1 0 = 0 := by linear_combination (1 / 2 : ℂ) * h10
  have hr : (x 0 0).im = 0 := by
    have := congrArg Complex.im (congrFun (congrFun hs (0, 0)) (0, 0))
    change (star (left x (0, 0) (0, 0))).im = (left x (0, 0) (0, 0)).im at this
    rw [ent, Complex.star_def, Complex.conj_im] at this
    linarith
  refine ⟨(x 0 0).re, ?_⟩
  have hx : x = ((x 0 0).re : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    have h00 : x 0 0 = ((x 0 0).re : ℂ) := Complex.ext rfl (by simpa using hr)
    ext i j
    fin_cases i <;> fin_cases j
    · simpa using h00
    · simpa using z01
    · simpa using z10
    · simpa [← hd] using h00
  change left x = _
  conv_lhs => rw [hx]
  rw [map_smul, map_one]

end Witness

end InsideKernel.Reconstruction
