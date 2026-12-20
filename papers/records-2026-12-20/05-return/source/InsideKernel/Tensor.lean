import InsideKernel.WhyComplex

/-!
# How records combine

Two undivided records with non-commuting readings are held together (`Joint`): independent readings,
and a whole that equals its overlaps. Then the joint record is their tensor product over the complex
numbers. No other way of combining is left.

`Joint.tensor_rule` states this in four parts. The records share one imaginary unit `J`. Every joint
trip is a combination of pairs of local ones. The values of pairs multiply as complex numbers. And
pairs obey no relation beyond those the local records force.

`Held.joint` shows that independence itself follows when one record is undivided, so `Held.tensor_rule`
does not assume it.
-/

namespace InsideKernel.Reconstruction

section Tensor

variable {C : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C]
variable {S : C →ₗ[ℝ] ℝ} {A B : StarSubalgebra ℝ C} (H : Joint S A B)
include H

/-- An undivided record has no proper two-sided part. -/
theorem Joint.unit_mem [FiniteDimensional ℝ C] (hU : Undivided A) (P : Submodule ℝ C)
    (hPA : ∀ x ∈ P, x ∈ A) (hst : ∀ x ∈ P, star x ∈ P) (hl : ∀ a ∈ A, ∀ x ∈ P, a * x ∈ P)
    (hr : ∀ a ∈ A, ∀ x ∈ P, x * a ∈ P) {s : C} (hs : s ∈ P) (s0 : s ≠ 0) : (1 : C) ∈ P := by
  obtain ⟨e, he, key⟩ := H.riesz P hst S
  have left1 : ∀ x ∈ P, e * x = x := fun x hx => by
    have hd : e * x - x ∈ P := P.sub_mem (hl e (hPA e he) x hx) hx
    refine sub_eq_zero.mp (H.zero ?_)
    rw [H.cyc, sub_mul, map_sub, mul_assoc, key _ (hr _ (hPA _ (hst _ hd)) x hx), sub_self]
  have se : star e = e := by
    have h := left1 _ (hst e he)
    have h' := congrArg star h
    rw [star_mul, star_star] at h'
    exact h.symm.trans h'
  have right1 : ∀ x ∈ P, x * e = x := fun x hx => by
    have h := congrArg star (left1 _ (hst x hx))
    rwa [star_mul, star_star, se] at h
  obtain ⟨r, hr'⟩ := hU e (hPA e he) se fun a ha => by
    rw [← right1 _ (hr a ha e he), mul_assoc e a e, left1 _ (hl a ha e he)]
  have r0 : r ≠ 0 := fun h => s0 (by rw [← left1 s hs, hr', h, zero_smul, zero_mul])
  have : (1 : C) = r⁻¹ • e := by rw [hr', smul_smul, inv_mul_cancel₀ r0, one_smul]
  rw [this]; exact P.smul_mem _ he

variable {J : C} (hJ : J ∈ A) (JJ : J * J = -1) (sJ : star J = -J) (cJ : ∀ a ∈ A, J * a = a * J)

include hJ cJ in
theorem Joint.comm_reading {c : C} (hc : star c = c) : J * c = c * J := by
  have h := H.overlaps c hc
  clear hc
  induction h using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨a, ha, b, hb, -, -, rfl⟩ := hx
    rw [← mul_assoc, cJ a ha, mul_assoc, H.comm J hJ b hb, mul_assoc]
  | zero => simp
  | add x y _ _ hx hy => rw [mul_add, add_mul, hx, hy]
  | smul r x _ hx => rw [mul_smul_comm, smul_mul_assoc, hx]

include hJ JJ sJ cJ in
/-- The imaginary unit of one record commutes with the whole joint record. -/
theorem Joint.central [FiniteDimensional ℝ C] (hA : NonClassical A) (hU : Undivided A) (c : C) :
    J * c = c * J := by
  have cancel : ∀ x : C, J * x = 0 → x = 0 := fun x h => by
    have : J * (J * x) = -x := by rw [← mul_assoc, JJ, neg_one_mul]
    rw [h, mul_zero] at this
    exact neg_eq_zero.mp this.symm
  have two : ∀ x : C, x = -x → x = 0 := fun x h => by
    have : (2 : ℝ) • x = 0 := by rw [two_smul]; nth_rewrite 2 [h]; exact add_neg_cancel x
    exact (smul_eq_zero.mp this).resolve_left two_ne_zero
  have anti : ∀ c : C, star c = -c → J * c = c * J := by
    intro c hc
    obtain ⟨d, hd⟩ : ∃ d, d = c * J - J * c := ⟨_, rfl⟩
    have sd : star d = -d := by
      rw [hd, star_sub, star_mul, star_mul, sJ, hc, neg_mul_neg, neg_mul_neg, neg_sub]
    have Jd : J * d = -(d * J) := by
      rw [hd, mul_sub, sub_mul, ← mul_assoc, ← mul_assoc, JJ, mul_assoc c J J, JJ]
      simp only [neg_mul, one_mul, mul_neg, mul_one, mul_assoc]; abel
    have dJ : d * J = -(J * d) := by rw [Jd, neg_neg]
    have dr : ∀ s : C, star s = s → d * s = s * d := by
      intro s hs
      have hw : star (d * s - s * d) = d * s - s * d := by
        rw [star_sub, star_mul, star_mul, sd, hs, mul_neg, neg_mul]; abel
      have h1 := H.comm_reading hJ cJ hw
      have h2 : J * (d * s - s * d) = -((d * s - s * d) * J) := by
        have hJs := H.comm_reading hJ cJ hs
        calc J * (d * s - s * d) = (J * d) * s - (J * s) * d := by
              rw [mul_sub]; simp only [mul_assoc]
          _ = -(d * (J * s)) - s * (J * d) := by
              have e1 : J * d * s = -(d * (J * s)) := by rw [Jd, neg_mul, mul_assoc]
              have e2 : J * s * d = s * (J * d) := by rw [hJs, mul_assoc]
              rw [e1, e2]
          _ = -(d * (s * J)) + s * (d * J) := by rw [hJs, Jd, mul_neg, sub_neg_eq_add]
          _ = _ := by rw [sub_mul]; simp only [mul_assoc]; abel
      exact sub_eq_zero.mp (cancel _ (two _ (by nth_rewrite 2 [h1]; exact h2)))
    obtain ⟨a, ha, a', ha', sa, sa', hne⟩ := hA
    obtain ⟨k, hk⟩ : ∃ k, k = a * a' - a' * a := ⟨_, rfl⟩
    have kA : k ∈ A := hk ▸ sub_mem (mul_mem ha ha') (mul_mem ha' ha)
    have sk : star k = -k := by rw [hk, star_sub, star_mul, star_mul, sa, sa', neg_sub]
    have k0 : k ≠ 0 := hk ▸ sub_ne_zero.mpr hne
    have ck : d * k = k * d := by
      have e1 : d * (a * a') = a * a' * d := by
        rw [← mul_assoc, dr a sa, mul_assoc, dr a' sa', mul_assoc]
      have e2 : d * (a' * a) = a' * a * d := by
        rw [← mul_assoc, dr a' sa', mul_assoc, dr a sa, mul_assoc]
      rw [hk, mul_sub, sub_mul, e1, e2]
    have dk : d * k = 0 := by
      have sJk : star (J * k) = J * k := by rw [star_mul, sk, sJ, neg_mul_neg, cJ k kA]
      have h := dr _ sJk
      rw [← mul_assoc, dJ, neg_mul, mul_assoc, mul_assoc, ← ck] at h
      exact cancel _ (two _ h.symm)
    have kd : k * d = 0 := ck ▸ dk
    have split : ∀ x ∈ A, ∃ s t : C, star s = s ∧ star t = t ∧ x = s + J * t := fun x hx => by
      refine ⟨(2⁻¹ : ℝ) • (x + star x), (2⁻¹ : ℝ) • (J * (star x - x)), ?_, ?_, ?_⟩
      · rw [star_smul, star_add, star_star, star_trivial, add_comm]
      · have hm : J * (x - star x) = (x - star x) * J := cJ _ (sub_mem hx (star_mem hx))
        rw [star_smul, star_mul, star_sub, star_star, sJ, star_trivial, mul_neg, ← hm, ← mul_neg,
          neg_sub]
      · rw [mul_smul_comm, ← mul_assoc, JJ, neg_one_mul, neg_sub, ← smul_add, add_add_sub_cancel,
          ← two_smul ℝ x, smul_smul]
        norm_num
    have dxk : ∀ x ∈ A, d * (x * k) = 0 := fun x hx => by
      obtain ⟨s, t, hs, ht, rfl⟩ := split x hx
      have e1 : d * (s * k) = 0 := by rw [← mul_assoc, dr s hs, mul_assoc, dk, mul_zero]
      have e2 : d * (J * t * k) = 0 := by
        calc d * (J * t * k) = (d * J) * (t * k) := by simp only [mul_assoc]
          _ = -(J * ((d * t) * k)) := by rw [dJ, neg_mul]; simp only [mul_assoc]
          _ = 0 := by rw [dr t ht, mul_assoc t d k, dk, mul_zero, mul_zero, neg_zero]
      rw [add_mul, mul_add, e1, e2, add_zero]
    have kxd : ∀ x ∈ A, k * x * d = 0 := fun x hx => by
      have := congrArg star (dxk _ (star_mem hx))
      rw [star_mul, star_mul, star_star, sk, sd, star_zero, neg_mul, neg_mul_neg] at this
      exact this
    let P : Submodule ℝ C :=
      { carrier := {x | x ∈ A ∧ ∀ y ∈ A, d * (y * x) = 0 ∧ x * y * d = 0}
        zero_mem' := ⟨zero_mem A, fun y _ => by simp⟩
        add_mem' := fun {u w} hu hw => ⟨add_mem hu.1 hw.1, fun y hy => by
          rw [mul_add, mul_add, add_mul, add_mul, (hu.2 y hy).1, (hw.2 y hy).1, (hu.2 y hy).2,
            (hw.2 y hy).2]; simp⟩
        smul_mem' := fun r u hu => ⟨SMulMemClass.smul_mem r hu.1, fun y hy => by
          rw [mul_smul_comm, mul_smul_comm, smul_mul_assoc, smul_mul_assoc, (hu.2 y hy).1,
            (hu.2 y hy).2]; simp⟩ }
    have h1 : (1 : C) ∈ P := by
      refine H.unit_mem hU P (fun x hx => hx.1) (fun x hx => ⟨star_mem hx.1, fun y hy => ⟨?_, ?_⟩⟩)
        (fun b hb x hx => ⟨mul_mem hb hx.1, fun y hy => ⟨?_, ?_⟩⟩)
        (fun b hb x hx => ⟨mul_mem hx.1 hb, fun y hy => ⟨?_, ?_⟩⟩)
        (s := k) ⟨kA, fun y hy => ⟨dxk y hy, kxd y hy⟩⟩ k0
      · have := congrArg star (hx.2 _ (star_mem hy)).2
        rw [star_mul, star_mul, star_star, sd, star_zero, neg_mul, neg_eq_zero] at this
        exact this
      · have := congrArg star (hx.2 _ (star_mem hy)).1
        rw [star_mul, star_mul, star_star, sd, star_zero, mul_neg, neg_eq_zero] at this
        exact this
      · rw [← mul_assoc y]; exact (hx.2 _ (mul_mem hy hb)).1
      · rw [mul_assoc b, mul_assoc b, (hx.2 y hy).2, mul_zero]
      · rw [← mul_assoc y, ← mul_assoc d, (hx.2 y hy).1, zero_mul]
      · rw [mul_assoc x]; exact (hx.2 _ (mul_mem hb hy)).2
    have : d = 0 := by simpa using (h1.2 1 (one_mem A)).1
    rw [hd] at this
    exact (sub_eq_zero.mp this).symm
  have e : c = (2⁻¹ : ℝ) • (c + star c) + (2⁻¹ : ℝ) • (c - star c) := by
    rw [← smul_add, add_add_sub_cancel, ← two_smul ℝ c, smul_smul]; norm_num
  have e1 := H.comm_reading hJ cJ (c := c + star c) (by rw [star_add, star_star, add_comm])
  have e2 := anti (c - star c) (by rw [star_sub, star_star, neg_sub])
  rw [e, mul_add, add_mul, mul_smul_comm, mul_smul_comm, smul_mul_assoc, smul_mul_assoc, e1, e2]

include hJ JJ sJ in
/-- Anything central that the echo reverses is a multiple of `J`. -/
theorem Joint.multiple (hU : Undivided A) (cJ : ∀ a ∈ A, J * a = a * J) {j : C} (hj : j ∈ A)
    (sj : star j = -j) (cj : ∀ a ∈ A, j * a = a * j) : ∃ r : ℝ, j = r • J := by
  obtain ⟨r, hr⟩ := hU (J * j) (mul_mem hJ hj) (by rw [star_mul, sJ, sj, neg_mul_neg, cJ j hj])
    fun a ha => by rw [mul_assoc, cj a ha, ← mul_assoc, cJ a ha, mul_assoc]
  refine ⟨-r, ?_⟩
  have : J * (J * j) = -j := by rw [← mul_assoc, JJ, neg_one_mul]
  rw [hr, mul_smul_comm, mul_one] at this
  rw [neg_smul, this, neg_neg]

/-- **How records combine.** Two undivided records with non-commuting readings, independent and with
the whole equal to its overlaps, form the tensor product over the complex numbers. -/
theorem Joint.tensor_rule [FiniteDimensional ℝ C] (hA : NonClassical A) (hB : NonClassical B)
    (hUA : Undivided A) (hUB : Undivided B) :
    ∃ J : C, J ∈ A ∧ J ∈ B ∧ J * J = -1 ∧ star J = -J ∧ (∀ c, J * c = c * J) ∧
      -- every joint trip is a combination of pairs of local ones
      (∀ c, c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, x = a * b}) ∧
      -- values multiply as complex numbers
      (∀ a ∈ A, ∀ b ∈ B, S (a * b) * S 1 = S a * S b - S (J * a) * S (J * b) ∧
        S (J * (a * b)) * S 1 = S a * S (J * b) + S (J * a) * S b) ∧
      -- pairs obey no relation beyond the local ones
      ∀ (k : ℕ) (a b : Fin k → C), (∀ i, a i ∈ A) → (∀ i, b i ∈ B) →
        (∀ u v : Fin k → ℝ, ∑ i, (u i • a i + v i • (J * a i)) = 0 → ∀ i, u i = 0 ∧ v i = 0) →
        ∑ i, a i * b i = 0 → ∀ i, b i = 0 := by
  obtain ⟨I, hI, II, sI, cI, dI, -⟩ := H.complex hA hB hUA
  obtain ⟨K, hK, KK, sK, cK, dK, -⟩ := H.symm.complex hB hA hUB
  have ctr := H.central hI II sI cI hA hUA
  have one0 : (1 : C) ≠ 0 := fun h => by
    obtain ⟨a, _, b, _, _, _, hne⟩ := hA
    exact hne (by rw [← mul_one (a * b), ← mul_one (b * a), h, mul_zero, mul_zero])
  have S1 : S 1 ≠ 0 := by
    have := H.pos 1 one0
    rw [star_one, one_mul] at this; exact this.ne'
  have cIK := H.comm I hI K hK
  -- the two imaginary units agree up to sign
  obtain ⟨j, hj, sj, cj, kj⟩ := H.symm.mark hI sI
  obtain ⟨p, rfl⟩ := H.symm.multiple hK KK sK hUB cK hj sj cj
  have pairs : ∀ s ∈ A, ∀ t ∈ B, star s = s → star t = t → S ((I * K + p • 1) * (s * t)) = 0 := by
    intro s hs t ht ss st
    have hKt : K * t ∈ B := mul_mem hK ht
    obtain ⟨j', hj', sj', cj', kj'⟩ := H.mark hKt (by rw [star_mul, sK, st, mul_neg, cK t ht])
    obtain ⟨q, rfl⟩ := H.multiple hI II sI hUA cI hj' sj' cj'
    have e1 : S (I * (K * t)) = -(q * S 1) := by
      rw [← kj' I hI, smul_mul_assoc, II, map_smul, map_neg, smul_eq_mul, mul_neg]
    have e2 : S (I * (K * t)) = -(p * S t) := by
      rw [H.cyc, ← kj _ hKt, smul_mul_assoc, ← mul_assoc, KK, neg_one_mul, map_smul, map_neg,
        smul_eq_mul, mul_neg]
    have e3 : S (I * s * (K * t)) = -(q * S s) := by
      rw [← kj' _ (mul_mem hI hs), smul_mul_assoc, ← mul_assoc, II, neg_one_mul, map_smul, map_neg,
        smul_eq_mul, mul_neg]
    have e4 : I * K * (s * t) = I * s * (K * t) := by
      calc I * K * (s * t) = I * (K * s) * t := by simp only [mul_assoc]
        _ = _ := by rw [← H.comm s hs K hK]; simp only [mul_assoc]
    have e5 := H.indep s hs t ht ss st
    have : (S (I * s * (K * t)) + p * S (s * t)) * S 1 = 0 := by
      rw [e3, add_mul, mul_assoc p, e5]
      linear_combination (-(S s)) * (e1 - e2)
    rw [add_mul, e4, smul_mul_assoc, one_mul, map_add, map_smul, smul_eq_mul]
    exact (mul_eq_zero.mp this).resolve_right S1
  have sz : star (I * K + p • (1 : C)) = I * K + p • 1 := by
    rw [star_add, star_mul, sI, sK, neg_mul_neg, star_smul, star_one, star_trivial, cIK]
  have z0 : I * K + p • (1 : C) = 0 := by
    refine H.zero ?_
    rw [sz]
    have all : ∀ c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, star a = a ∧ star b = b ∧ x = a * b},
        S ((I * K + p • 1) * c) = 0 := by
      intro c hc
      induction hc using Submodule.span_induction with
      | mem x hx => obtain ⟨s, hs, t, ht, ss, st, rfl⟩ := hx; exact pairs s hs t ht ss st
      | zero => simp
      | add x y _ _ hx hy => rw [mul_add, map_add, hx, hy, add_zero]
      | smul r x _ hx => rw [mul_smul_comm, map_smul, hx, smul_zero]
    exact all _ (H.overlaps _ sz)
  have KpI : K = p • I := by
    have h : I * (I * K) = -K := by rw [← mul_assoc, II, neg_one_mul]
    rw [eq_neg_of_add_eq_zero_left z0, mul_neg, mul_smul_comm, mul_one, neg_inj] at h
    exact h.symm
  have pp : p ≠ 0 := fun h => one0 (by
    have := KK
    rw [KpI, h, zero_smul, zero_mul] at this
    exact neg_eq_zero.mp this.symm)
  have hIB : I ∈ B := by
    have : I = p⁻¹ • K := by rw [KpI, smul_smul, inv_mul_cancel₀ pp, one_smul]
    rw [this]; exact SMulMemClass.smul_mem _ hK
  -- values
  have flat : ∀ c : C, star c = c → S (I * c) = 0 := fun c hc => by
    have := H.echo (I * c)
    rw [star_mul, sI, hc, mul_neg, map_neg, ← ctr c] at this
    linarith
  have dB : ∀ b ∈ B, ∃ s ∈ B, ∃ t ∈ B, star s = s ∧ star t = t ∧ b = s + I * t := by
    intro b hb
    obtain ⟨s, hs, t, ht, ss, st, rfl⟩ := dK b hb
    exact ⟨s, hs, p • t, SMulMemClass.smul_mem _ ht, ss, by rw [star_smul, st, star_trivial],
      by rw [mul_smul_comm, KpI, smul_mul_assoc]⟩
  have val : ∀ a ∈ A, ∀ b ∈ B, S (a * b) * S 1 = S a * S b - S (I * a) * S (I * b) := by
    intro a ha b hb
    obtain ⟨s, hs, s', hs', ss, ss', rfl⟩ := dI a ha
    obtain ⟨t, ht, t', ht', st, st', rfl⟩ := dB b hb
    have self : ∀ x ∈ A, ∀ y ∈ B, star x = x → star y = y → star (x * y) = x * y :=
      fun x hx y hy h1 h2 => by rw [star_mul, h1, h2, H.comm x hx y hy]
    have II' : ∀ x : C, I * (I * x) = -x := fun x => by rw [← mul_assoc, II, neg_one_mul]
    have e : (s + I * s') * (t + I * t') = s * t - s' * t' + I * (s' * t + s * t') := by
      have e1 : I * s' * (I * t') = -(s' * t') := by
        rw [mul_assoc, ← mul_assoc s', ← ctr s', mul_assoc I s' t', II']
      have e2 : s * (I * t') = I * (s * t') := by rw [← mul_assoc, ← ctr s, mul_assoc]
      rw [add_mul, mul_add, mul_add, e1, e2, mul_add, mul_assoc I s' t]; abel
    have e1 : S ((s + I * s') * (t + I * t')) = S (s * t) - S (s' * t') := by
      rw [e, map_add, map_sub, flat, add_zero]
      rw [star_add, self s' hs' t ht ss' st, self s hs t' ht' ss st']
    have e2 : S (s + I * s') = S s := by rw [map_add, flat s' ss', add_zero]
    have e3 : S (t + I * t') = S t := by rw [map_add, flat t' st', add_zero]
    have e4 : S (I * (s + I * s')) = -S s' := by rw [mul_add, II', map_add, flat s ss, map_neg, zero_add]
    have e5 : S (I * (t + I * t')) = -S t' := by rw [mul_add, II', map_add, flat t st, map_neg, zero_add]
    rw [e1, e2, e3, e4, e5, sub_mul, H.indep s hs t ht ss st, H.indep s' hs' t' ht' ss' st']
    ring
  refine ⟨I, hI, hIB, II, sI, ctr, fun c => ?_, fun a ha b hb => ⟨val a ha b hb, ?_⟩, ?_⟩
  · -- spanning
    have low : ∀ x, star x = x → x ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, x = a * b} := fun x hx =>
      Submodule.span_mono (by rintro _ ⟨a, ha, b, hb, -, -, h⟩; exact ⟨a, ha, b, hb, h⟩) (H.overlaps x hx)
    have mulI : ∀ x ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, x = a * b},
        I * x ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, x = a * b} := by
      intro x hx
      induction hx using Submodule.span_induction with
      | mem x hx =>
        obtain ⟨a, ha, b, hb, rfl⟩ := hx
        exact Submodule.subset_span ⟨I * a, mul_mem hI ha, b, hb, (mul_assoc _ _ _).symm⟩
      | zero => simp
      | add x y _ _ hx hy => rw [mul_add]; exact Submodule.add_mem _ hx hy
      | smul r x _ hx => rw [mul_smul_comm]; exact Submodule.smul_mem _ _ hx
    have e : c = (2⁻¹ : ℝ) • ((c + star c) + I * (I * (star c - c))) := by
      rw [← mul_assoc, II, neg_one_mul, neg_sub, add_add_sub_cancel, ← two_smul ℝ c, smul_smul]
      norm_num
    rw [e]
    refine Submodule.smul_mem _ _ (Submodule.add_mem _ (low _ (by rw [star_add, star_star, add_comm]))
      (mulI _ (low _ ?_)))
    rw [star_mul, star_sub, star_star, sI, mul_neg, ← ctr, ← mul_neg, neg_sub]
  · have h := val (I * a) (mul_mem hI ha) b hb
    rw [← mul_assoc I I a, II, neg_one_mul, map_neg, mul_assoc] at h
    rw [h]; ring
  · -- no further relations
    intro k a b ha hb hind h0 i
    refine H.zero ?_
    rw [H.cyc]
    have main : ∀ y ∈ B, ∑ i, (S (b i * y) • a i + (-S (I * (b i * y))) • (I * a i)) = 0 := by
      intro y hy
      have hm : ∑ i, (S (b i * y) • a i + (-S (I * (b i * y))) • (I * a i)) ∈ A :=
        sum_mem fun i _ => add_mem (SMulMemClass.smul_mem _ (ha i))
          (SMulMemClass.smul_mem _ (mul_mem hI (ha i)))
      have key : ∀ x ∈ A, S ((∑ i, (S (b i * y) • a i + (-S (I * (b i * y))) • (I * a i))) * x) = 0 := by
        intro x hx
        have e1 : S ((∑ i, a i * b i) * (x * y)) * S 1
            = S ((∑ i, (S (b i * y) • a i + (-S (I * (b i * y))) • (I * a i))) * x) := by
          rw [Finset.sum_mul, Finset.sum_mul, map_sum, map_sum, Finset.sum_mul]
          refine Finset.sum_congr rfl fun i _ => ?_
          have : a i * b i * (x * y) = a i * x * (b i * y) := by
            rw [mul_assoc, ← mul_assoc (b i), ← H.comm x hx _ (hb i)]; simp only [mul_assoc]
          rw [this, val _ (mul_mem (ha i) hx) _ (mul_mem (hb i) hy), add_mul, smul_mul_assoc,
            smul_mul_assoc, map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul, mul_assoc I]
          ring
        rw [← e1, h0, zero_mul, map_zero, zero_mul]
      exact H.zero (by rw [H.cyc]; exact key _ (star_mem hm))
    exact (hind _ _ (main _ (star_mem (hb i))) i).1

end Tensor

/-! ## Independence need not be assumed -/

section Held

variable {C : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C]

/-- Two records held together, with nothing said about independence: the rules with real numbers, two
records that do not disturb each other, and a whole that equals its overlaps. -/
structure Held (S : C →ₗ[ℝ] ℝ) (A B : StarSubalgebra ℝ C) : Prop where
  cyc : ∀ a b, S (a * b) = S (b * a)
  echo : ∀ a, S (star a) = S a
  pos : ∀ a, a ≠ 0 → 0 < S (star a * a)
  comm : ∀ a ∈ A, ∀ b ∈ B, a * b = b * a
  overlaps : ∀ c, star c = c →
    c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, star a = a ∧ star b = b ∧ x = a * b}

variable {S : C →ₗ[ℝ] ℝ} {A B : StarSubalgebra ℝ C}

/-- **Independence is a consequence.** If the first record is undivided, the readings of two records
that do not disturb each other are independent. -/
theorem Held.joint [FiniteDimensional ℝ C] (H : Held S A B) (hU : Undivided A) : Joint S A B where
  cyc := H.cyc
  echo := H.echo
  pos := H.pos
  comm := H.comm
  overlaps := H.overlaps
  indep := by
    have zero : ∀ x : C, S (star x * x) = 0 → x = 0 := fun x h => by
      by_contra h0; exact (H.pos x h0).ne' h
    intro a ha b hb _ sb
    obtain ⟨j, hj, key⟩ := riesz_aux ((LinearMap.mul ℝ C).compr₂ S) A.toSubalgebra.toSubmodule
      (fun j hj h => zero j (by rw [H.cyc]; exact h (star j) (star_mem (s := A) hj)))
      (S.comp (LinearMap.mulRight ℝ b))
    change j ∈ A at hj
    replace key : ∀ x ∈ A, S (j * x) = S (x * b) := key
    have sj : star j = j := by
      have hd : star j - j ∈ A := sub_mem (star_mem hj) hj
      have h0 : ∀ x ∈ A, S ((star j - j) * x) = 0 := fun x hx => by
        have e : S (star j * x) = S (x * b) := by
          rw [← H.echo, star_mul, star_star, H.cyc, key _ (star_mem hx), ← H.echo, star_mul,
            star_star, sb, H.cyc]
        rw [sub_mul, map_sub, e, key x hx, sub_self]
      exact sub_eq_zero.mp (zero _ (by rw [H.cyc]; exact h0 _ (star_mem hd)))
    have cj : ∀ a ∈ A, j * a = a * j := fun a ha => by
      have hd : j * a - a * j ∈ A := sub_mem (mul_mem hj ha) (mul_mem ha hj)
      have h0 : ∀ x ∈ A, S ((j * a - a * j) * x) = 0 := fun x hx => by
        have e1 : S (j * a * x) = S (a * x * b) := by rw [mul_assoc, key _ (mul_mem ha hx)]
        have e2 : S (a * j * x) = S (a * x * b) := by
          rw [mul_assoc, H.cyc, mul_assoc, key _ (mul_mem hx ha), mul_assoc, H.cyc, mul_assoc,
            ← H.comm x hx b hb, ← mul_assoc]
        rw [sub_mul, map_sub, e1, e2, sub_self]
      exact sub_eq_zero.mp (zero _ (by rw [H.cyc]; exact h0 _ (star_mem hd)))
    obtain ⟨r, rfl⟩ := hU j hj sj cj
    have val : ∀ x ∈ A, S (x * b) = r * S x := fun x hx => by
      rw [← key x hx, smul_mul_assoc, one_mul, map_smul, smul_eq_mul]
    have h1 := val 1 (one_mem A)
    rw [one_mul] at h1
    rw [val a ha, h1]; ring

/-- **The tensor rule without assuming independence.** -/
theorem Held.tensor_rule [FiniteDimensional ℝ C] (H : Held S A B) (hA : NonClassical A)
    (hB : NonClassical B) (hUA : Undivided A) (hUB : Undivided B) :
    ∃ J : C, J ∈ A ∧ J ∈ B ∧ J * J = -1 ∧ star J = -J ∧ (∀ c, J * c = c * J) ∧
      (∀ c, c ∈ Submodule.span ℝ {x | ∃ a ∈ A, ∃ b ∈ B, x = a * b}) ∧
      (∀ a ∈ A, ∀ b ∈ B, S (a * b) * S 1 = S a * S b - S (J * a) * S (J * b) ∧
        S (J * (a * b)) * S 1 = S a * S (J * b) + S (J * a) * S b) ∧
      ∀ (k : ℕ) (a b : Fin k → C), (∀ i, a i ∈ A) → (∀ i, b i ∈ B) →
        (∀ u v : Fin k → ℝ, ∑ i, (u i • a i + v i • (J * a i)) = 0 → ∀ i, u i = 0 ∧ v i = 0) →
        ∑ i, a i * b i = 0 → ∀ i, b i = 0 :=
  (H.joint hUA).tensor_rule hA hB hUA hUB

end Held

/-! ## The premises can be met -/

open Matrix Kronecker in
theorem pair_undivided_right : Undivided right.range := by
  rintro _ ⟨x, rfl⟩ hs hc
  have hs' : xᴴ = x := right_inj (by
    change right (star x) = _
    rw [map_star]; exact hs)
  obtain ⟨r, hr⟩ := pair_undivided (left x) ⟨x, rfl⟩ (by rw [← map_star]; exact congrArg left hs') (by
    rintro _ ⟨y, rfl⟩
    have : x * y = y * x := right_inj (by rw [map_mul, map_mul]; exact hc (right y) ⟨y, rfl⟩)
    exact (map_mul left x y).symm.trans ((congrArg left this).trans (map_mul left y x)))
  refine ⟨r, ?_⟩
  have : x = r • (1 : Matrix (Fin 2) (Fin 2) ℂ) := left_inj (by rw [map_smul, map_one]; exact hr)
  change right x = _
  rw [this, map_smul, map_one]

/-- The tensor rule applies to a pair of two-level records, so it is not empty. -/
theorem tensor_rule_applies : Joint reTrace left.range right.range ∧ NonClassical left.range ∧
    NonClassical right.range ∧ Undivided left.range ∧ Undivided right.range :=
  ⟨pair_joint, pair_nonclassical.1, pair_nonclassical.2, pair_undivided, pair_undivided_right⟩

end InsideKernel.Reconstruction
