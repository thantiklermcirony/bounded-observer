import Mathlib

/-!
# Reconstruction: the rules give only quantum records

Theorem 1 of `THE_CLOSED_KERNEL.md`, for all the round trips of one observer.

* `rules_iff_quantum`: values obey rules 1 to 3 exactly when they are traces of capacity-`n` records.
* `QuantumWeb.unique`: the records are unique up to a change of private frame.
* `joined_trace`: for matrices, the recursion `joined` is the signed sum over all permutations.

Many observers joined by links are in `InsideKernel/Web.lean`. Rule 4 is not covered.
-/

namespace InsideKernel.Reconstruction

open Polynomial

/-! ## Rule 3, as a recursion -/

/-- The signed sum over all ways of joining `k` trips. The first trip either closes by itself or is
joined to one of the others. -/
def joined {M : Type*} [Mul M] (W : M → ℂ) : (k : ℕ) → (Fin k → M) → ℂ
  | 0, _ => 1
  | k + 1, a => W (a 0) * joined W k (Fin.tail a)
      - ∑ j, joined W k (Function.update (Fin.tail a) j (Fin.tail a j * a 0))

theorem joined_const {M : Type*} [Mul M] (W : M → ℂ) (p : M) (hp : p * p = p) (k : ℕ) :
    joined W k (fun _ => p) = ∏ i ∈ Finset.range k, (W p - i) := by
  induction k with
  | zero => simp [joined]
  | succ k ih =>
    have h1 : Fin.tail (fun _ : Fin (k + 1) => p) = fun _ => p := rfl
    have h2 : ∀ j : Fin k, Function.update (fun _ : Fin k => p) j p = fun _ => p := fun j =>
      Function.update_eq_self j (fun _ : Fin k => p)
    simp only [joined, h1, hp, h2, ih, Finset.prod_range_succ, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
    ring

section Algebra

variable {A : Type*} [Ring A] [Algebra ℂ A]

theorem joined_powers (W : A →ₗ[ℂ] ℂ) (x : A) (k : ℕ) (m : Fin (k + 1) → ℕ) (hm : ∀ i, 1 ≤ m i) :
    ∃ Q : ℂ[X], Q.natDegree ≤ ∑ i, m i ∧ Q.coeff (∑ i, m i) = (-1) ^ k * (k.factorial : ℂ) ∧
      ∀ b : A, joined W (k + 1) (fun i => (if i = Fin.last k then b else 1) * x ^ m i)
        = W (b * aeval x Q) := by
  induction k with
  | zero =>
    refine ⟨X ^ m 0, by simp, by simp, fun b => ?_⟩
    simp [joined]
  | succ k ih =>
    obtain ⟨Q, hQd, -, hQ⟩ := ih (Fin.tail m) fun i => hm _
    have hm' : ∀ j i, 1 ≤ Function.update (Fin.tail m) j (Fin.tail m j + m 0) i := by
      intro j i
      by_cases h : i = j
      · subst h; simp [Nat.le_add_left_of_le (hm 0)]
      · simpa [h, Fin.tail] using hm i.succ
    choose R hRd hRc hR using fun j => ih (Function.update (Fin.tail m) j (Fin.tail m j + m 0)) (hm' j)
    have hs : ∑ i, m i = m 0 + ∑ i, Fin.tail m i := Fin.sum_univ_succ m
    have hsum : ∀ j, ∑ i, Function.update (Fin.tail m) j (Fin.tail m j + m 0) i = ∑ i, m i := by
      intro j
      rw [Finset.sum_update_of_mem (Finset.mem_univ j), hs,
        ← Finset.add_sum_erase _ _ (Finset.mem_univ j), Finset.sdiff_singleton_eq_erase]
      ring
    simp only [hsum] at hRd hRc
    refine ⟨C (W (x ^ m 0)) * Q - ∑ j, R j, ?_, ?_, fun b => ?_⟩
    · refine (natDegree_sub_le _ _).trans (max_le ?_ (natDegree_sum_le_of_forall_le _ _ fun j _ => hRd j))
      exact (natDegree_C_mul_le _ _).trans (hQd.trans (by omega))
    · have h0 : Q.coeff (∑ i, m i) = 0 :=
        coeff_eq_zero_of_natDegree_lt (by have := hm 0; omega)
      simp only [coeff_sub, coeff_C_mul, h0, Polynomial.finsetSum_coeff, hRc, Finset.sum_const,
        Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.factorial_succ]
      push_cast; ring
    · have hl : ∀ i : Fin (k + 1), (i.succ = Fin.last (k + 1)) ↔ i = Fin.last k := fun i => by
        rw [← Fin.succ_last, Fin.succ_inj]
      have ht : Fin.tail (fun i => (if i = Fin.last (k + 1) then b else 1) * x ^ m i)
          = fun i => (if i = Fin.last k then b else 1) * x ^ Fin.tail m i := by
        funext i; simp only [Fin.tail, hl]
      have h00 : (0 : Fin (k + 2)) ≠ Fin.last (k + 1) := by simp [Fin.ext_iff]
      have hu : ∀ j, Function.update (fun i => (if i = Fin.last k then b else 1) * x ^ Fin.tail m i) j
          (((if j = Fin.last k then b else 1) * x ^ Fin.tail m j) * (1 * x ^ m 0))
          = fun i => (if i = Fin.last k then b else 1) *
              x ^ Function.update (Fin.tail m) j (Fin.tail m j + m 0) i := by
        intro j; funext i
        by_cases h : i = j
        · subst h; simp [pow_add, mul_assoc]
        · simp [h]
      rw [joined]
      simp only [ht, if_neg h00, hu, hQ, hR]
      simp only [one_mul, map_sub, map_mul, aeval_C, map_sum, mul_sub, Finset.mul_sum]
      rw [← Algebra.smul_def, mul_smul_comm, map_smul, smul_eq_mul]

end Algebra

/-! ## Records inside an algebra with a faithful account -/

section Faithful

variable {A : Type*} [Ring A] [Algebra ℂ A] [StarRing A] [StarModule ℂ A]

/-- A yes/no record. -/
structure Rec (p : A) : Prop where
  star : star p = p
  idem : p * p = p

/-- What passes through `p` obeys rule 3 for some capacity. -/
def Fits (τ : A →ₗ[ℂ] ℂ) (p : A) : Prop :=
  ∃ k : ℕ, ∀ a : Fin (k + 1) → A, joined τ (k + 1) (fun i => p * a i * p) = 0

/-- What the rules give once loops that nothing can tell apart are identified. The whole is made of
finitely many records that exclude one another, and rule 3 holds inside each. With one observer
there is one such record, the whole itself. With many, there is one for each observer. -/
structure Account (τ : A →ₗ[ℂ] ℂ) (n : ℕ) : Prop where
  cyc : ∀ a b, τ (a * b) = τ (b * a)
  herm : ∀ a, τ (star a) = star (τ a)
  pos : ∀ a, a ≠ 0 → 0 < (τ (star a * a)).re
  whole : ∃ (m : ℕ) (p : Fin m → A), (∀ i, Rec (p i) ∧ Fits τ (p i)) ∧
    (∀ i j, i ≠ j → p i * p j = 0) ∧ ∑ i, p i = 1
  one : τ 1 = n

/-- A record that cannot be split. -/
structure Least (e : A) : Prop extends Rec e where
  ne : e ≠ 0
  least : ∀ f, Rec f → e * f = f → f ≠ 0 → f = e

omit [StarModule ℂ A] in
theorem Rec.flip {p f : A} (hp : Rec p) (hf : Rec f) (h : p * f = f) : f * p = f := by
  have := congrArg Star.star h; rwa [star_mul, hf.star, hp.star] at this

omit [StarModule ℂ A] in
theorem Fits.below {τ : A →ₗ[ℂ] ℂ} {p f : A} (hp : Rec p) (hf : Rec f) (h : p * f = f)
    (H : Fits τ p) : Fits τ f := by
  obtain ⟨k, hk⟩ := H
  refine ⟨k, fun a => ?_⟩
  have : (fun i => f * a i * f) = fun i => p * (f * a i * f) * p := by
    funext i
    rw [← mul_assoc, ← mul_assoc, h, mul_assoc _ f p, hp.flip hf h]
  rw [this]; exact hk _

variable {τ : A →ₗ[ℂ] ℂ} {n : ℕ} (H : Account τ n)
include H

/-- Boundedness makes every element solve a polynomial. -/
theorem Account.algebraic {p x : A} (hp : Rec p) (hf : Fits τ p) (h1 : p * x = x) (h2 : x * p = x) :
    ∃ Q : ℂ[X], Q ≠ 0 ∧ aeval x Q = 0 := by
  obtain ⟨k, hk⟩ := hf
  obtain ⟨Q, -, hc, hQ⟩ := joined_powers τ x k (fun _ => 1) fun _ => le_rfl
  have hQ0 : Q ≠ 0 := by
    rintro rfl
    simp [Nat.factorial_ne_zero] at hc
  have key : ∀ b, τ (p * b * aeval x Q) = 0 := fun b => by
    rw [← hQ, ← hk fun i => if i = Fin.last k then b * x else x]
    congr 1
    funext i
    by_cases h : i = Fin.last k
    · simp only [h, if_true, pow_one, mul_assoc, h2]
    · simp only [h, if_false, pow_one, one_mul, h1, h2]
  have h0 : aeval x Q * p = 0 := by
    by_contra h
    have := H.pos _ h
    have e : τ (star (aeval x Q * p) * (aeval x Q * p)) = τ (p * star (aeval x Q) * aeval x Q) := by
      rw [star_mul, hp.star, ← mul_assoc, H.cyc, ← mul_assoc, ← mul_assoc, hp.idem]
    rw [e, key] at this
    simp at this
  refine ⟨Q * X, mul_ne_zero hQ0 X_ne_zero, ?_⟩
  rw [map_mul, aeval_X, ← h1, ← mul_assoc, h1, h0, zero_mul]

omit H in
theorem weight {p : A} (hp : Rec p) (hf : Fits τ p) : ∃ k : ℕ, τ p = k := by
  obtain ⟨n, hn⟩ := hf
  have h := hn fun _ => p
  simp only [hp.idem] at h
  rw [joined_const _ _ hp.idem] at h
  obtain ⟨k, -, h0⟩ := Finset.prod_eq_zero_iff.mp h
  exact ⟨k, sub_eq_zero.mp h0⟩

theorem Account.weight_pos {p : A} (hp : Rec p) (hf : Fits τ p) (h0 : p ≠ 0) :
    ∃ k : ℕ, 0 < k ∧ τ p = k := by
  obtain ⟨k, hk⟩ := weight hp hf
  refine ⟨k, ?_, hk⟩
  have := H.pos p h0
  rw [hp.star, hp.idem, hk] at this
  exact_mod_cast this

omit H [StarRing A] [StarModule ℂ A] in
theorem aeval_eigen {x y : A} {l : ℂ} (h : x * y = l • y) (q : ℂ[X]) :
    aeval x q * y = q.eval l • y := by
  induction q using Polynomial.induction_on' with
  | add p q hp hq => simp [add_mul, hp, hq, add_smul]
  | monomial k c =>
    have : ∀ k : ℕ, x ^ k * y = l ^ k • y := by
      intro k
      induction k with
      | zero => simp
      | succ k ih => rw [pow_succ', mul_assoc, ih, mul_smul_comm, h, smul_smul, pow_succ]
    rw [aeval_monomial, eval_monomial, mul_assoc, this, ← Algebra.smul_def, smul_smul]

omit H [StarRing A] [StarModule ℂ A] in
theorem exists_eigen {x e : A} (he : e ≠ 0) :
    ∀ (d : ℕ) (Q : ℂ[X]), Q.natDegree = d → Q ≠ 0 → aeval x Q * e = 0 →
      ∃ (l : ℂ) (q : ℂ[X]), aeval x q * e ≠ 0 ∧ x * (aeval x q * e) = l • (aeval x q * e) := by
  intro d
  induction d with
  | zero =>
    intro Q hd h0 hQ
    rw [eq_C_of_natDegree_eq_zero hd] at hQ h0
    rw [aeval_C, ← Algebra.smul_def] at hQ
    rcases smul_eq_zero.mp hQ with h | h
    · simp [h] at h0
    · exact absurd h he
  | succ d ih =>
    intro Q hd h0 hQ
    obtain ⟨l, hl⟩ := IsAlgClosed.exists_root Q (by
      rw [degree_eq_natDegree h0, hd]; exact_mod_cast d.succ_ne_zero)
    obtain ⟨q, rfl⟩ := dvd_iff_isRoot.mpr hl
    have hq : q ≠ 0 := right_ne_zero_of_mul h0
    by_cases h : aeval x q * e = 0
    · refine ih q ?_ hq h
      rw [natDegree_mul (X_sub_C_ne_zero l) hq, natDegree_X_sub_C] at hd
      omega
    · refine ⟨l, q, h, ?_⟩
      rw [map_mul, mul_assoc, map_sub, aeval_X, aeval_C, sub_mul, sub_eq_zero,
        ← Algebra.smul_def] at hQ
      exact hQ

omit H [StarRing A] [StarModule ℂ A] in
theorem commute_aeval {x c : A} (h : Commute x c) (q : ℂ[X]) : Commute (aeval x q) c := by
  induction q using Polynomial.induction_on' with
  | add p q hp hq => rw [map_add]; exact hp.add_left hq
  | monomial k a =>
    rw [aeval_monomial]
    exact (Algebra.commute_algebraMap_left a c).mul_left (h.pow_left k)

/-- Nothing inside a least record varies, for self-echoing elements. -/
theorem Account.scalar_sa {e x : A} (he : Least e) (hfit : Fits τ e) (hx : star x = x) (h1 : e * x = x)
    (h2 : x * e = x) : ∃ l : ℂ, x = l • e := by
  obtain ⟨Q, hQ0, hQ⟩ := H.algebraic he.toRec hfit h1 h2
  obtain ⟨l, q, hy0, hy⟩ := exists_eigen (x := x) he.ne _ Q rfl hQ0 (by rw [hQ, zero_mul])
  set y := aeval x q * e with hydef
  have cxe : Commute x e := by rw [Commute, SemiconjBy, h1, h2]
  have cxy : Commute x y := ((commute_aeval (Commute.refl x) q).symm).mul_right cxe
  have cxs : Commute x (star y) := by
    have := congrArg star cxy.eq
    rw [star_mul x y, star_mul y x, hx] at this
    exact this.symm
  have cey : Commute e y := ((commute_aeval cxe q).symm).mul_right (Commute.refl e)
  have ces : Commute e (star y) := by
    have := congrArg star cey.eq
    rw [star_mul e y, star_mul y e, he.star] at this
    exact this.symm
  have cys : Commute y (star y) := (commute_aeval cxs q).mul_left ces
  have hey : e * y = y := by rw [cey.eq, hydef, mul_assoc, he.idem]
  have hyy : y * y = q.eval l • y := by
    calc y * y = aeval x q * (e * y) := by rw [hydef, mul_assoc]
      _ = q.eval l • y := by rw [hey, aeval_eigen hy]
  set c := q.eval l
  set z := star y * y with hz
  have hzs : star z = z := by simp [hz]
  have hz0 : z ≠ 0 := fun h => by
    have := H.pos y hy0
    rw [← hz, h] at this; simp at this
  have hzz : z * z = (star c * c) • z := by
    have : star y * star y = star c • star y := by rw [← star_mul, hyy, star_smul]
    calc z * z = star y * (y * star y) * y := by simp only [hz, mul_assoc]
      _ = (star y * star y) * (y * y) := by rw [cys.eq]; simp only [mul_assoc]
      _ = (star c * c) • z := by
        rw [this, hyy, smul_mul_smul_comm]
  have hc : star c * c ≠ 0 := fun h => by
    have := H.pos z hz0
    rw [hzs, hzz, h] at this; simp at this
  have hcs : star (star c * c) = star c * c := by simp [mul_comm]
  have hf : Rec ((star c * c)⁻¹ • z) := by
    constructor
    · rw [star_smul, hzs, star_inv₀, hcs]
    · rw [smul_mul_smul_comm, hzz, smul_smul]
      congr 1; field_simp
  have hez : e * z = z := by rw [hz, ← mul_assoc, ces.eq, mul_assoc, hey]
  have hfe := he.least _ hf (by rw [mul_smul_comm, hez]) (smul_ne_zero (inv_ne_zero hc) hz0)
  refine ⟨l, ?_⟩
  have hxz : x * z = l • z := by rw [hz, ← mul_assoc, cxs.eq, mul_assoc, hy, mul_smul_comm]
  calc x = x * e := h2.symm
    _ = l • e := by rw [← hfe, mul_smul_comm, hxz, smul_comm]

/-- Nothing inside a least record varies. -/
theorem Account.scalar {e x : A} (he : Least e) (hfit : Fits τ e) (h1 : e * x = x) (h2 : x * e = x) :
    ∃ l : ℂ, x = l • e := by
  have s1 : star x * e = star x := by
    have := congrArg star h1; rwa [star_mul, he.star] at this
  have s2 : e * star x = star x := by
    have := congrArg star h2; rwa [star_mul, he.star] at this
  obtain ⟨a, ha⟩ := H.scalar_sa he hfit (x := x + star x) (by simp [add_comm])
    (by rw [mul_add, h1, s2]) (by rw [add_mul, h2, s1])
  obtain ⟨b, hb⟩ := H.scalar_sa he hfit (x := Complex.I • (x - star x))
    (by rw [star_smul, star_sub, star_star, Complex.star_def, Complex.conj_I, neg_smul, ← smul_neg,
          neg_sub])
    (by rw [mul_smul_comm, mul_sub, h1, s2]) (by rw [smul_mul_assoc, sub_mul, h2, s1])
  refine ⟨(1 / 2) * (a - Complex.I * b), ?_⟩
  have h3 : x - star x = (-Complex.I * b) • e := by
    rw [mul_smul, ← hb, smul_smul]; simp
  calc x = (1 / 2 : ℂ) • ((x + star x) + (x - star x)) := by
        rw [add_add_sub_cancel, ← two_smul ℂ x, smul_smul]; norm_num
    _ = _ := by rw [ha, h3, ← add_smul, smul_smul]; congr 1; ring

omit H [Algebra ℂ A] [StarModule ℂ A] in
theorem below (E : Finset A) (s : A) (h1 : ∀ e ∈ E, Least e)
    (h2 : ∀ e ∈ E, ∀ f ∈ E, e ≠ f → e * f = 0) (h3 : ∑ e ∈ E, e = s) :
    ∀ e ∈ E, e * s = e ∧ s * e = e := by
  intro e he
  constructor
  · rw [← h3, Finset.mul_sum, Finset.sum_eq_single e (fun f hf hne => h2 e he f hf hne.symm)
      (fun h => absurd he h), (h1 e he).idem]
  · rw [← h3, Finset.sum_mul, Finset.sum_eq_single e (fun f hf hne => h2 f hf e he hne)
      (fun h => absurd he h), (h1 e he).idem]

/-- Every record is a finite sum of least records that exclude one another. -/
theorem Account.split : ∀ (k : ℕ) (p : A), Rec p → Fits τ p → τ p = k →
    ∃ E : Finset A, (∀ e ∈ E, Least e ∧ Fits τ e) ∧ (∀ e ∈ E, ∀ f ∈ E, e ≠ f → e * f = 0) ∧ ∑ e ∈ E, e = p := by
  classical
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro p hp hfit hk
    by_cases h0 : p = 0
    · exact ⟨∅, by simp, by simp, by simp [h0]⟩
    by_cases hl : Least p
    · exact ⟨{p}, by simpa using ⟨hl, hfit⟩, by simp, by simp⟩
    have : ∃ f, Rec f ∧ p * f = f ∧ f ≠ 0 ∧ f ≠ p := by
      by_contra hc
      push Not at hc
      exact hl ⟨hp, h0, fun f a b c => hc f a b c⟩
    obtain ⟨f, hf, hpf, hf0, hfp⟩ := this
    have hfp' : f * p = f := by
      have := congrArg star hpf; rwa [star_mul, hf.star, hp.star] at this
    have hg : Rec (p - f) := ⟨by rw [star_sub, hp.star, hf.star], by
      rw [mul_sub, sub_mul, sub_mul, hp.idem, hpf, hfp', hf.idem]; abel⟩
    have hff := hfit.below hp hf hpf
    have hgf := hfit.below hp hg (by rw [mul_sub, hp.idem, hpf])
    obtain ⟨a, ha, hfa⟩ := H.weight_pos hf hff hf0
    obtain ⟨b, hb, hgb⟩ := H.weight_pos hg hgf (sub_ne_zero.mpr hfp.symm)
    have hab : a + b = k := by
      have : (a : ℂ) + b = k := by rw [← hfa, ← hgb, ← map_add, add_sub_cancel, hk]
      exact_mod_cast this
    obtain ⟨E, hE1, hE2, hE3⟩ := ih a (by omega) f hf hff hfa
    obtain ⟨F, hF1, hF2, hF3⟩ := ih b (by omega) (p - f) hg hgf hgb
    have fg : f * (p - f) = 0 := by rw [mul_sub, hfp', hf.idem, sub_self]
    have gf : (p - f) * f = 0 := by rw [sub_mul, hpf, hf.idem, sub_self]
    have x1 : ∀ e ∈ E, ∀ e' ∈ F, e * e' = 0 := fun e he e' he' => by
      rw [← (below E f (fun e h => (hE1 e h).1) hE2 hE3 e he).1, ← (below F _ (fun e h => (hF1 e h).1) hF2 hF3 e' he').2, mul_assoc,
        ← mul_assoc f, fg, zero_mul, mul_zero]
    have x2 : ∀ e ∈ F, ∀ e' ∈ E, e * e' = 0 := fun e he e' he' => by
      rw [← (below F _ (fun e h => (hF1 e h).1) hF2 hF3 e he).1, ← (below E f (fun e h => (hE1 e h).1) hE2 hE3 e' he').2, mul_assoc,
        ← mul_assoc (p - f), gf, zero_mul, mul_zero]
    have hd : Disjoint E F := Finset.disjoint_left.mpr fun e he he' =>
      (hE1 e he).1.ne (by rw [← (hE1 e he).1.idem]; exact x1 e he e he')
    refine ⟨E ∪ F, ?_, ?_, ?_⟩
    · intro e he
      rcases Finset.mem_union.mp he with h | h
      exacts [hE1 e h, hF1 e h]
    · intro e he e' he' hne
      rcases Finset.mem_union.mp he with h | h <;> rcases Finset.mem_union.mp he' with h' | h'
      exacts [hE2 e h e' h' hne, x1 e h e' h', x2 e h e' h', hF2 e h e' h' hne]
    · rw [Finset.sum_union hd, hE3, hF3, add_sub_cancel]

/-- The whole is a finite sum of least records that exclude one another. -/
theorem Account.split_whole :
    ∃ E : Finset A, (∀ e ∈ E, Least e ∧ Fits τ e) ∧ (∀ e ∈ E, ∀ f ∈ E, e ≠ f → e * f = 0) ∧
      ∑ e ∈ E, e = 1 := by
  classical
  obtain ⟨m, p, h1, h2, h3⟩ := H.whole
  choose k hk using fun i => weight (h1 i).1 (h1 i).2
  choose E hE1 hE2 hE3 using fun i => H.split (k i) (p i) (h1 i).1 (h1 i).2 (hk i)
  have cross : ∀ i j, i ≠ j → ∀ e ∈ E i, ∀ f ∈ E j, e * f = 0 := fun i j hij e he f hf => by
    rw [← (below (E i) _ (fun e h => (hE1 i e h).1) (hE2 i) (hE3 i) e he).1,
      ← (below (E j) _ (fun e h => (hE1 j e h).1) (hE2 j) (hE3 j) f hf).2, mul_assoc,
      ← mul_assoc (p i), h2 i j hij, zero_mul, mul_zero]
  refine ⟨Finset.univ.biUnion E, ?_, ?_, ?_⟩
  · intro e he
    obtain ⟨i, -, hi⟩ := Finset.mem_biUnion.mp he
    exact hE1 i e hi
  · intro e he f hf hne
    obtain ⟨i, -, hi⟩ := Finset.mem_biUnion.mp he
    obtain ⟨j, -, hj⟩ := Finset.mem_biUnion.mp hf
    by_cases h : i = j
    · subst h; exact hE2 i e hi f hj hne
    · exact cross i j h e hi f hj
  · rw [Finset.sum_biUnion, ← h3]
    · exact Finset.sum_congr rfl fun i _ => hE3 i
    · intro i _ j _ hij
      exact Finset.disjoint_left.mpr fun e he he' =>
        (hE1 i e he).1.ne (by rw [← (hE1 i e he).1.idem]; exact cross i j hij e he e he')

/-! ## Links between least records -/

/-- `v` carries the least record `f` onto the least record `e`. -/
structure Carry (e f v : A) : Prop where
  out : v * star v = e
  back : star v * v = f

omit H [StarModule ℂ A] in
theorem Carry.left {e f v : A} (hf : Rec f) (h : Carry e f v) (h0 : v * f = v) : e * v = v := by
  rw [← h.out, mul_assoc, h.back, h0]

theorem Account.carry {e f x : A} (he : Least e) (hf : Least f) (hfit : Fits τ f)
    (h1 : e * x = x) (h2 : x * f = x)
    (h0 : x ≠ 0) : ∃ v, Carry e f v ∧ e * v = v ∧ v * f = v := by
  have s1 : f * star x = star x := by
    have := congrArg star h2; rwa [star_mul, hf.star] at this
  obtain ⟨l, hl⟩ := H.scalar hf hfit (x := star x * x) (by rw [← mul_assoc, s1]) (by rw [mul_assoc, h2])
  obtain ⟨k, hk, hkf⟩ := H.weight_pos hf.toRec hfit hf.ne
  have hp := H.pos x h0
  have him : (τ (star x * x)).im = 0 := by
    have := H.herm (star x * x)
    rw [star_mul, star_star] at this
    have := congrArg Complex.im this
    simp at this; linarith
  rw [hl, map_smul, hkf, smul_eq_mul] at hp him
  simp only [Complex.mul_re, Complex.mul_im, Complex.natCast_re, Complex.natCast_im, mul_zero,
    sub_zero, zero_add] at hp him
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  have lre : 0 < l.re := pos_of_mul_pos_left hp hk'.le
  have lim : l.im = 0 := by
    rcases mul_eq_zero.mp him with h | h
    · exact h
    · exact absurd h hk'.ne'
  have hlr : l = ((Real.sqrt l.re : ℝ) : ℂ) * (Real.sqrt l.re : ℝ) := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt lre.le]
    exact Complex.ext (by simp) (by simpa using lim)
  set r : ℂ := ((Real.sqrt l.re : ℝ) : ℂ)
  have hr : r ≠ 0 := by simpa [r] using (Real.sqrt_pos.mpr lre).ne'
  have hrs : star r = r := by simp [r]
  set v := r⁻¹ • x with hv
  have hev : e * v = v := by rw [hv, mul_smul_comm, h1]
  have hvf : v * f = v := by rw [hv, smul_mul_assoc, h2]
  have hb : star v * v = f := by
    rw [hv, star_smul, smul_mul_smul_comm, hl, star_inv₀, hrs, hlr, smul_smul]
    have : r⁻¹ * r⁻¹ * (r * r) = 1 := by field_simp
    rw [this, one_smul]
  refine ⟨v, ⟨?_, hb⟩, hev, hvf⟩
  refine he.least _ ⟨by simp, ?_⟩ (by rw [← mul_assoc, hev]) fun h => ?_
  · rw [mul_assoc, ← mul_assoc (star v), hb, ← mul_assoc, hvf]
  · have : v = 0 := by rw [← hvf, ← hb, ← mul_assoc, h, zero_mul]
    rw [this] at hb
    exact hf.ne (by simpa using hb.symm)

omit H [StarRing A] [StarModule ℂ A] [Algebra ℂ A] [Ring A] in
/-- A yes/no matrix of trace `k` has `k` orthonormal columns that it keeps. -/
theorem frame (P : Matrix (Fin n) (Fin n) ℂ) (h1 : P.conjTranspose = P) (h2 : P * P = P) (k : ℕ)
    (hk : P.trace = k) : ∃ u : Matrix (Fin n) (Fin k) ℂ, u.conjTranspose * u = 1 ∧ P * u = u := by
  classical
  have hP : P.IsHermitian := h1
  let b := hP.eigenvectorBasis
  have hb : ∀ i, P.mulVec (b i) = (hP.eigenvalues i : ℂ) • (b i : Fin n → ℂ) := fun i => by
    have := hP.mulVec_eigenvectorBasis i
    simpa using this
  have h01 : ∀ i, hP.eigenvalues i = 0 ∨ hP.eigenvalues i = 1 := by
    intro i
    have e1 : P.mulVec (P.mulVec (b i)) = P.mulVec (b i) := by rw [Matrix.mulVec_mulVec, h2]
    rw [hb, Matrix.mulVec_smul, hb, smul_smul] at e1
    have hne : (b i : Fin n → ℂ) ≠ 0 := fun h => b.orthonormal.ne_zero i (by ext x; exact congrFun h x)
    have e2 : ((hP.eigenvalues i : ℂ) * hP.eigenvalues i) = hP.eigenvalues i :=
      smul_left_injective ℂ hne e1
    have e3 : hP.eigenvalues i * hP.eigenvalues i = hP.eigenvalues i := by exact_mod_cast e2
    have e4 : hP.eigenvalues i * (hP.eigenvalues i - 1) = 0 := by rw [mul_sub, e3, mul_one, sub_self]
    rcases mul_eq_zero.mp e4 with h | h
    · exact Or.inl h
    · exact Or.inr (sub_eq_zero.mp h)
  let S := {i // hP.eigenvalues i = 1}
  have hS : Fintype.card S = k := by
    have := hP.trace_eq_sum_eigenvalues
    rw [hk] at this
    have e : ∑ i, (hP.eigenvalues i : ℂ) = Fintype.card S := by
      rw [Fintype.card_subtype, Finset.card_filter]
      push_cast
      refine Finset.sum_congr rfl fun i _ => ?_
      rcases h01 i with h | h <;> simp [h]
    have e' : (k : ℂ) = Fintype.card S := by rw [this]; simpa using e
    exact_mod_cast e'.symm
  let φ : Fin k ≃ S := (Fintype.equivFinOfCardEq hS).symm
  refine ⟨Matrix.of fun x s => (b (φ s)) x, ?_, ?_⟩
  · ext s t
    have := b.orthonormal.inner_right_fintype
    have h := (orthonormal_iff_ite.mp b.orthonormal) (φ s) (φ t)
    rw [Matrix.one_apply, Matrix.mul_apply]
    simp only [Matrix.conjTranspose_apply, Matrix.of_apply]
    rw [PiLp.inner_apply] at h
    simp only [RCLike.inner_apply] at h
    rw [show (∑ x, star ((b (φ s)) x) * (b (φ t)) x) = ∑ x, (b (φ t)) x * (starRingEnd ℂ) ((b (φ s)) x)
      from Finset.sum_congr rfl fun x _ => mul_comm _ _, h]
    simp [Subtype.ext_iff.symm, φ.injective.eq_iff]
  · ext x s
    have := congrFun (hb (φ s)) x
    rw [(φ s).2] at this
    simpa [Matrix.mul_apply, Matrix.mulVec, dotProduct] using this

/-- **The algebra of any bounded account is one web of quantum records.** -/
theorem Account.web : ∃ ρ : A →ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ,
    (∀ a, ρ (star a) = (ρ a).conjTranspose) ∧ (∀ a, (ρ a).trace = τ a) ∧
    ∀ π : A →ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ, (∀ a, π (star a) = (π a).conjTranspose) →
      (∀ a, (π a).trace = τ a) →
      ∃ U : Matrix (Fin n) (Fin n) ℂ, U.conjTranspose * U = 1 ∧
        ∀ a, U.conjTranspose * π a * U = ρ a := by
  classical
  obtain ⟨E, hE, hE2, hE3⟩ := H.split_whole
  have hE1 := fun e h => (hE e h).1
  have hEf := fun e h => (hE e h).2
  let R : E → E → Prop := fun e f => ∃ v : A, Carry (e : A) f v ∧ (e : A) * v = v ∧ v * f = v
  have Rrefl : ∀ e, R e e := fun e =>
    have h := hE1 e e.2
    ⟨e, ⟨by rw [h.star, h.idem], by rw [h.star, h.idem]⟩, h.idem, h.idem⟩
  have Rsymm : ∀ {e f}, R e f → R f e := by
    rintro e f ⟨v, hv, h1, h2⟩
    have s1 := congrArg star h1
    have s2 := congrArg star h2
    rw [star_mul, (hE1 e e.2).star] at s1
    rw [star_mul, (hE1 f f.2).star] at s2
    exact ⟨star v, ⟨by rw [star_star, hv.back], by rw [star_star, hv.out]⟩, s2, s1⟩
  have Rtrans : ∀ {e f g}, R e f → R f g → R e g := by
    rintro e f g ⟨v, hv, h1, h2⟩ ⟨w, hw, h3, h4⟩
    refine ⟨v * w, ⟨?_, ?_⟩, by rw [← mul_assoc, h1], by rw [mul_assoc, h4]⟩
    · rw [star_mul, mul_assoc, ← mul_assoc w, hw.out, ← mul_assoc, h2, hv.out]
    · rw [star_mul, mul_assoc, ← mul_assoc (star v), hv.back, h3, hw.back]
  let St : Setoid E := ⟨R, Rrefl, Rsymm, Rtrans⟩
  let r : E → E := fun i => Quotient.out (Quotient.mk St i)
  have hr : ∀ i, R i (r i) := fun i => Rsymm (Quotient.exact (Quotient.out_eq (Quotient.mk St i)))
  have hrr : ∀ {i j}, R (r i) (r j) → r i = r j := fun {i j} h => by
    have : Quotient.mk St i = Quotient.mk St j :=
      Quotient.sound (Rtrans (hr i) (Rtrans h (Rsymm (hr j))))
    simp only [r, this]
  choose v hv hv1 hv2 using hr
  have sv1 : ∀ i, star (v i) * (i : A) = star (v i) := fun i => by
    have := congrArg star (hv1 i); rwa [star_mul, (hE1 i i.2).star] at this
  have sv2 : ∀ i, (r i : A) * star (v i) = star (v i) := fun i => by
    have := congrArg star (hv2 i); rwa [star_mul, (hE1 _ (r i).2).star] at this
  choose wt wpos hwt using fun i : E => H.weight_pos (hE1 i i.2).toRec (hEf i i.2) (hE1 i i.2).ne
  have wr : ∀ i, τ (r i : A) = τ (i : A) := fun i => by
    rw [← (hv i).back, H.cyc, (hv i).out]
  have wne : ∀ i : E, τ (i : A) ≠ 0 := fun i => by
    rw [hwt]; exact_mod_cast (wpos i).ne'
  have wteq : ∀ {i j}, r i = r j → wt i = wt j := fun {i j} h => by
    have : (wt i : ℂ) = wt j := by rw [← hwt, ← hwt, ← wr i, ← wr j, h]
    exact_mod_cast this
  have rr : ∀ i, r (r i) = r i := fun i => by
    have : Quotient.mk St (r i) = Quotient.mk St i := Quotient.out_eq _
    simp only [r] at this ⊢
    rw [this]
  have wteq' : ∀ i, wt i = wt (r i) := fun i => wteq (rr i).symm
  let c : A → E → E → ℂ := fun a i j => τ (star (v i) * a * v j) / τ (r i : A)
  have key0 : ∀ a {i j}, r i ≠ r j → star (v i) * a * v j = 0 := fun a i j h => by
    by_contra h0
    obtain ⟨w, hw⟩ := H.carry (hE1 _ (r i).2) (hE1 _ (r j).2) (hEf _ (r j).2)
      (by rw [← mul_assoc, ← mul_assoc, sv2]) (by rw [mul_assoc, hv2]) h0
    exact h (hrr ⟨w, hw⟩)
  have c0 : ∀ a {i j}, r i ≠ r j → c a i j = 0 := fun a i j h => by
    simp only [c, key0 a h, map_zero, zero_div]
  have key1 : ∀ a {i j}, r i = r j → star (v i) * a * v j = c a i j • (r i : A) := fun a i j h => by
    obtain ⟨l, hl⟩ := H.scalar (hE1 _ (r i).2) (hEf _ (r i).2) (x := star (v i) * a * v j)
      (by rw [← mul_assoc, ← mul_assoc, sv2]) (by rw [h, mul_assoc, hv2])
    have : c a i j = l := by
      simp only [c, hl, map_smul, smul_eq_mul]
      exact mul_div_cancel_right₀ _ (wne _)
    rw [this, hl]
  have hsum : ∑ j : E, v j * star (v j) = 1 := by
    simp only [(hv _).out]
    rw [← hE3]; exact Finset.sum_coe_sort E fun e => e
  have cmul : ∀ a b i k, c (a * b) i k = ∑ j, c a i j * c b j k := by
    intro a b i k
    have h1 : star (v i) * (a * b) * v k
        = ∑ j, (star (v i) * a * v j) * (star (v j) * b * v k) := by
      calc star (v i) * (a * b) * v k = star (v i) * a * (∑ j : E, v j * star (v j)) * b * v k := by
            rw [hsum, mul_one]; simp only [mul_assoc]
        _ = _ := by simp only [Finset.mul_sum, Finset.sum_mul, mul_assoc]
    change τ (star (v i) * (a * b) * v k) / τ (r i : A) = _
    rw [h1, map_sum, Finset.sum_div]
    refine Finset.sum_congr rfl fun j _ => ?_
    by_cases h : r i = r j
    · rw [key1 a h, smul_mul_assoc, ← mul_assoc, ← mul_assoc, h, sv2, map_smul, smul_eq_mul,
        mul_div_assoc]
    · rw [key0 a h, c0 a h]; simp
  have cone : ∀ i j, c 1 i j = if i = j then 1 else 0 := by
    intro i j
    by_cases h : i = j
    · subst h
      simp only [c, mul_one, (hv i).back, if_true]
      exact div_self (wne _)
    · have : star (v i) * 1 * v j = 0 := by
        rw [mul_one, ← sv1 i, ← hv1 j, mul_assoc, ← mul_assoc (i : A),
          hE2 i i.2 j j.2 (fun h' => h (Subtype.ext h')), zero_mul, mul_zero]
      simp only [c, this, map_zero, zero_div, if_neg h]
  have cstar : ∀ a i j, c (star a) i j = star (c a j i) := by
    intro a i j
    by_cases h : r i = r j
    · have h1 : star (v i) * star a * v j = star (star (v j) * a * v i) := by
        simp only [star_mul, star_star, mul_assoc]
      have h2 : star (τ (r j : A)) = τ (r j : A) := by
        rw [← H.herm, (hE1 _ (r j).2).star]
      simp only [c, h1, H.herm, h, star_div₀, h2]
    · rw [c0 _ h, c0 _ (Ne.symm h), star_zero]
  let K := Σ i : E, Fin (wt i)
  let m : A → Matrix K K ℂ := fun a => Matrix.of fun p q => if (p.2 : ℕ) = q.2 then c a p.1 q.1 else 0
  have mapp : ∀ a p q, m a p q = if (p.2 : ℕ) = q.2 then c a p.1 q.1 else 0 := fun _ _ _ => rfl
  have mmul : ∀ a b, m (a * b) = m a * m b := by
    intro a b
    ext ⟨i, s⟩ ⟨k, u⟩
    rw [Matrix.mul_apply, Fintype.sum_sigma]
    simp only [mapp]
    have inner : ∀ j : E, (∑ t : Fin (wt j), (if (s : ℕ) = t then c a i j else 0) *
        (if (t : ℕ) = u then c b j k else 0)) = if (s : ℕ) = u then c a i j * c b j k else 0 := by
      intro j
      by_cases h : r i = r j
      · have hs : (s : ℕ) < wt j := wteq h ▸ s.2
        rw [Finset.sum_eq_single ⟨s, hs⟩]
        · simp
        · intro t _ ht
          rw [if_neg (fun h' => ht (Fin.ext h'.symm)), zero_mul]
        · simp
      · simp [c0 a h]
    simp only [inner]
    by_cases h : (s : ℕ) = u
    · simp only [h, if_true, cmul]
    · simp only [h, if_false, Finset.sum_const_zero]
  have mone : m 1 = 1 := by
    ext ⟨i, s⟩ ⟨j, t⟩
    simp only [mapp, cone, Matrix.one_apply]
    by_cases h : i = j
    · subst h
      simp [Fin.ext_iff]
    · simp [h]
  have mlin : ∀ (z : ℂ) a b, m (z • a + b) = z • m a + m b := by
    intro z a b
    ext p q
    have hc : c (z • a + b) p.1 q.1 = z * c a p.1 q.1 + c b p.1 q.1 := by
      simp only [c, mul_add, add_mul, mul_smul_comm, smul_mul_assoc, map_add, map_smul, smul_eq_mul]
      ring
    rw [Matrix.add_apply, Matrix.smul_apply, mapp, mapp, mapp, hc, smul_eq_mul]
    split_ifs <;> ring
  have mstar : ∀ a, m (star a) = (m a).conjTranspose := by
    intro a
    ext p q
    rw [Matrix.conjTranspose_apply, mapp, mapp, cstar]
    by_cases h : (p.2 : ℕ) = q.2
    · rw [if_pos h, if_pos h.symm]
    · rw [if_neg h, if_neg (Ne.symm h), star_zero]
  have mtr : ∀ a, (m a).trace = τ a := by
    intro a
    have h0 : (m a).trace = ∑ p : K, c a p.1 p.1 :=
      Finset.sum_congr rfl fun p _ => by rw [Matrix.diag_apply, mapp, if_pos rfl]
    rw [h0, Fintype.sum_sigma]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have : ∀ i : E, (wt i : ℂ) * c a i i = τ (a * (v i * star (v i))) := by
      intro i
      simp only [c]
      rw [← hwt, ← wr, mul_div_cancel₀ _ (wne _), mul_assoc, H.cyc, mul_assoc]
    simp only [this]
    rw [← map_sum, ← Finset.mul_sum, hsum, mul_one]
  have hK : Fintype.card K = n := by
    have h := mtr 1
    rw [mone, Matrix.trace_one, H.one] at h
    exact_mod_cast h
  let φ : K ≃ Fin n := Fintype.equivFinOfCardEq hK
  let ρ : A →ₐ[ℂ] Matrix K K ℂ := AlgHom.ofLinearMap
    { toFun := m
      map_add' := fun a b => by simpa using mlin 1 a b
      map_smul' := fun z a => by
        have h0 : m 0 = 0 := by simpa using mlin 1 0 0
        simpa [h0] using mlin z a 0 } mone mmul
  refine ⟨(Matrix.reindexAlgEquiv ℂ ℂ φ).toAlgHom.comp ρ, fun a => ?_, fun a => ?_, fun π hπ hπt => ?_⟩
  · change Matrix.reindex φ φ (m (star a)) = (Matrix.reindex φ φ (m a)).conjTranspose
    rw [mstar, Matrix.conjTranspose_reindex]
  · change (Matrix.reindex φ φ (m a)).trace = τ a
    rw [← mtr a]
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.reindex_apply, Matrix.submatrix_apply]
    exact Equiv.sum_comp φ.symm fun i => m a i i
  · have hu : ∀ i : E, ∃ u : Matrix (Fin n) (Fin (wt i)) ℂ, u.conjTranspose * u = 1 ∧
        π (r i : A) * u = u := fun i => by
      have h1 := hE1 _ (r i).2
      refine frame (π (r i : A)) (by rw [← hπ, h1.star]) (by rw [← map_mul, h1.idem]) (wt i) ?_
      rw [hπt, wr, hwt]
    choose u hu1 hu2 using hu
    have hur : ∀ i j, r i = r j → ∀ (s : Fin (wt i)) (t : Fin (wt j)),
        ((u (r i)).conjTranspose * u (r j)) (Fin.cast (wteq' i) s) (Fin.cast (wteq' j) t)
          = if (s : ℕ) = t then 1 else 0 := by
      intro i j h s t
      have : ∀ (k l : E) (h : k = l) (s : Fin (wt k)) (t : Fin (wt l)),
          ((u k).conjTranspose * u l) s t = if (s : ℕ) = t then 1 else 0 := by
        intro k l h s t
        subst h
        rw [hu1, Matrix.one_apply]
        simp only [Fin.ext_iff]
      exact this _ _ h _ _
    let V : Matrix (Fin n) K ℂ := Matrix.of fun x p =>
      (π (v p.1) * u (r p.1)) x (Fin.cast (wteq' p.1) p.2)
    have hur2 : ∀ i, π (r i : A) * u (r i) = u (r i) := fun i => by
      have := hu2 (r i)
      rwa [rr] at this
    have hV : ∀ a p q, (V.conjTranspose * π a * V) p q = m a p q := by
      rintro a ⟨i, s⟩ ⟨j, t⟩
      have e1 : (V.conjTranspose * π a * V) ⟨i, s⟩ ⟨j, t⟩
          = ((π (v i) * u (r i)).conjTranspose * π a * (π (v j) * u (r j)))
              (Fin.cast (wteq' i) s) (Fin.cast (wteq' j) t) := by
        simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, V, Matrix.of_apply]
      have e2 : (π (v i) * u (r i)).conjTranspose * π a * (π (v j) * u (r j))
          = (u (r i)).conjTranspose * π (star (v i) * a * v j) * u (r j) := by
        rw [Matrix.conjTranspose_mul, ← hπ, map_mul, map_mul]
        simp only [Matrix.mul_assoc]
      rw [e1, e2, mapp]
      by_cases h : r i = r j
      · rw [key1 a h, map_smul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_assoc]
        have : π (r i : A) * u (r j) = u (r j) := by rw [h, hur2]
        rw [this, Matrix.smul_apply, hur i j h, smul_eq_mul]
        split_ifs <;> simp
      · rw [key0 a h, map_zero, Matrix.mul_zero, Matrix.zero_mul, Matrix.zero_apply]
        simp [c0 a h]
    refine ⟨V.submatrix id φ.symm, ?_, fun a => ?_⟩
    · ext p q
      have := hV 1 (φ.symm p) (φ.symm q)
      rw [mone, map_one, Matrix.mul_one] at this
      have e : ((V.submatrix id φ.symm).conjTranspose * V.submatrix id φ.symm) p q
          = (V.conjTranspose * V) (φ.symm p) (φ.symm q) := rfl
      rw [e, this, Matrix.one_apply, Matrix.one_apply]
      simp
    · ext p q
      exact hV a (φ.symm p) (φ.symm q)

end Faithful

/-! ## Rule 3 is linear in each trip -/

section Linear

variable {A : Type*} [Ring A] [Algebra ℂ A]

theorem joined_lin (W : A →ₗ[ℂ] ℂ) : ∀ (k : ℕ) (a : Fin k → A) (i : Fin k) (z : ℂ) (x y : A),
    joined W k (Function.update a i (z • x + y))
      = z * joined W k (Function.update a i x) + joined W k (Function.update a i y) := by
  intro k
  induction k with
  | zero => intro a i; exact i.elim0
  | succ k ih =>
    intro a i z x y
    refine Fin.cases ?_ (fun i => ?_) i
    · simp only [joined, Fin.tail_update_zero, Function.update_self, mul_add, mul_smul_comm, ih,
        map_add, map_smul, smul_eq_mul, Finset.sum_add_distrib, ← Finset.mul_sum]
      ring
    · have h0 : ∀ v, Function.update a i.succ v 0 = a 0 := fun v =>
        Function.update_of_ne (Fin.succ_ne_zero i).symm _ _
      have hj : ∀ j, joined W k (Function.update (Function.update (Fin.tail a) i (z • x + y)) j
            (Function.update (Fin.tail a) i (z • x + y) j * a 0))
          = z * joined W k (Function.update (Function.update (Fin.tail a) i x) j
              (Function.update (Fin.tail a) i x j * a 0))
            + joined W k (Function.update (Function.update (Fin.tail a) i y) j
              (Function.update (Fin.tail a) i y j * a 0)) := by
        intro j
        by_cases h : j = i
        · subst h
          simp only [Function.update_self, Function.update_idem, add_mul, smul_mul_assoc, ih]
        · simp only [Function.update_of_ne h]
          have e : ∀ v w : A, Function.update (Function.update (Fin.tail a) i v) j w
              = Function.update (Function.update (Fin.tail a) j w) i v := fun v w =>
            Function.update_comm (Ne.symm h) _ _ _
          simp only [e, ih]
      simp only [joined, Fin.tail_update_succ, h0, hj, ih, Finset.sum_add_distrib, ← Finset.mul_sum]
      ring

/-- Rule 3 as a multilinear map. -/
noncomputable def joinedM (W : A →ₗ[ℂ] ℂ) (k : ℕ) : MultilinearMap (RingHom.id ℂ) (fun _ : Fin k => A) ℂ where
  toFun := joined W k
  map_update_add' := fun {inst} a i x y => by
    obtain rfl : inst = instDecidableEqFin k := Subsingleton.elim _ _
    simpa using joined_lin W k a i 1 x y
  map_update_smul' := fun {inst} a i z x => by
    obtain rfl : inst = instDecidableEqFin k := Subsingleton.elim _ _
    have h0 : joined W k (Function.update a i 0) = 0 := by
      simpa using joined_lin W k a i 1 0 0
    simpa [h0] using joined_lin W k a i z x 0

end Linear

theorem joined_comp {M N : Type*} [Mul M] [Mul N] (f : M → N) (hf : ∀ x y, f (x * y) = f x * f y)
    (W : N → ℂ) : ∀ (k : ℕ) (a : Fin k → M),
      joined W k (fun i => f (a i)) = joined (fun x => W (f x)) k a := by
  intro k
  induction k with
  | zero => intro a; rfl
  | succ k ih =>
    intro a
    have h1 : Fin.tail (fun i => f (a i)) = fun i => f (Fin.tail a i) := rfl
    have h2 : ∀ j, Function.update (fun i => f (Fin.tail a i)) j (f (Fin.tail a j) * f (a 0))
        = fun i => f (Function.update (Fin.tail a) j (Fin.tail a j * a 0) i) := by
      intro j; funext i
      by_cases h : i = j
      · subst h; simp [hf]
      · simp [h]
    simp only [joined, h1, h2, ih]

/-! ## From loops to their algebra -/

section Loops

open scoped ComplexOrder MonoidAlgebra
open MonoidAlgebra MulOpposite

variable {G : Type*} [Monoid G] [StarMul G]

/-- Rules 1 and 2 for the values `W` of the loops `G`. The echo of `g` is `star g`. -/
structure Base (W : G → ℂ) : Prop where
  /-- Rule 1: no starting point. -/
  cyc : ∀ g h, W (g * h) = W (h * g)
  /-- Rule 2: no negative chances. -/
  pos : ∀ (s : Finset G) (c : G → ℂ), 0 ≤ ∑ g ∈ s, ∑ h ∈ s, star (c g) * c h * W (star g * h)

/-- The three rules for the values `W` of the loops `G`. -/
structure Rules (W : G → ℂ) (n : ℕ) : Prop extends Base W where
  /-- Rule 3: bounded. -/
  bounded : ∀ a, joined W (n + 1) a = 0
  one : W 1 = n

/-- The echo on numbers. -/
noncomputable def echoNum : ℂ →+* ℂ[G]ᵐᵒᵖ where
  toFun z := op (single 1 (star z))
  map_one' := by rw [star_one]; rfl
  map_mul' z w := by rw [← op_mul, single_mul_single, one_mul, star_mul]
  map_zero' := by rw [star_zero, single_zero, op_zero]
  map_add' z w := by rw [star_add, single_add, op_add]

/-- The echo on loops. -/
noncomputable def echoLoop : G →* ℂ[G]ᵐᵒᵖ where
  toFun g := op (single (star g) 1)
  map_one' := by rw [star_one]; rfl
  map_mul' g h := by rw [← op_mul, single_mul_single, star_mul, one_mul]

/-- The echo on combinations of loops. -/
noncomputable def echoHom : ℂ[G] →+* ℂ[G]ᵐᵒᵖ :=
  liftNCRingHom echoNum echoLoop fun z g => by
    change op (single 1 (star z)) * op (single (star g) 1)
      = op (single (star g) 1) * op (single 1 (star z))
    rw [← op_mul, ← op_mul, single_mul_single, single_mul_single, one_mul, mul_one, one_mul, mul_one]

theorem echo_single (g : G) (z : ℂ) : unop (echoHom (single g z)) = single (star g) (star z) := by
  rw [echoHom, liftNCRingHom_single]
  change unop (op (single 1 (star z)) * op (single (star g) 1)) = _
  rw [← op_mul, unop_op, single_mul_single, one_mul, mul_one]

noncomputable instance : StarRing ℂ[G] where
  star a := unop (echoHom a)
  star_involutive a := by
    induction a using MonoidAlgebra.induction_linear with
    | zero => simp
    | add a b ha hb => simp only [map_add, unop_add, ha, hb]
    | single g z =>
      change unop (echoHom (unop (echoHom (single g z)))) = _
      rw [echo_single, echo_single, star_star, star_star]
  star_mul a b := by simp
  star_add a b := by simp

theorem star_single (g : G) (z : ℂ) : star (single g z : ℂ[G]) = single (star g) (star z) :=
  echo_single g z

instance : StarModule ℂ ℂ[G] where
  star_smul z a := by
    induction a using MonoidAlgebra.induction_linear with
    | zero => simp
    | add a b ha hb => simp only [smul_add, star_add, ha, hb]
    | single g y => rw [smul_single, star_single, star_single, smul_single, smul_eq_mul, star_mul',
        smul_eq_mul]

variable {W : G → ℂ} {n : ℕ}

/-- The value of a combination of loops. -/
noncomputable def ext (W : G → ℂ) : ℂ[G] →ₗ[ℂ] ℂ := (MonoidAlgebra.basis G ℂ).constr ℂ W

theorem ext_one (g : G) : ext W (single g 1) = W g := by
  have := (MonoidAlgebra.basis G ℂ).constr_basis ℂ W g
  rwa [basis_apply] at this

theorem ext_single (g : G) (z : ℂ) : ext W (single g z) = z * W g := by
  rw [← ext_one (W := W) g, ← smul_eq_mul, ← map_smul, smul_single, smul_eq_mul, mul_one]

variable (H : Base W)
include H

theorem Base.ext_cyc (a b : ℂ[G]) : ext W (a * b) = ext W (b * a) := by
  induction a using MonoidAlgebra.induction_linear with
  | zero => simp
  | add a a' ha ha' => simp only [add_mul, mul_add, map_add, ha, ha']
  | single g z =>
    induction b using MonoidAlgebra.induction_linear with
    | zero => simp
    | add b b' hb hb' => simp only [add_mul, mul_add, map_add, hb, hb']
    | single h y => rw [single_mul_single, single_mul_single, ext_single, ext_single, H.cyc, mul_comm z]

theorem Base.ext_pos (a : ℂ[G]) : 0 ≤ ext W (star a * a) := by
  have ha : a = ∑ g ∈ a.coeff.support, single g (a.coeff g) := by
    apply coeff_injective
    rw [MonoidAlgebra.coeff_sum]
    simp only [coeff_single]
    exact (Finsupp.sum_single a.coeff).symm
  have h := H.pos a.coeff.support fun g => a.coeff g
  convert h using 1
  conv_lhs => rw [ha]
  simp only [star_sum, star_single, Finset.sum_mul_sum, map_sum, single_mul_single, ext_single]

theorem Base.ext_herm (a : ℂ[G]) : ext W (star a) = star (ext W a) := by
  have p1 := (Complex.nonneg_iff.mp (H.ext_pos 1)).2
  have p2 := (Complex.nonneg_iff.mp (H.ext_pos a)).2
  have p3 := (Complex.nonneg_iff.mp (H.ext_pos (1 + a))).2
  have p4 := (Complex.nonneg_iff.mp (H.ext_pos (1 + Complex.I • a))).2
  simp only [star_add, star_one, star_smul, add_mul, mul_add, one_mul, mul_one, map_add,
    smul_mul_assoc, mul_smul_comm, map_smul, smul_eq_mul, Complex.star_def, Complex.conj_I,
    Complex.add_im, Complex.mul_im, Complex.mul_re, Complex.neg_re, Complex.neg_im, Complex.I_re,
    Complex.I_im] at p1 p2 p3 p4
  apply Complex.ext <;> simp only [Complex.star_def, Complex.conj_re, Complex.conj_im] <;> linarith

/-- A combination whose echo value is zero changes no comparison. -/
theorem Base.null {a : ℂ[G]} (ha : (ext W (star a * a)).re ≤ 0) (b : ℂ[G]) :
    ext W (b * a) = 0 := by
  have ha0 : ext W (star a * a) = 0 :=
    le_antisymm (Complex.nonpos_iff.mpr ⟨ha, (Complex.nonneg_iff.mp (H.ext_pos a)).2.symm⟩)
      (H.ext_pos a)
  set w := ext W (b * a) with hw
  have hw' : ext W (star a * star b) = star w := by rw [← star_mul, H.ext_herm]
  set B := (ext W (b * star b)).re
  have hB : 0 ≤ B := by
    have := (Complex.nonneg_iff.mp (H.ext_pos (star b))).1
    rwa [star_star] at this
  have key : ∀ s : ℝ, 0 ≤ -2 * s * Complex.normSq w + s ^ 2 * Complex.normSq w * B := by
    intro s
    have h := (Complex.nonneg_iff.mp (H.ext_pos (a + (-(s : ℂ) * w) • star b))).1
    have e : ext W (star (a + (-(s : ℂ) * w) • star b) * (a + (-(s : ℂ) * w) • star b))
        = -(s : ℂ) * w * star w + (-(s : ℂ) * star w) * w
          + (s : ℂ) ^ 2 * (w * star w) * ext W (b * star b) := by
      simp only [star_add, star_smul, star_star, add_mul, mul_add, smul_mul_assoc, mul_smul_comm,
        map_add, map_smul, smul_eq_mul, ha0, hw', ← hw, star_mul', star_neg, Complex.star_def,
        Complex.conj_ofReal]
      ring
    rw [e, Complex.star_def, mul_assoc, Complex.mul_conj, mul_assoc (-(s : ℂ)), mul_comm _ w,
      Complex.mul_conj] at h
    have e2 : (-(s : ℂ) * (Complex.normSq w : ℂ) + -(s : ℂ) * (Complex.normSq w : ℂ)
        + (s : ℂ) ^ 2 * (Complex.normSq w : ℂ) * ext W (b * star b)).re
        = -2 * s * Complex.normSq w + s ^ 2 * Complex.normSq w * B := by
      have : (-(s : ℂ) * (Complex.normSq w : ℂ) + -(s : ℂ) * (Complex.normSq w : ℂ)
        + (s : ℂ) ^ 2 * (Complex.normSq w : ℂ) * ext W (b * star b))
        = ((-2 * s * Complex.normSq w : ℝ) : ℂ)
          + ((s ^ 2 * Complex.normSq w : ℝ) : ℂ) * ext W (b * star b) := by push_cast; ring
      rw [this, Complex.add_re, Complex.ofReal_re, Complex.re_ofReal_mul]
    rwa [e2] at h
  have hN := Complex.normSq_nonneg w
  have h := key (1 / (B + 1))
  have hB1 : 0 < B + 1 := by linarith
  have e3 : -2 * (1 / (B + 1)) * Complex.normSq w + (1 / (B + 1)) ^ 2 * Complex.normSq w * B
      = -(Complex.normSq w * (B + 2)) / (B + 1) ^ 2 := by field_simp; ring
  rw [e3, le_div_iff₀ (by positivity), zero_mul] at h
  have : Complex.normSq w = 0 := by nlinarith
  exact Complex.normSq_eq_zero.mp this

/-- Two combinations are the same fact when no comparison tells them apart. -/
def Base.same : RingCon ℂ[G] where
  r a b := ∀ c, ext W (c * a) = ext W (c * b)
  iseqv := ⟨fun _ _ => rfl, fun h c => (h c).symm, fun h h' c => (h c).trans (h' c)⟩
  mul' := fun {a b c d} h h' e => by
    calc ext W (e * (a * c)) = ext W (e * a * d) := by rw [← mul_assoc, h' (e * a)]
      _ = ext W (d * e * a) := by rw [H.ext_cyc, mul_assoc]
      _ = ext W (d * (e * b)) := by rw [h (d * e), mul_assoc]
      _ = ext W (e * (b * d)) := by rw [H.ext_cyc, mul_assoc]
  add' := fun h h' c => by simp only [mul_add, map_add, h c, h' c]

theorem Base.same_star {a b : ℂ[G]} (h : H.same a b) : H.same (star a) (star b) := fun c => by
  have h' : ext W (star c * a) = ext W (star c * b) := h (star c)
  have e : ∀ a, ext W (c * star a) = star (ext W (star c * a)) := fun a => by
    rw [← H.ext_herm, star_mul, star_star, H.ext_cyc]
  rw [e, e, h']

/-- Facts: combinations of loops, up to what no comparison can tell apart. -/
abbrev Base.Fact := H.same.Quotient

noncomputable instance : StarRing H.Fact where
  star := Quotient.map star fun _ _ h => H.same_star h
  star_involutive := by rintro ⟨a⟩; exact congrArg (Quot.mk _) (star_star a)
  star_mul := by rintro ⟨a⟩ ⟨b⟩; exact congrArg (Quot.mk _) (star_mul a b)
  star_add := by rintro ⟨a⟩ ⟨b⟩; exact congrArg (Quot.mk _) (star_add a b)

instance : StarModule ℂ H.Fact where
  star_smul z := by rintro ⟨a⟩; exact congrArg (Quot.mk _) (star_smul z a)

/-- The value of a fact. -/
noncomputable def Base.value : H.Fact →ₗ[ℂ] ℂ where
  toFun := Quotient.lift (ext W) fun a b h => by simpa using h 1
  map_add' := by rintro ⟨a⟩ ⟨b⟩; exact map_add (ext W) a b
  map_smul' := by rintro z ⟨a⟩; exact map_smul (ext W) z a

omit H in
theorem Rules.account (H : Rules W n) : Account H.value n where
  cyc := by rintro ⟨a⟩ ⟨b⟩; exact H.ext_cyc a b
  herm := by rintro ⟨a⟩; exact H.ext_herm a
  pos := by
    rintro ⟨a⟩ h
    by_contra hc
    refine h (Quotient.sound (s := H.same.toSetoid) (b := (0 : ℂ[G])) fun c => ?_)
    rw [H.null (not_lt.mp hc) c, mul_zero, map_zero]
  whole := by
    refine ⟨1, fun _ => 1, fun _ => ⟨⟨star_one _, one_mul 1⟩, n, fun x => ?_⟩,
      fun i j h => absurd (Subsingleton.elim i j) h, by simp⟩
    simp only [one_mul, mul_one]
    choose y hy using fun i => Quotient.exists_rep (s := H.same.toSetoid) (x i)
    have e : x = fun i => ((y i : ℂ[G]) : H.Fact) := funext fun i => (hy i).symm
    rw [e, joined_comp (fun a : ℂ[G] => (a : H.Fact)) (fun _ _ => rfl)]
    change joined (ext W) (n + 1) y = 0
    have hz : joinedM (ext W) (n + 1) = 0 := by
      refine Module.Basis.ext_multilinear (fun _ => MonoidAlgebra.basis G ℂ) fun v => ?_
      simp only [basis_apply]
      change joined (ext W) (n + 1) (fun i => single (v i) 1) = 0
      rw [joined_comp (fun g : G => (single g 1 : ℂ[G]))
        (fun g h => by rw [single_mul_single, one_mul])]
      simp only [ext_one]
      exact H.bounded v
    exact congrArg (fun f => f y) hz
  one := by
    change ext W 1 = n
    rw [one_def, ext_one, H.one]

/-- A web of capacity-`n` quantum records: each loop acts as a matrix, and its echo as the conjugate
transpose. -/
structure QuantumWeb (G : Type*) [Monoid G] [StarMul G] (n : ℕ) where
  act : G →* Matrix (Fin n) (Fin n) ℂ
  echo : ∀ g, act (star g) = (act g).conjTranspose

omit H in
theorem quantum_of_account (H : Base W) (HA : Account H.value n) :
    ∃ Q : QuantumWeb G n, ∀ g, (Q.act g).trace = W g := by
  obtain ⟨ρ, h1, h2, -⟩ := HA.web
  let f : G →* H.Fact :=
    { toFun := fun g => ((single g 1 : ℂ[G]) : H.Fact)
      map_one' := rfl
      map_mul' := fun g h => by
        rw [← RingCon.coe_mul, single_mul_single, one_mul] }
  refine ⟨⟨(ρ : H.Fact →* Matrix (Fin n) (Fin n) ℂ).comp f, fun g => ?_⟩, fun g => ?_⟩
  · have : f (star g) = star (f g) := by
      change ((single (star g) 1 : ℂ[G]) : H.Fact) = ((star (single g 1 : ℂ[G]) : ℂ[G]) : H.Fact)
      rw [star_single, star_one]
    change ρ (f (star g)) = (ρ (f g)).conjTranspose
    rw [this, h1]
  · change (ρ (f g)).trace = W g
    rw [h2]; exact ext_one g

omit H in
/-- **Theorem 1, forward half.** Loop values that obey rules 1 to 3 are the traces of a web of
capacity-`n` quantum records. -/
theorem Rules.quantum (H : Rules W n) : ∃ Q : QuantumWeb G n, ∀ g, (Q.act g).trace = W g := by
  exact quantum_of_account H.toBase H.account

omit H in
/-- Two webs with the same loop values differ only by a change of frame. -/
theorem QuantumWeb.unique_of_account (P Q : QuantumWeb G n) (H : Base W) (HA : Account H.value n)
    (hP : ∀ g, (P.act g).trace = W g) (hQ : ∀ g, (Q.act g).trace = W g) :
    ∃ U : Matrix (Fin n) (Fin n) ℂ, U.conjTranspose * U = 1 ∧ U * U.conjTranspose = 1 ∧
      ∀ g, Q.act g = U.conjTranspose * P.act g * U := by
  obtain ⟨ρ, -, -, h3⟩ := HA.web
  have main : ∀ P : QuantumWeb G n, (∀ g, (P.act g).trace = W g) →
      ∃ U : Matrix (Fin n) (Fin n) ℂ, U.conjTranspose * U = 1 ∧
        ∀ g, U.conjTranspose * P.act g * U = ρ ((single g 1 : ℂ[G]) : H.Fact) := by
    intro P hP
    let L : ℂ[G] →ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ := MonoidAlgebra.lift ℂ _ G P.act
    have hLs : ∀ g z, L (single g z) = z • P.act g := fun g z => lift_single _ _ _
    have hLe : ∀ a, L (star a) = (L a).conjTranspose := fun a => by
      induction a using MonoidAlgebra.induction_linear with
      | zero => simp
      | add a b ha hb => simp only [star_add, map_add, ha, hb, Matrix.conjTranspose_add]
      | single g z => rw [star_single, hLs, hLs, P.echo, Matrix.conjTranspose_smul]
    have hLt : ∀ a, (L a).trace = ext W a := fun a => by
      induction a using MonoidAlgebra.induction_linear with
      | zero => simp
      | add a b ha hb => simp only [map_add, Matrix.trace_add, ha, hb]
      | single g z => rw [hLs, Matrix.trace_smul, hP, ext_single, smul_eq_mul]
    have hker : ∀ a b, H.same a b → L a = L b := fun a b h => by
      rw [← sub_eq_zero, ← map_sub, ← Matrix.trace_conjTranspose_mul_self_eq_zero_iff, ← hLe,
        ← map_mul, hLt, mul_sub, map_sub, sub_eq_zero]
      exact h _
    let π : H.Fact →ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ :=
      { toFun := Quotient.lift L hker
        map_one' := map_one L
        map_mul' := by rintro ⟨a⟩ ⟨b⟩; exact map_mul L a b
        map_zero' := map_zero L
        map_add' := by rintro ⟨a⟩ ⟨b⟩; exact map_add L a b
        commutes' := fun z => L.commutes z }
    obtain ⟨U, hU, hU2⟩ := h3 π (by rintro ⟨a⟩; exact hLe a) (by rintro ⟨a⟩; exact hLt a)
    refine ⟨U, hU, fun g => ?_⟩
    rw [← hU2]
    change _ = U.conjTranspose * L (single g 1) * U
    rw [hLs, one_smul]
  obtain ⟨U, hU, hUP⟩ := main P hP
  obtain ⟨V, hV, hVQ⟩ := main Q hQ
  have hU' := mul_eq_one_comm.mp hU
  have hV' := mul_eq_one_comm.mp hV
  refine ⟨U * V.conjTranspose, ?_, ?_, fun g => ?_⟩
  · rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, Matrix.mul_assoc,
      ← Matrix.mul_assoc _ U, hU, Matrix.one_mul, hV']
  · rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, Matrix.mul_assoc,
      ← Matrix.mul_assoc _ V, hV, Matrix.one_mul, hU']
  · calc Q.act g = V * (V.conjTranspose * Q.act g * V) * V.conjTranspose := by
          simp only [← Matrix.mul_assoc, hV', Matrix.one_mul]
          rw [Matrix.mul_assoc, hV', Matrix.mul_one]
      _ = V * (U.conjTranspose * P.act g * U) * V.conjTranspose := by rw [hVQ, hUP]
      _ = _ := by
          rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
          simp only [Matrix.mul_assoc]

omit H in
/-- **Theorem 1, uniqueness.** Two webs with the same loop values differ only by a change of private
frame. -/
theorem QuantumWeb.unique (P Q : QuantumWeb G n) (H : Rules W n)
    (hP : ∀ g, (P.act g).trace = W g) (hQ : ∀ g, (Q.act g).trace = W g) :
    ∃ U : Matrix (Fin n) (Fin n) ℂ, U.conjTranspose * U = 1 ∧ U * U.conjTranspose = 1 ∧
      ∀ g, Q.act g = U.conjTranspose * P.act g * U := by
  exact P.unique_of_account Q H.toBase H.account hP hQ

end Loops

/-! ## The converse, and what `joined` means -/

section Converse

open Matrix

/-- For matrices, `joined` is the signed sum over all permutations. The inner sum is the product,
over the cycles of `σ`, of the traces of the joined trips. So the recursion says what rule 3 says. -/
theorem joined_trace {n : ℕ} : ∀ (k : ℕ) (a : Fin k → Matrix (Fin n) (Fin n) ℂ),
    joined trace k a = ∑ σ : Equiv.Perm (Fin k), ((Equiv.Perm.sign σ : ℤ) : ℂ) *
      ∑ f : Fin k → Fin n, ∏ i, a i (f i) (f (σ i)) := by
  intro k
  induction k with
  | zero => intro a; simp [joined]
  | succ k ih =>
    intro a
    have fsum : ∀ F : (Fin (k + 1) → Fin n) → ℂ,
        ∑ f, F f = ∑ f : Fin k → Fin n, ∑ x, F (Fin.cons x f) := fun F => by
      rw [← (Fin.consEquiv fun _ => Fin n).sum_comp, Fintype.sum_prod_type, Finset.sum_comm]
      rfl
    rw [← Equiv.Perm.decomposeFin.symm.sum_comp, Fintype.sum_prod_type, Fin.sum_univ_succ]
    have first : ∑ e : Equiv.Perm (Fin k),
        ((Equiv.Perm.sign (Equiv.Perm.decomposeFin.symm (0, e)) : ℤ) : ℂ) *
          ∑ f : Fin (k + 1) → Fin n, ∏ i, a i (f i) (f (Equiv.Perm.decomposeFin.symm (0, e) i))
        = trace (a 0) * joined trace k (Fin.tail a) := by
      rw [ih, Finset.mul_sum]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [fsum, Equiv.Perm.decomposeFin.symm_sign, if_pos rfl, one_mul]
      simp only [Fin.prod_univ_succ, Equiv.Perm.decomposeFin_symm_apply_zero,
        Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_self, Equiv.refl_apply, Fin.cons_zero,
        Fin.cons_succ, ← Finset.sum_mul, ← Finset.mul_sum]
      simp only [trace, diag_apply, Fin.tail]
      ring
    have rest : ∑ q : Fin k, ∑ e : Equiv.Perm (Fin k),
        ((Equiv.Perm.sign (Equiv.Perm.decomposeFin.symm (q.succ, e)) : ℤ) : ℂ) *
          ∑ f : Fin (k + 1) → Fin n,
            ∏ i, a i (f i) (f (Equiv.Perm.decomposeFin.symm (q.succ, e) i))
        = -∑ j, joined trace k (Function.update (Fin.tail a) j (Fin.tail a j * a 0)) := by
      simp only [ih]
      rw [Finset.sum_comm, Finset.sum_comm (s := Finset.univ (α := Fin k)), ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [← Equiv.sum_comp e, ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [fsum, Equiv.Perm.decomposeFin.symm_sign, if_neg (Fin.succ_ne_zero _)]
      have : ∀ f : Fin k → Fin n,
          ∑ x, ∏ i, a i ((Fin.cons x f : Fin (k + 1) → Fin n) i)
            ((Fin.cons x f : Fin (k + 1) → Fin n)
              (Equiv.Perm.decomposeFin.symm ((e j).succ, e) i))
          = ∏ i, Function.update (Fin.tail a) j (Fin.tail a j * a 0) i (f i) (f (e i)) := by
        intro f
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
      simp only [this]
      push_cast
      ring
    rw [first, rest, joined]
    ring

/-- Rule 3 holds for every record of capacity `n`. -/
theorem joined_trace_zero {n : ℕ} (a : Fin (n + 1) → Matrix (Fin n) (Fin n) ℂ) :
    joined trace (n + 1) a = 0 := by
  rw [joined_trace]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun f _ => ?_
  obtain ⟨i, j, hij, hf⟩ := Fintype.exists_ne_map_eq_of_card_lt f (by simp)
  have h := Matrix.det_zero_of_row_eq (M := Matrix.of fun x y => a y (f y) (f x)) hij
    (by funext b; simp only [Matrix.of_apply, hf])
  rw [Matrix.det_apply'] at h
  simpa only [Matrix.of_apply] using h

open scoped ComplexOrder

/-- **Theorem 1, converse.** Every web of capacity-`n` quantum records obeys rules 1 to 3. -/
theorem QuantumWeb.rules {G : Type*} [Monoid G] [StarMul G] {n : ℕ} (Q : QuantumWeb G n) :
    Rules (fun g => (Q.act g).trace) n where
  cyc g h := by rw [map_mul, map_mul, Matrix.trace_mul_comm]
  pos s c := by
    have h := (Matrix.posSemidef_conjTranspose_mul_self (∑ g ∈ s, c g • Q.act g)).trace_nonneg
    convert h using 1
    simp only [Matrix.conjTranspose_sum, Matrix.conjTranspose_smul, Finset.sum_mul_sum,
      Matrix.trace_sum, Matrix.smul_mul, Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul, map_mul,
      Q.echo, mul_assoc]
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => mul_left_comm _ _ _
  bounded a := by
    rw [← joined_comp (fun g => Q.act g) (fun x y => map_mul _ x y)]
    exact joined_trace_zero _
  one := by rw [map_one, Matrix.trace_one, Fintype.card_fin]

/-- **Theorem 1.** Loop values obey rules 1 to 3 exactly when they are the traces of a web of
capacity-`n` quantum records. -/
theorem rules_iff_quantum {G : Type*} [Monoid G] [StarMul G] (W : G → ℂ) (n : ℕ) :
    Rules W n ↔ ∃ Q : QuantumWeb G n, ∀ g, (Q.act g).trace = W g := by
  refine ⟨fun H => H.quantum, ?_⟩
  rintro ⟨Q, hQ⟩
  have : W = fun g => (Q.act g).trace := funext fun g => (hQ g).symm
  rw [this]
  exact Q.rules

end Converse

end InsideKernel.Reconstruction
