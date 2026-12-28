import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Finsupp.LinearCombination

/-!
The exact Gram stopping rule for one fixed linear evolution.
Indices start at zero. The last observed column includes its diagonal.
A gauge has already been chosen for complex returns. No bound on the
ambient dimensions or hypothesis of surjectivity is used.
-/

namespace Span349
noncomputable section

section Algebra

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E]
  (T : E →ₗ[K] E) (x : E) {n : ℕ}

def orbit : ℕ → E
  | 0 => x
  | k+1 => T (orbit k)

def prior (m : ℕ) : Submodule K E :=
  Submodule.span K (Set.range fun i : Fin m => orbit T x i)

/-- Any dependence suffices, including the first one. -/
theorem all_iterates (dep : orbit T x n ∈ prior T x n) (k : ℕ) :
    orbit T x k ∈ prior T x n := by
  have early (i : ℕ) (hi : i < n) : orbit T x i ∈ prior T x n :=
    Submodule.subset_span (Set.mem_range.mpr ⟨⟨i,hi⟩,rfl⟩)
  have inv : prior T x n ≤ (prior T x n).comap T := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i,rfl⟩
    change orbit T x (i.val+1) ∈ prior T x n
    rcases lt_or_eq_of_le (Nat.succ_le_of_lt i.isLt) with h|h
    · exact early _ h
    · rwa [show i.val+1 = n from h]
  induction k with
  | zero =>
    rcases Nat.eq_zero_or_pos n with h|h
    · subst n
      exact dep
    · exact early 0 h
  | succ k ih => exact inv ih

/-- Every exact dependence propagates with the same coefficients. -/
theorem shifted {c : Fin n → K}
    (dep : orbit T x n = ∑ j : Fin n, c j • orbit T x j) (k : ℕ) :
    orbit T x (k+n) = ∑ j : Fin n, c j • orbit T x (k+j.val) := by
  induction k with
  | zero => simpa only [zero_add] using dep
  | succ k ih =>
    rw [Nat.succ_add, orbit, ih, map_sum]
    exact Finset.sum_congr rfl fun j _ => by rw [map_smul, Nat.succ_add, orbit]

end Algebra

section Gram

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F]
  (T : E →ₗ[ℂ] E) (x : E) (U : F →ₗ[ℂ] F) (y : F) {n : ℕ}

def gram (i j : ℕ) : ℂ := inner ℂ (orbit T x i) (orbit T x j)

/-- Test a vector relation using only the observed Gram block.
The last row prevents accepting a projection with nonzero residual. -/
theorem column_iff (c : Fin n → ℂ) :
    (∀ i ≤ n, gram T x i n = ∑ j : Fin n, c j * gram T x i j) ↔
    orbit T x n = ∑ j : Fin n, c j • orbit T x j := by
  let b := ∑ j : Fin n, c j • orbit T x j
  constructor
  · intro h
    have hz (i : ℕ) (hi : i ≤ n) : inner ℂ (orbit T x i) (orbit T x n - b) = 0 := by
      rw [inner_sub_right]
      apply sub_eq_zero.mpr
      simpa only [gram, b, inner_sum, inner_smul_right] using h i hi
    change orbit T x n = b
    apply sub_eq_zero.mp
    apply (inner_self_eq_zero (𝕜 := ℂ)).mp
    have hb : inner ℂ b (orbit T x n - b) = 0 := by
      change inner ℂ (∑ j : Fin n, c j • orbit T x j) (orbit T x n - b) = 0
      rw [sum_inner]
      exact Finset.sum_eq_zero fun j _ => by rw [inner_smul_left, hz j j.isLt.le, mul_zero]
    rw [inner_sub_left, hz n le_rfl, hb, sub_zero]
  · intro h i _
    unfold gram
    rw [h, inner_sum]
    exact Finset.sum_congr rfl fun j _ => inner_smul_right _ _ _

/-- The observed return sequence obeys the same linear recurrence. -/
theorem extrapolate {c : Fin n → ℂ}
    (col : ∀ i ≤ n, gram T x i n = ∑ j : Fin n, c j * gram T x i j)
    (i k : ℕ) : gram T x i (k+n) = ∑ j : Fin n, c j * gram T x i (k+j.val) := by
  unfold gram
  rw [shifted T x ((column_iff T x c).mp col) k, inner_sum]
  exact Finset.sum_congr rfl fun j _ => inner_smul_right _ _ _

/-- Matching first entries propagate down a common recurrence. -/
theorem rows {c : Fin n → ℂ}
    (colT : ∀ i ≤ n, gram T x i n = ∑ j : Fin n, c j * gram T x i j)
    (colU : ∀ i ≤ n, gram U y i n = ∑ j : Fin n, c j * gram U y i j)
    {i : ℕ} (ini : ∀ j < n, gram T x i j = gram U y i j) (j : ℕ) :
    gram T x i j = gram U y i j := by
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    by_cases hj : j < n
    · exact ini j hj
    obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le' (Nat.le_of_not_lt hj)
    rw [extrapolate T x colT, extrapolate U y colU]
    exact Finset.sum_congr rfl fun l _ => congrArg (c l * ·) (ih _ (Nat.add_lt_add_left l.isLt k))

theorem flip {i j : ℕ} (h : gram T x i j = gram U y i j) :
    gram T x j i = gram U y j i := by
  simpa only [gram, inner_conj_symm] using congrArg (starRingEnd ℂ) h

/-- Identical finite Grams and a dependence in just one model force
the same infinite Gram. The two models need not have the same dimension. -/
theorem predictive (dep : orbit T x n ∈ prior T x n)
    (hg : ∀ i ≤ n, ∀ j ≤ n, gram T x i j = gram U y i j) (i j : ℕ) :
    gram T x i j = gram U y i j := by
  obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun ℂ).mp dep
  have colT := (column_iff T x c).mpr hc.symm
  have colU (a : ℕ) (ha : a ≤ n) : gram U y a n = ∑ b : Fin n, c b * gram U y a b := by
    rw [← hg a ha n le_rfl, colT a ha]
    exact Finset.sum_congr rfl fun b _ => congrArg (c b * ·) (hg a ha b b.isLt.le)
  apply rows T x U y colT colU _ j
  intro l hl
  apply flip
  exact rows T x U y colT colU (fun m hm => hg l hl.le m hm.le) i

/-- For isometric steps only the first row of the finite Gram is needed. -/
theorem moments
    (isoT : ∀ a b, inner ℂ (T a) (T b) = inner ℂ a b)
    (isoU : ∀ a b, inner ℂ (U a) (U b) = inner ℂ a b)
    (dep : orbit T x n ∈ prior T x n)
    (first : ∀ j ≤ n, gram T x 0 j = gram U y 0 j) (i j : ℕ) :
    gram T x i j = gram U y i j := by
  apply predictive T x U y dep _ i j
  intro a
  induction a with
  | zero => exact fun _ => first
  | succ a ih =>
    intro ha b hb
    cases b with
    | zero => exact flip T x U y (first _ ha)
    | succ b =>
      unfold gram
      rw [orbit, orbit, orbit, orbit, isoT, isoU]
      exact ih (Nat.le_of_succ_le ha) b (Nat.le_of_succ_le hb)

end Gram

end
end Span349

#print axioms Span349.all_iterates
#print axioms Span349.shifted
#print axioms Span349.column_iff
#print axioms Span349.extrapolate
#print axioms Span349.rows
#print axioms Span349.flip
#print axioms Span349.predictive
#print axioms Span349.moments

