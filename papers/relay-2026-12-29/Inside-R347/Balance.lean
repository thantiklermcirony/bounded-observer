import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.RCLike.Basic
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Vec
import Mathlib.Tactic

/-!
# R347 · Persistence of rank plateaus for two commuting bistochastic families

On a finite complex space, L and R stand for the two actions on word vectors.
The abstract result uses orthogonal projections and commuting actions. The
matrix specialization constructs the projections and both actions. Its only
algebraic input on the alphabet is the pair of normalized sum identities
in Balanced. No inclusion of one span in the next is assumed. See word_growth,
word_plateau and word_deadline at the end of the file.
-/

namespace Balance347
noncomputable section
open Matrix
open scoped ComplexOrder

abbrev M (ι : Type*) := Matrix ι ι ℂ
variable {ι α β : Type*} [Fintype ι] [Fintype α] [Fintype β]

def send (L : α → M ι) (P : M ι) := ∑ a, L a * P * (L a)ᴴ
def gap (A P Q : M ι) := Q * A - A * P
def Projection (P : M ι) : Prop := Pᴴ = P ∧ P * P = P
def Into (L : α → M ι) (P Q : M ι) : Prop := ∀ a, Q * (L a * P) = L a * P
def Filled (L : α → M ι) (P Q : M ι) : Prop :=
  ∀ X : M ι, (∀ a, X * (L a * P) = L a * P) → X * Q = Q
def Balanced [DecidableEq ι] (L : α → M ι) : Prop :=
  (∑ a, L a * (L a)ᴴ) = 1 ∧ (∑ a, (L a)ᴴ * L a) = 1

variable {P Q T : M ι} {L : α → M ι} {R : β → M ι}

theorem projection_trace (hp : Projection P) : P.trace = (P.rank : ℂ) := by
  have hid : IsIdempotentElem P.mulVecLin := by
    change P.mulVecLin.comp P.mulVecLin = P.mulVecLin
    rw [← Matrix.mulVecLin_mul, hp.2]
  have hproj := (LinearMap.isProj_range_iff_isIdempotentElem P.mulVecLin).mpr hid
  rw [← Matrix.trace_mulVecLin_eq, hproj.trace, Matrix.finrank_range_mulVecLin]

theorem gap_square (hp : Projection P) (hq : Projection Q) (A : M ι)
    (hin : Q * (A * P) = A * P) :
    gap A P Q * (gap A P Q)ᴴ = Q * (A * Aᴴ) * Q - A * P * Aᴴ := by
  have adj : P * Aᴴ * Q = P * Aᴴ := by
    have e := congrArg Matrix.conjTranspose hin
    simpa only [conjTranspose_mul, hp.1, hq.1] using e
  have cross : Q * A * (P * Aᴴ) = A * P * Aᴴ := by
    rw [← Matrix.mul_assoc, Matrix.mul_assoc Q A P, hin]
  have cross2 : A * P * (Aᴴ * Q) = A * P * Aᴴ := by
    rw [Matrix.mul_assoc A P, ← Matrix.mul_assoc P, adj, ← Matrix.mul_assoc]
  have cross3 : A * P * (P * Aᴴ) = A * P * Aᴴ := by
    rw [← Matrix.mul_assoc, Matrix.mul_assoc A P P, hp.2]
  unfold gap
  rw [conjTranspose_sub, conjTranspose_mul, conjTranspose_mul, hq.1, hp.1,
    sub_mul, mul_sub, mul_sub, cross, cross2, cross3, sub_self, sub_zero]
  simp only [Matrix.mul_assoc]

variable [DecidableEq ι]

theorem trace_send (hl : Balanced L) (P : M ι) : (send L P).trace = P.trace := by
  rw [send, Matrix.trace_sum]
  calc
    _ = ∑ a, ((L a)ᴴ * L a * P).trace :=
      Finset.sum_congr rfl (fun _ _ => Matrix.trace_mul_cycle _ _ _)
    _ = _ := by rw [← Matrix.trace_sum, ← Finset.sum_mul, hl.2, one_mul]

theorem gap_sum (hl : Balanced L) (hp : Projection P) (hq : Projection Q)
    (hin : Into L P Q) :
    ∑ a, gap (L a) P Q * (gap (L a) P Q)ᴴ = Q - send L P := by
  calc
    _ = ∑ a, (Q * (L a * (L a)ᴴ) * Q - L a * P * (L a)ᴴ) :=
      Finset.sum_congr rfl (fun a _ => gap_square hp hq (L a) (hin a))
    _ = _ := by rw [Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.mul_sum,
                    hl.1, mul_one, hq.2, send]

theorem growth_identity (hl : Balanced L) (hp : Projection P) (hq : Projection Q)
    (hin : Into L P Q) :
    ∑ a, (gap (L a) P Q * (gap (L a) P Q)ᴴ).trace =
    (Q.rank : ℂ) - (P.rank : ℂ) := by
  rw [← Matrix.trace_sum, gap_sum hl hp hq hin, Matrix.trace_sub, trace_send hl,
    projection_trace hp, projection_trace hq]

theorem rank_grows (hl : Balanced L) (hp : Projection P) (hq : Projection Q)
    (hin : Into L P Q) : P.rank ≤ Q.rank := by
  have hn : (0 : ℂ) ≤ (Q.rank : ℂ) - (P.rank : ℂ) := by
    rw [← growth_identity hl hp hq hin]
    exact Finset.sum_nonneg fun _ _ => (Matrix.posSemidef_self_mul_conjTranspose _).trace_nonneg
  exact_mod_cast sub_nonneg.mp hn

theorem intertwine (hl : Balanced L) (hp : Projection P) (hq : Projection Q)
    (hin : Into L P Q) (heq : P.rank = Q.rank) (a : α) : Q * L a = L a * P := by
  have h := growth_identity hl hp hq hin
  rw [heq, sub_self] at h
  have hn : ∀ i ∈ Finset.univ, (0 : ℂ) ≤
      (gap (L i) P Q * (gap (L i) P Q)ᴴ).trace :=
    fun _ _ => (Matrix.posSemidef_self_mul_conjTranspose _).trace_nonneg
  have hz := (Finset.sum_eq_zero_iff_of_nonneg hn).mp h a (Finset.mem_univ a)
  exact sub_eq_zero.mp (Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp hz)

theorem push (hl : Balanced L) (hp : Projection P) (hq : Projection Q)
    (hin : Into L P Q) (heq : P.rank = Q.rank) : send L P = Q := by
  calc
    _ = ∑ a, Q * (L a * (L a)ᴴ) := by
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [← intertwine hl hp hq hin heq a, Matrix.mul_assoc]
    _ = _ := by rw [← Finset.mul_sum, hl.1, mul_one]

omit [DecidableEq ι] in
theorem transfer (A : M ι) (h : Q * A = A * P)
    (hc : ∀ b, A * R b = R b * A) (hd : ∀ b, A * (R b)ᴴ = (R b)ᴴ * A) :
    send R Q * A = A * send R P := by
  rw [send, send, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [Matrix.mul_assoc (R b * Q), ← hd, ← Matrix.mul_assoc, Matrix.mul_assoc (R b) Q,
    h, ← Matrix.mul_assoc, ← hc]
  simp only [Matrix.mul_assoc]

theorem persist (hl : Balanced L) (hr : Balanced R)
    (hc : ∀ a b, L a * R b = R b * L a) (hd : ∀ a b, L a * (R b)ᴴ = (R b)ᴴ * L a)
    (hp : Projection P) (hq : Projection Q) (ht : Projection T)
    (il : Into L P Q) (ir : Into R P Q) (jt : Into R Q T) (fill : Filled L Q T)
    (heq : P.rank = Q.rank) : Q.rank = T.rank := by
  have hf : send R Q * T = T := by
    refine fill _ fun a => ?_
    have hh := transfer (L a) (intertwine hl hp hq il heq a) (hc a) (hd a)
    rw [← Matrix.mul_assoc, hh, push hr hp hq ir heq, Matrix.mul_assoc, hq.2]
  have hj : T * send R Q = send R Q := by
    rw [send, Finset.mul_sum]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [← Matrix.mul_assoc, jt b]
  have eqt : Q.trace = T.trace := calc
    _ = (send R Q).trace := (trace_send hr Q).symm
    _ = (T * send R Q).trace := by rw [hj]
    _ = (send R Q * T).trace := Matrix.trace_mul_comm _ _
    _ = _ := by rw [hf]
  rw [projection_trace hq, projection_trace ht] at eqt
  exact_mod_cast eqt

/-- The next space is precisely the span of all left images of this space. -/
def SpanStep (L : α → M ι) (P Q : M ι) : Prop :=
  LinearMap.range Q.mulVecLin =
    Submodule.span ℂ {v | ∃ a : α, ∃ x : ι → ℂ, (L a * P) *ᵥ x = v}

omit [DecidableEq ι] [Fintype α] in
theorem span_into (hq : Projection Q) (h : SpanStep L P Q) : Into L P Q := by
  intro a
  apply Matrix.mulVec_injective
  funext x
  have hm : (L a * P) *ᵥ x ∈ LinearMap.range Q.mulVecLin := by
    rw [h]
    exact Submodule.subset_span ⟨a, x, rfl⟩
  obtain ⟨y, hy⟩ := hm
  change Q *ᵥ y = (L a * P) *ᵥ x at hy
  rw [← mulVec_mulVec, ← hy, mulVec_mulVec, hq.2]

omit [DecidableEq ι] [Fintype α] in
theorem span_filled (h : SpanStep L P Q) : Filled L P Q := by
  intro X hx
  apply Matrix.mulVec_injective
  funext y
  rw [← Matrix.mulVec_mulVec]
  have hy : Q *ᵥ y ∈ LinearMap.range Q.mulVecLin := ⟨y, rfl⟩
  rw [h] at hy
  generalize Q *ᵥ y = z at hy ⊢
  induction hy using Submodule.span_induction with
  | mem v hv =>
    obtain ⟨a, x, rfl⟩ := hv
    rw [Matrix.mulVec_mulVec, hx a]
  | zero => rw [Matrix.mulVec_zero]
  | add v w _ _ ih jh => rw [Matrix.mulVec_add, ih, jh]
  | smul c v _ ih => rw [Matrix.mulVec_smul, ih]

variable {proj : ℕ → M ι}
variable (hl : Balanced L) (hr : Balanced R)
    (hc : ∀ a b, L a * R b = R b * L a) (hd : ∀ a b, L a * (R b)ᴴ = (R b)ᴴ * L a)
    (hp : ∀ n, Projection (proj n)) (hs : ∀ n, SpanStep L (proj n) (proj (n+1)))
    (hi : ∀ n, Into R (proj n) (proj (n+1)))


/- The right images need to lie in the next span only at the first step.
For multiplication on matrix space both actions agree on the identity. -/
omit [Fintype α] [Fintype β] in
theorem right_steps (hc' : ∀ a b, L a * R b = R b * L a)
    (hp' : ∀ n, Projection (proj n)) (hs' : ∀ n, SpanStep L (proj n) (proj (n+1)))
    (start : Into R (proj 0) (proj 1)) (n : ℕ) :
    Into R (proj n) (proj (n+1)) := by
  induction n with
  | zero => exact start
  | succ n ih =>
    intro b
    have h : (proj (n+2) * R b - R b + 1) * proj (n+1) = proj (n+1) := by
      apply span_filled (hs' n)
      intro a
      have eq : proj (n+2) * (R b * (L a * proj n)) = R b * (L a * proj n) := by
        rw [← Matrix.mul_assoc (R b), ← hc', Matrix.mul_assoc (L a)]
        calc
          _ = proj (n+2) * (L a * (proj (n+1) * (R b * proj n))) := by rw [ih b]
          _ = _ := by
            rw [← Matrix.mul_assoc (L a), ← Matrix.mul_assoc, span_into (hp' _) (hs' (n+1)) a,
              Matrix.mul_assoc, ih b]
      rw [add_mul, sub_mul, Matrix.mul_assoc (proj (n+2)), eq, sub_self, zero_add, one_mul]
    rw [add_mul, sub_mul, Matrix.mul_assoc (proj (n+2)), one_mul, add_eq_right, sub_eq_zero] at h
    exact h

include hl hr hc hd hp hs hi

theorem plateau {n : ℕ} (he : (proj n).rank = (proj (n+1)).rank) (k : ℕ) :
    (proj (n+k)).rank = (proj n).rank := by
  have h : ∀ j, (proj (n+j)).rank = (proj (n+j+1)).rank := by
    intro j
    induction j with
    | zero => exact he
    | succ j ih =>
      exact persist hl hr hc hd (hp _) (hp _) (hp _) (span_into (hp _) (hs _))
        (hi _) (hi _) (span_filled (hs _)) ih
  induction k with
  | zero => rfl
  | succ k ih => exact (h k).symm.trans ih

/-- With rank at least one initially, all ranks from ambient dimension
minus one onwards are equal. The projectors may still rotate. -/
theorem deadline (h0 : 0 < (proj 0).rank) (k : ℕ) :
    (proj (Fintype.card ι - 1 + k)).rank = (proj (Fintype.card ι - 1)).rank := by
  apply plateau hl hr hc hd hp hs hi
  let m := Fintype.card ι - 1
  have mono : ∀ n, (proj n).rank ≤ (proj (n+1)).rank :=
    fun n => rank_grows hl (hp n) (hp (n+1)) (span_into (hp _) (hs n))
  by_cases e : ∃ n ≤ m, (proj n).rank = (proj (n+1)).rank
  · obtain ⟨n, hn, he⟩ := e
    have h := plateau hl hr hc hd hp hs hi he
    change (proj m).rank = (proj (m+1)).rank
    calc
      _ = (proj n).rank := by simpa only [Nat.add_sub_of_le hn] using h (m-n)
      _ = _ := by
        have ht : n ≤ m+1 := by omega
        simpa only [Nat.add_sub_of_le ht] using (h (m+1-n)).symm
  · exfalso
    have gt : ∀ i ≤ m+1, i+1 ≤ (proj i).rank := by
      intro i
      induction i with
      | zero => exact fun _ => h0
      | succ i ih =>
        intro hle
        have hh := ih (by omega)
        have hne : (proj i).rank ≠ (proj (i+1)).rank := fun w => e ⟨i, by omega, w⟩
        have hle' := mono i
        omega
    have g := gt (m+1) le_rfl
    have b := (proj (m+1)).rank_le_card_width
    omega

omit hi in
theorem first_step_deadline (start : Into R (proj 0) (proj 1))
    (h0 : 0 < (proj 0).rank) (k : ℕ) :
    (proj (Fintype.card ι - 1 + k)).rank = (proj (Fintype.card ι - 1)).rank :=
  deadline hl hr hc hd hp hs (right_steps hc hp hs start) h0 k

omit hl hr hc hd hp hs hi
open scoped Kronecker

/- Specialization to matrices on the actual hidden space. -/
def left (A : M ι) : M (ι × ι) := (1 : M ι) ⊗ₖ A
def right (A : M ι) : M (ι × ι) := Aᵀ ⊗ₖ (1 : M ι)

omit [Fintype ι] in
theorem left_sum (F : α → M ι) : (∑ a, left (F a)) = left (∑ a, F a) := by
  ext i j
  simp only [Matrix.sum_apply, left, Matrix.kroneckerMap_apply, Finset.mul_sum]

omit [Fintype ι] in
theorem right_sum (F : α → M ι) : (∑ a, right (F a)) = right (∑ a, F a) := by
  ext i j
  simp only [Matrix.sum_apply, right, Matrix.kroneckerMap_apply, Matrix.transpose_apply,
    Finset.sum_mul]

theorem balanced_left (h : Balanced L) : Balanced (fun a => left (L a)) := by
  constructor
  · calc
      _ = ∑ a, left (L a * (L a)ᴴ) := by
        simp only [left, conjTranspose_kronecker, conjTranspose_one,
          ← mul_kronecker_mul, one_mul]
      _ = _ := by rw [left_sum, h.1, left, one_kronecker_one]
  · calc
      _ = ∑ a, left ((L a)ᴴ * L a) := by
        simp only [left, conjTranspose_kronecker, conjTranspose_one,
          ← mul_kronecker_mul, one_mul]
      _ = _ := by rw [left_sum, h.2, left, one_kronecker_one]

theorem balanced_right (h : Balanced L) : Balanced (fun a => right (L a)) := by
  constructor
  · calc
      _ = ∑ a, right ((L a)ᴴ * L a) := by
        simp only [right, conjTranspose_kronecker, conjTranspose_one, transpose_mul,
          ← mul_kronecker_mul, one_mul, conjTranspose_transpose_eq_transpose_conjTranspose]
      _ = _ := by rw [right_sum, h.2, right, transpose_one, one_kronecker_one]
  · calc
      _ = ∑ a, right (L a * (L a)ᴴ) := by
        simp only [right, conjTranspose_kronecker, conjTranspose_one, transpose_mul,
          ← mul_kronecker_mul, one_mul, conjTranspose_transpose_eq_transpose_conjTranspose]
      _ = _ := by rw [right_sum, h.1, right, transpose_one, one_kronecker_one]

omit [Fintype α] in
theorem start_on_identity {p q : M (ι × ι)} (hq : Projection q)
    (hs' : SpanStep (fun a => left (L a)) p q)
    (hseed : LinearMap.range p.mulVecLin = Submodule.span ℂ {vec (1 : M ι)}) :
    Into (fun a => right (L a)) p q := by
  intro a
  have e : right (L a) * p = left (L a) * p := by
    apply Matrix.mulVec_injective
    funext x
    rw [← mulVec_mulVec, ← mulVec_mulVec]
    have hx : p *ᵥ x ∈ LinearMap.range p.mulVecLin := ⟨x, rfl⟩
    rw [hseed] at hx
    obtain ⟨c, hc'⟩ := Submodule.mem_span_singleton.mp hx
    rw [← hc', mulVec_smul, mulVec_smul, right, left, kronecker_mulVec_vec,
      kronecker_mulVec_vec, transpose_one, transpose_transpose, one_mul, one_mul,
      mul_one, mul_one]
  rw [e]
  exact span_into hq hs' a

theorem matrix_deadline (h : Balanced L) (p : ℕ → M (ι × ι))
    (hp' : ∀ n, Projection (p n))
    (hs' : ∀ n, SpanStep (fun a => left (L a)) (p n) (p (n+1)))
    (hseed : LinearMap.range (p 0).mulVecLin = Submodule.span ℂ {vec (1 : M ι)})
    (h0 : 0 < (p 0).rank) (k : ℕ) :
    (p (Fintype.card ι ^ 2 - 1 + k)).rank = (p (Fintype.card ι ^ 2 - 1)).rank := by
  rw [sq, ← Fintype.card_prod]
  refine first_step_deadline (balanced_left h) (balanced_right h) ?_ ?_ hp' hs'
    (start_on_identity (hp' _) (hs' 0) hseed) h0 k
  · intro a b
    simp only [left, right, ← mul_kronecker_mul, one_mul, mul_one]
  · intro a b
    simp only [left, right, conjTranspose_kronecker, conjTranspose_one,
      ← mul_kronecker_mul, one_mul, mul_one]

/- Construct the projections, so the word theorem needs no projector hypothesis. -/
omit [DecidableEq ι] in
theorem any_projection (S : Submodule ℂ (ι → ℂ)) :
    ∃ p : M ι, Projection p ∧ LinearMap.range p.mulVecLin = S := by
  let n := Module.finrank ℂ S
  let b := Module.finBasis ℂ S
  let C : Matrix ι (Fin n) ℂ := Matrix.of fun i j => (b j : ι → ℂ) i
  have hC : LinearMap.range C.mulVecLin = S := by
    rw [Matrix.range_mulVecLin]
    apply (Submodule.span_range_subtype_eq_top_iff S (s := C.col)
      (fun j => (b j).property)).mp
    exact b.span_eq
  have hi' : IsUnit (Cᴴ * C).det := by
    rw [← Matrix.isUnit_iff_isUnit_det, ← Matrix.mulVec_surjective_iff_isUnit,
      Matrix.mulVec_surjective_iff_rank_eq_card, Matrix.rank_conjTranspose_mul_self,
      ← Matrix.finrank_range_mulVecLin, hC, Fintype.card_fin]
  let p := C * (Cᴴ * C)⁻¹ * Cᴴ
  have hpC : p * C = C := by
    unfold p
    rw [Matrix.mul_assoc, Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hi', Matrix.mul_one]
  refine ⟨p, ⟨?_, ?_⟩, ?_⟩
  · unfold p
    rw [conjTranspose_mul, conjTranspose_mul, conjTranspose_nonsing_inv, conjTranspose_mul,
      conjTranspose_conjTranspose, Matrix.mul_assoc]
  · change p * (C * (Cᴴ * C)⁻¹ * Cᴴ) = _
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, hpC]
  · rw [← hC]
    apply le_antisymm
    · rintro _ ⟨x, rfl⟩
      exact ⟨(Cᴴ * C)⁻¹ *ᵥ (Cᴴ *ᵥ x), by
        change C *ᵥ ((Cᴴ * C)⁻¹ *ᵥ (Cᴴ *ᵥ x)) = p *ᵥ x
        rw [mulVec_mulVec, mulVec_mulVec]⟩
    · rintro _ ⟨x, rfl⟩
      exact ⟨C *ᵥ x, by
        change p *ᵥ (C *ᵥ x) = C *ᵥ x
        rw [mulVec_mulVec, hpC]⟩

def products (A : α → M ι) (n : ℕ) : Submodule ℂ ((ι × ι) → ℂ) :=
  Submodule.span ℂ {v | ∃ w : List α, w.length = n ∧ vec (w.map A).prod = v}

omit [Fintype α] in
theorem products_step (A : α → M ι) (n : ℕ) {p q : M (ι × ι)}
    (h : LinearMap.range p.mulVecLin = products A n)
    (h' : LinearMap.range q.mulVecLin = products A (n+1)) :
    SpanStep (fun a => left (A a)) p q := by
  unfold SpanStep
  rw [h']
  apply le_antisymm
  · apply Submodule.span_le.mpr
    rintro _ ⟨w, hw, rfl⟩
    cases w with
    | nil => simp at hw
    | cons a w =>
      have hn : w.length = n := Nat.succ.inj hw
      have hm : vec (w.map A).prod ∈ LinearMap.range p.mulVecLin := by
        rw [h]
        exact Submodule.subset_span ⟨w, hn, rfl⟩
      obtain ⟨x, hx⟩ := hm
      change p *ᵥ x = _ at hx
      refine Submodule.subset_span ⟨a, x, ?_⟩
      rw [← mulVec_mulVec, hx, List.map_cons, List.prod_cons, vec_mul_eq_mulVec]
      rfl
  · apply Submodule.span_le.mpr
    rintro _ ⟨a, x, rfl⟩
    have hm : p *ᵥ x ∈ LinearMap.range p.mulVecLin := ⟨x, rfl⟩
    rw [h] at hm
    have le : products A n ≤ (products A (n+1)).comap (left (A a)).mulVecLin := by
      apply Submodule.span_le.mpr
      rintro _ ⟨w, hw, rfl⟩
      apply Submodule.subset_span
      refine ⟨a :: w, by simp [hw], ?_⟩
      rw [List.map_cons, List.prod_cons, vec_mul_eq_mulVec]
      rfl
    rw [← Matrix.mulVec_mulVec]
    exact le hm

theorem word_deadline [Nonempty ι] (h : Balanced L) (k : ℕ) :
    Module.finrank ℂ (products L (Fintype.card ι ^ 2 - 1 + k)) =
    Module.finrank ℂ (products L (Fintype.card ι ^ 2 - 1)) := by
  choose p hp' hr' using fun n => any_projection (products L n)
  have seed : LinearMap.range (p 0).mulVecLin = Submodule.span ℂ {vec (1 : M ι)} := by
    rw [hr', products]
    congr 1
    ext x
    simp [eq_comm]
  have h0 : 0 < (p 0).rank := by
    have hn : vec (1 : M ι) ≠ 0 := fun he => one_ne_zero (vec_eq_zero_iff.mp he)
    rw [← Matrix.finrank_range_mulVecLin, seed, finrank_span_singleton hn]
    exact Nat.zero_lt_one
  have e := matrix_deadline h p hp' (fun n => products_step L n (hr' n) (hr' (n+1))) seed h0 k
  rwa [← Matrix.finrank_range_mulVecLin, ← Matrix.finrank_range_mulVecLin, hr', hr'] at e


theorem word_growth (h : Balanced L) (n : ℕ) :
    Module.finrank ℂ (products L n) ≤ Module.finrank ℂ (products L (n+1)) := by
  obtain ⟨p, hp', hr'⟩ := any_projection (products L n)
  obtain ⟨q, hq', hs'⟩ := any_projection (products L (n+1))
  have e := rank_grows (balanced_left h) hp' hq' (span_into hq' (products_step L n hr' hs'))
  rwa [← Matrix.finrank_range_mulVecLin, ← Matrix.finrank_range_mulVecLin, hr', hs'] at e

theorem word_plateau (h : Balanced L) (n : ℕ)
    (he : Module.finrank ℂ (products L n) = Module.finrank ℂ (products L (n+1))) (k : ℕ) :
    Module.finrank ℂ (products L (n+k)) = Module.finrank ℂ (products L n) := by
  choose p hp' hr' using fun j => any_projection (products L j)
  have seed : LinearMap.range (p 0).mulVecLin = Submodule.span ℂ {vec (1 : M ι)} := by
    rw [hr', products]
    congr 1
    ext x
    simp [eq_comm]
  have hs' := fun j => products_step L j (hr' j) (hr' (j+1))
  have hc' : ∀ a b, left (L a) * right (L b) = right (L b) * left (L a) := by
    intro a b
    simp only [left, right, ← mul_kronecker_mul, one_mul, mul_one]
  have hd' : ∀ a b, left (L a) * (right (L b))ᴴ = (right (L b))ᴴ * left (L a) := by
    intro a b
    simp only [left, right, conjTranspose_kronecker, conjTranspose_one,
      ← mul_kronecker_mul, one_mul, mul_one]
  have hi' := right_steps (L := fun a => left (L a)) (R := fun b => right (L b)) hc' hp' hs'
    (start_on_identity (hp' _) (hs' 0) seed)
  have eq : (p n).rank = (p (n+1)).rank := by
    rwa [← Matrix.finrank_range_mulVecLin, ← Matrix.finrank_range_mulVecLin, hr', hr']
  have e := plateau (balanced_left h) (balanced_right h) hc' hd' hp' hs' hi' eq k
  rwa [← Matrix.finrank_range_mulVecLin, ← Matrix.finrank_range_mulVecLin, hr', hr'] at e

end
end Balance347

#print axioms Balance347.projection_trace
#print axioms Balance347.gap_square
#print axioms Balance347.trace_send
#print axioms Balance347.gap_sum
#print axioms Balance347.growth_identity
#print axioms Balance347.rank_grows
#print axioms Balance347.intertwine
#print axioms Balance347.push
#print axioms Balance347.transfer
#print axioms Balance347.persist
#print axioms Balance347.span_into
#print axioms Balance347.span_filled
#print axioms Balance347.right_steps
#print axioms Balance347.plateau
#print axioms Balance347.deadline
#print axioms Balance347.first_step_deadline
#print axioms Balance347.left_sum
#print axioms Balance347.right_sum
#print axioms Balance347.balanced_left
#print axioms Balance347.balanced_right
#print axioms Balance347.start_on_identity
#print axioms Balance347.matrix_deadline
#print axioms Balance347.any_projection
#print axioms Balance347.products_step
#print axioms Balance347.word_deadline
#print axioms Balance347.word_growth
#print axioms Balance347.word_plateau
