import Mathlib

/-!
# Echo ranks and the subspace accessible from a cut

The columns at depth n are the port vectors and their first n images.
No unitarity is needed for stabilization. Unitarity is what permits one
to obtain their Gram matrix from time differences of coherent echoes.
-/
noncomputable section
namespace EchoReach
open Module Matrix
open scoped ComplexOrder

variable {E P : Type*} [AddCommGroup E] [Module ℂ E]
variable (T : Module.End ℂ E) (v : P → E)

def orbit (n : ℕ) : Set E :=
  {x | ∃ j : ℕ, j ≤ n ∧ ∃ a : P, (T ^ j) (v a) = x}

def reach (n : ℕ) := Submodule.span ℂ (orbit T v n)

theorem start : reach T v 0 = Submodule.span ℂ (Set.range v) := by
  have h : orbit T v 0 = Set.range v := by
    ext x
    simp [orbit, Set.mem_range]
  rw [reach, h]

/-- One layer adds precisely the images of vectors already accessible. -/
theorem step (n : ℕ) :
    reach T v (n+1) = reach T v n ⊔ (reach T v n).map T := by
  have h : orbit T v (n+1) = orbit T v n ∪ T '' orbit T v n := by
    ext x
    constructor
    · rintro ⟨j, hj, a, rfl⟩
      cases j with
      | zero => exact Or.inl ⟨0, Nat.zero_le _, a, rfl⟩
      | succ k =>
        exact Or.inr ⟨(T^k) (v a), ⟨k, by omega, a, rfl⟩, by
          rw [pow_succ']; rfl⟩
    · rintro (⟨j,hj,a,rfl⟩ | ⟨y,⟨j,hj,a,rfl⟩,rfl⟩)
      · exact ⟨j, by omega, a, rfl⟩
      · exact ⟨j+1, by omega, a, by rw [pow_succ']; rfl⟩
  rw [reach, h, Submodule.span_union, reach, Submodule.map_span]

theorem grows (n : ℕ) : reach T v n ≤ reach T v (n+1) := by
  rw [step]
  exact le_sup_left

theorem frozen {n : ℕ} (same : reach T v n = reach T v (n+1)) (k : ℕ) :
    reach T v (n+k) = reach T v n := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [← Nat.add_assoc, step, ih, ← step, ← same]

section Dimension
variable [FiniteDimensional ℂ E]

/-- Until the first equality, every step increases dimension by at least one. -/
theorem growth (n : ℕ) (hne : reach T v n ≠ reach T v (n+1)) :
    finrank ℂ (reach T v 0) + (n+1) ≤ finrank ℂ (reach T v (n+1)) := by
  induction n with
  | zero =>
    exact Submodule.finrank_lt_finrank_of_lt (lt_of_le_of_ne (grows T v 0) hne)
  | succ n ih =>
    have prev : reach T v n ≠ reach T v (n+1) := by
      intro eq
      apply hne
      exact eq.symm.trans (frozen T v eq 2).symm
    have lower := ih prev
    have upper := Submodule.finrank_lt_finrank_of_lt
      (lt_of_le_of_ne (grows T v (n+1)) hne)
    omega

/-- If the ambient dimension is d and the initial span has rank r,
the accessible subspace stabilizes by d-r, regardless of visibility. -/
theorem horizon (n : ℕ)
    (enough : finrank ℂ E ≤ finrank ℂ (reach T v 0) + n) :
    reach T v n = reach T v (n+1) := by
  by_contra hne
  have h := growth T v n hne
  have b := (reach T v (n+1)).finrank_le
  omega

/-- Dimension equality at consecutive depths suffices to stop early. -/
theorem plateau {n : ℕ} (same : finrank ℂ (reach T v n) = finrank ℂ (reach T v (n+1))) :
    ∀ k : ℕ, reach T v (n+k) = reach T v n :=
  frozen T v (Submodule.eq_of_le_of_finrank_eq (grows T v n) same)

end Dimension

section Matrices
variable {D : Type*} (L : Module.End ℂ (D → ℂ)) (B : P → D → ℂ)

def columns (n : ℕ) : Matrix D (Fin (n+1) × P) ℂ :=
  Matrix.of fun i ja => (L ^ ja.1.val) (B ja.2) i

theorem column_span (n : ℕ) :
    Submodule.span ℂ (Set.range (columns L B n).col) = reach L B n := by
  suffices h : Set.range (columns L B n).col = orbit L B n by rw [h, reach]
  ext x
  constructor
  · rintro ⟨⟨j,a⟩,rfl⟩
    exact ⟨j.val, by omega, a, rfl⟩
  · rintro ⟨j,hj,a,rfl⟩
    exact ⟨(⟨j,by omega⟩,a),rfl⟩

variable [Fintype D]

def gram (n : ℕ) := (columns L B n)ᴴ * columns L B n

variable [Finite P]

theorem echo_rank (n : ℕ) :
    (gram L B n).rank = finrank ℂ (reach L B n) := by
  rw [gram, Matrix.rank_conjTranspose_mul_self, ← column_span, Matrix.finrank_span_range_col]

theorem stop_from_echoes {n : ℕ} (flat : (gram L B n).rank = (gram L B (n+1)).rank) :
    ∀ k : ℕ, reach L B (n+k) = reach L B n := by
  rw [echo_rank, echo_rank] at flat
  exact plateau L B flat

theorem echo_horizon {n : ℕ}
    (enough : Fintype.card D ≤ (gram L B 0).rank + n) :
    (gram L B n).rank = (gram L B (n+1)).rank := by
  rw [echo_rank] at enough
  have h := horizon L B n (by simpa using enough)
  rw [echo_rank, echo_rank, h]

end Matrices

section Prediction
variable {D D' : Type*} [Fintype D] [Fintype D']

/-- Equal Gram matrices give a map carrying each column to its mate. Its
behaviour off the span is arbitrary and will not be used. -/
theorem match_columns {I : Type*} [Fintype I]
    {A : Matrix D I ℂ} {A' : Matrix D' I ℂ} (same : Aᴴ * A = A'ᴴ * A') :
    ∃ F : (D → ℂ) →ₗ[ℂ] (D' → ℂ), ∀ i, F (A.col i) = A'.col i := by
  classical
  have h : LinearMap.ker A.mulVecLin.rangeRestrict ≤ LinearMap.ker A'.mulVecLin := by
    rw [LinearMap.ker_rangeRestrict, ← Matrix.ker_mulVecLin_conjTranspose_mul_self A,
      same, Matrix.ker_mulVecLin_conjTranspose_mul_self]
  let f := A.mulVecLin.rangeRestrict.liftOfSurjective A.mulVecLin.surjective_rangeRestrict
    ⟨A'.mulVecLin, h⟩
  obtain ⟨F, hF⟩ := f.exists_extend
  have all (x : I → ℂ) : F (A.mulVecLin x) = A'.mulVecLin x := by
    change F.comp A.mulVecLin.range.subtype (A.mulVecLin.rangeRestrict x) = _
    rw [hF]
    exact LinearMap.equivOfSurjective_apply _ _
  refine ⟨F, ?_⟩
  intro i
  have k := all (Pi.single i 1)
  rw [Matrix.mulVecLin_apply, Matrix.mulVecLin_apply, Matrix.mulVec_single_one,
    Matrix.mulVec_single_one] at k
  exact k

variable {L : Module.End ℂ (D → ℂ)} {B : P → D → ℂ}
variable {R : Module.End ℂ (D' → ℂ)} {C : P → D' → ℂ}

def moment (L : Module.End ℂ (D → ℂ)) (B : P → D → ℂ) (j : ℕ) (a b : P) : ℂ :=
  star (B a) ⬝ᵥ ((L ^ j) (B b))

theorem gram_entry (n : ℕ) (j k : Fin (n+1)) (a b : P) :
    gram L B n (j,a) (k,b) =
    star ((L ^ j.val) (B a)) ⬝ᵥ ((L ^ k.val) (B b)) := by
  rfl

variable [Finite P]

/-- The finite Gram test determines every later coherent moment. This
version takes the Gram data as input and needs no assumption on the dynamics. -/
theorem all_later {n : ℕ} (flat : (gram L B n).rank = (gram L B (n+1)).rank)
    (same : gram L B (n+1) = gram R C (n+1)) :
    ∀ t a b, moment L B t a b = moment R C t a b := by
  let _ := Fintype.ofFinite P
  obtain ⟨F, hF⟩ := match_columns (A := columns L B (n+1))
    (A' := columns R C (n+1)) same
  have paired (j : ℕ) (hj : j ≤ n+1) (a : P) : F ((L^j) (B a)) = (R^j) (C a) :=
    hF (⟨j,by omega⟩,a)
  have incl (j : ℕ) (a : P) : (L^j) (B a) ∈ reach L B n := by
    rw [← stop_from_echoes L B flat j]
    exact Submodule.subset_span ⟨j, by omega, a, rfl⟩
  have commute : Set.EqOn (F.comp L) (R.comp F) (orbit L B n) := by
    rintro _ ⟨j, hj, a, rfl⟩
    rw [LinearMap.comp_apply, LinearMap.comp_apply, paired j (by omega)]
    have k := paired (j+1) (by omega) a
    rw [pow_succ', pow_succ' R] at k
    exact k
  have eq (t : ℕ) (a : P) : F ((L^t) (B a)) = (R^t) (C a) := by
    induction t with
    | zero => exact paired 0 (by omega) a
    | succ t ih =>
      have k := LinearMap.eqOn_span commute (incl t a)
      rw [LinearMap.comp_apply, LinearMap.comp_apply, ih] at k
      rw [pow_succ', pow_succ' R]
      exact k
  intro t a b
  let left := (dotProductBilin ℂ ℂ) (star (B a))
  let right := (dotProductBilin ℂ ℂ) (star (C a))
  have read : Set.EqOn left (right.comp F) (orbit L B n) := by
    rintro _ ⟨j,hj,d,rfl⟩
    rw [LinearMap.comp_apply, paired j (by omega)]
    have k := congrArg (fun G => G (0,a) (⟨j,by omega⟩,d)) same
    rw [gram_entry, gram_entry, Fin.val_zero, pow_zero, pow_zero] at k
    exact k
  have k := LinearMap.eqOn_span read (incl t b)
  rw [LinearMap.comp_apply, eq] at k
  exact k

omit [Finite P] in
/-- A lossless step makes the forward half of the Gram matrix Toeplitz. -/
theorem lag (lossless : ∀ x y, star (L x) ⬝ᵥ L y = star x ⬝ᵥ y)
    (j k : ℕ) (a b : P) :
    star ((L^j) (B a)) ⬝ᵥ ((L^(j+k)) (B b)) = moment L B k a b := by
  induction j with
  | zero => simp [moment]
  | succ j ih =>
    rw [Nat.succ_add, pow_succ', pow_succ' L (j+k)]
    exact (lossless _ _).trans ih

omit [Finite P] in
/-- Complex time differences determine the entire finite Gram matrix. -/
theorem gram_from_moments {n : ℕ}
    (hL : ∀ x y, star (L x) ⬝ᵥ L y = star x ⬝ᵥ y)
    (hR : ∀ x y, star (R x) ⬝ᵥ R y = star x ⬝ᵥ y)
    (agree : ∀ t ≤ n, ∀ a b, moment L B t a b = moment R C t a b) :
    gram L B n = gram R C n := by
  have forward (j k : ℕ) (hjk : j ≤ k) (hk : k ≤ n) (a b : P) :
      star ((L^j) (B a)) ⬝ᵥ ((L^k) (B b)) =
      star ((R^j) (C a)) ⬝ᵥ ((R^k) (C b)) := by
    obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hjk
    rw [lag hL, lag hR, agree t (by omega)]
  ext ⟨j,a⟩ ⟨k,b⟩
  rw [gram_entry, gram_entry]
  rcases le_total j.val k.val with h | h
  · exact forward _ _ h (by omega) _ _
  · exact (star_dotProduct _ _).trans
      ((congrArg star (forward _ _ h (by omega) b a)).trans (star_dotProduct _ _).symm)

/-- A measured rank plateau and the moments through its final column
determine every future coherent echo, even across different ambient sizes. -/
theorem finite_certificate {n : ℕ}
    (hL : ∀ x y, star (L x) ⬝ᵥ L y = star x ⬝ᵥ y)
    (hR : ∀ x y, star (R x) ⬝ᵥ R y = star x ⬝ᵥ y)
    (flat : (gram L B n).rank = (gram L B (n+1)).rank)
    (agree : ∀ t ≤ n+1, ∀ a b, moment L B t a b = moment R C t a b) :
    ∀ t a b, moment L B t a b = moment R C t a b :=
  all_later flat (gram_from_moments hL hR agree)

end Prediction

#print axioms start
#print axioms step
#print axioms grows
#print axioms frozen
#print axioms growth
#print axioms horizon
#print axioms plateau
#print axioms column_span
#print axioms echo_rank
#print axioms stop_from_echoes
#print axioms echo_horizon
#print axioms match_columns
#print axioms gram_entry
#print axioms all_later
#print axioms lag
#print axioms gram_from_moments
#print axioms finite_certificate
end EchoReach
