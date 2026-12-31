import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside521.Insert

open Module

variable {ι V : Type*} [AddCommGroup V] [Module ℝ V] (M : ι → V →ₗ[ℝ] V)

/-- The first letter is the leftmost matrix factor. -/
def word : List ι → V →ₗ[ℝ] V
  | [] => LinearMap.id
  | i :: u => (M i).comp (word u)

theorem append (u w : List ι) (x : V) :
    word M (u ++ w) x = word M u (word M w x) := by
  induction u with
  | nil => rfl
  | cons i u ih => simp only [List.cons_append, word, LinearMap.comp_apply, ih]

variable (v : V)

/-- Span of outputs on v from words of length strictly less than n. -/
def reach (n : ℕ) : Submodule ℝ V :=
  Submodule.span ℝ {x | ∃ w : List ι, w.length < n ∧ word M w v = x}

theorem monotone : Monotone (reach M v) := by
  intro n m h
  apply Submodule.span_mono
  rintro x ⟨w, hw, hx⟩
  exact ⟨w, lt_of_lt_of_le hw h, hx⟩

theorem advance (i : ι) (n : ℕ) (x : V) (hx : x ∈ reach M v n) :
    M i x ∈ reach M v (n+1) := by
  have h : reach M v n ≤ (reach M v (n+1)).comap (M i) := by
    apply Submodule.span_le.mpr
    rintro y ⟨w, hw, rfl⟩
    apply Submodule.mem_comap.mpr
    apply Submodule.subset_span
    exact ⟨i :: w, Nat.succ_lt_succ hw, rfl⟩
  exact h hx

/-- Once two consecutive spans agree, no later word can leave the span. -/
theorem stable (n : ℕ) (eq : reach M v n = reach M v (n+1)) (w : List ι) :
    word M w v ∈ reach M v n := by
  induction w with
  | nil =>
    rw [eq]
    exact Submodule.subset_span ⟨[], Nat.zero_lt_succ n, rfl⟩
  | cons i w ih =>
    rw [eq]
    exact advance M v i n _ ih

variable [FiniteDimensional ℝ V]

/-- Starting from zero there cannot be r+1 strict increases in a space
of dimension at most r. The realization need not be minimal. -/
theorem plateau (r : ℕ) (bound : finrank ℝ V ≤ r) :
    ∃ n ≤ r, reach M v n = reach M v (n+1) := by
  by_contra! strict
  have grows (n : ℕ) (hn : n ≤ r+1) : n ≤ finrank ℝ (reach M v n) := by
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih =>
      have le : n ≤ r := Nat.le_of_succ_le_succ hn
      have step : reach M v n < reach M v (n+1) :=
        lt_of_le_of_ne (monotone M v (Nat.le_succ n)) (strict n le)
      exact Nat.succ_le_of_lt (lt_of_le_of_lt (ih (Nat.le.step le))
        (Submodule.finrank_lt_finrank_of_lt step))
  have impossible := (grows (r+1) le_rfl).trans ((reach M v (r+1)).finrank_le.trans bound)
  exact (Nat.not_succ_le_self r) impossible

theorem reachable (r : ℕ) (bound : finrank ℝ V ≤ r) (w : List ι) :
    word M w v ∈ reach M v r := by
  obtain ⟨n, le, eq⟩ := plateau M v r bound
  exact monotone M v le (stable M v n eq w)

variable (ℓ : V →ₗ[ℝ] ℝ)

theorem oneSide (r : ℕ) (bound : finrank ℝ V ≤ r)
    (test : ∀ w : List ι, w.length < r → ℓ (word M w v) = 0) (w : List ι) :
    ℓ (word M w v) = 0 := by
  have h : reach M v r ≤ LinearMap.ker ℓ := by
    apply Submodule.span_le.mpr
    rintro x ⟨u, hu, rfl⟩
    exact LinearMap.mem_ker.mpr (test u hu)
  exact h (reachable M v r bound w)

/-- The defect immediately after the first retained symbol is a fixed
starting vector. Only the remaining prefix needs to vary. -/
theorem afterFirst (N : V →ₗ[ℝ] V) (i : ι) (r : ℕ) (bound : finrank ℝ V ≤ r)
    (test : ∀ w : List ι, w.length < r →
      ℓ (word M w ((N - LinearMap.id : V →ₗ[ℝ] V) (M i v))) = 0) (w : List ι) :
    ℓ (word M w ((N - LinearMap.id : V →ₗ[ℝ] V) (M i v))) = 0 := by
  exact oneSide M ((N - LinearMap.id : V →ₗ[ℝ] V) (M i v)) ℓ r bound test w

/-- Counting the first retained symbol and the inserted operation gives
the total test length bound r+1. -/
theorem deletion (N : V →ₗ[ℝ] V) (i : ι) (r : ℕ) (bound : finrank ℝ V ≤ r)
    (test : ∀ w : List ι, w.length + 2 ≤ r + 1 →
      ℓ (word M w (N (M i v))) = ℓ (word M w (M i v))) (w : List ι) :
    ℓ (word M w (N (M i v))) = ℓ (word M w (M i v)) := by
  have h : ∀ p : List ι, p.length < r →
      ℓ (word M p ((N - LinearMap.id : V →ₗ[ℝ] V) (M i v))) = 0 := by
    intro p hp
    rw [LinearMap.sub_apply, LinearMap.id_apply, map_sub, map_sub, test p (by omega), sub_self]
  simpa only [LinearMap.sub_apply, LinearMap.id_apply, map_sub, sub_eq_zero] using
    afterFirst M v ℓ N i r bound h w

/-- Apply one-sided testing twice, changing the starting vector for the
prefix and the readout for the suffix. Any linear defect is allowed. -/
theorem twoSides (A : V →ₗ[ℝ] V) (r : ℕ) (bound : finrank ℝ V ≤ r)
    (test : ∀ u w : List ι, u.length < r → w.length < r →
      ℓ (word M u (A (word M w v))) = 0) (u w : List ι) :
    ℓ (word M u (A (word M w v))) = 0 := by
  apply oneSide M (A (word M w v)) ℓ r bound _ u
  intro p hp
  exact oneSide M v (ℓ.comp ((word M p).comp A)) r bound
    (fun s hs => test p s hp hs) w

/-- A single insertion indistinguishable from the identity on all
prefixes and suffixes of length below r is invisible at all lengths. -/
theorem allLengths (N : V →ₗ[ℝ] V) (r : ℕ) (bound : finrank ℝ V ≤ r)
    (test : ∀ u w : List ι, u.length < r → w.length < r →
      ℓ (word M u ((N - LinearMap.id : V →ₗ[ℝ] V) (word M w v))) = 0) (u w : List ι) :
    ℓ (word M u ((N - LinearMap.id : V →ₗ[ℝ] V) (word M w v))) = 0 := by
  exact twoSides M v ℓ (N - LinearMap.id : V →ₗ[ℝ] V) r bound test u w

theorem unchanged (N : V →ₗ[ℝ] V) (r : ℕ) (bound : finrank ℝ V ≤ r)
    (test : ∀ u w : List ι, u.length < r → w.length < r →
      ℓ (word M u (N (word M w v))) = ℓ (word M (u ++ w) v)) (u w : List ι) :
    ℓ (word M u (N (word M w v))) = ℓ (word M (u ++ w) v) := by
  rw [append, ← sub_eq_zero]
  have h : ∀ p s : List ι, p.length < r → s.length < r →
      ℓ (word M p ((N - LinearMap.id : V →ₗ[ℝ] V) (word M s v))) = 0 := by
    intro p s hp hs
    rw [LinearMap.sub_apply, LinearMap.id_apply, map_sub, map_sub,
      test p s hp hs, append, sub_self]
  simpa only [LinearMap.sub_apply, LinearMap.id_apply, map_sub] using
    allLengths M v ℓ N r bound h u w

end Inside521.Insert

#print axioms Inside521.Insert.append
#print axioms Inside521.Insert.monotone
#print axioms Inside521.Insert.advance
#print axioms Inside521.Insert.stable
#print axioms Inside521.Insert.plateau
#print axioms Inside521.Insert.reachable
#print axioms Inside521.Insert.oneSide
#print axioms Inside521.Insert.afterFirst
#print axioms Inside521.Insert.deletion
#print axioms Inside521.Insert.twoSides
#print axioms Inside521.Insert.allLengths
#print axioms Inside521.Insert.unchanged
