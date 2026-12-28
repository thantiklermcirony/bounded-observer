import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Algebra.Equiv
import Mathlib.Algebra.Algebra.Subalgebra.Lattice
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/-!
Growth of chronological spans. The ambient algebra A can be the
finite-dimensional generated algebra itself. The tick φ is an algebra
automorphism and the alphabet W contains an idle letter. No independence,
diagonalization, or unitarity of the individual letters is used.
-/
namespace Growth347
noncomputable section

variable {A σ : Type*} [Ring A] [Algebra ℂ A] (φ : A ≃ₐ[ℂ] A) (W : σ → A)

/-- The earliest slot is the head. Evaluation multiplies later actions
on the left, translating the remaining block by one tick. -/
def word : List σ → A
  | [] => 1
  | s :: l => φ (word l) * W s

def stage (n : ℕ) : Submodule ℂ A :=
  Submodule.span ℂ {x | ∃ l : List σ, l.length = n ∧ word φ W l = x}

def step (s : σ) : A →ₗ[ℂ] A where
  toFun x := φ x * W s
  map_add' x y := by rw [map_add, add_mul]
  map_smul' c x := by rw [map_smul, smul_mul_assoc]; rfl

def advance (P : Submodule ℂ A) : Submodule ℂ A :=
  Submodule.span ℂ {y | ∃ s : σ, ∃ x ∈ P, φ x * W s = y}

theorem occurs (l : List σ) : word φ W l ∈ stage φ W l.length :=
  Submodule.subset_span ⟨l,rfl,rfl⟩

theorem zero_stage : stage φ W 0 = Submodule.span ℂ {(1:A)} := by
  unfold stage
  congr 1
  ext x
  simp [word, eq_comm]

theorem extend (n : ℕ) (s : σ) {x : A} (hx : x ∈ stage φ W n) :
    φ x * W s ∈ stage φ W (n+1) := by
  have h : stage φ W n ≤ (stage φ W (n+1)).comap (step φ W s) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨l,rfl,rfl⟩
    exact occurs φ W (s :: l)
  exact h hx

theorem recurrence (n : ℕ) :
    stage φ W (n+1) = advance φ W (stage φ W n) := by
  apply le_antisymm
  · apply Submodule.span_le.mpr
    rintro _ ⟨l,hn,rfl⟩
    cases l with
    | nil => simp at hn
    | cons s l =>
      have hl : l.length = n := Nat.succ.inj hn
      subst n
      exact Submodule.subset_span ⟨s, word φ W l, occurs φ W l, rfl⟩
  · apply Submodule.span_le.mpr
    rintro _ ⟨s,x,hx,rfl⟩
    exact extend φ W n s hx

theorem advance_mono : Monotone (advance φ W) := by
  intro P Q h
  apply Submodule.span_mono
  rintro _ ⟨s,x,hx,rfl⟩
  exact ⟨s,x,h hx,rfl⟩

theorem stable {n : ℕ} (h : stage φ W n = stage φ W (n+1)) (k : ℕ) :
    stage φ W (n+k) = stage φ W n := by
  induction k with
  | zero => rfl
  | succ k ih => rw [← Nat.add_assoc, recurrence, ih, ← recurrence, ← h]

variable {idle : σ} (hi : W idle = 1)
include hi

theorem nested : Monotone (stage φ W) := by
  apply monotone_nat_of_le_succ
  intro n
  induction n with
  | zero =>
    rw [zero_stage]
    apply Submodule.span_le.mpr
    rintro _ (rfl : _ = (1:A))
    simpa [word, hi] using occurs φ W [idle]
  | succ n ih =>
    rw [recurrence φ W (n+1), recurrence φ W n]
    rw [recurrence φ W n] at ih
    exact advance_mono φ W ih

theorem one_mem (n : ℕ) : (1:A) ∈ stage φ W n :=
  nested φ W hi (Nat.zero_le n) (occurs φ W [])

variable [Nontrivial A] [FiniteDimensional ℂ A]

theorem plateau :
    ∃ n ≤ Module.finrank ℂ A - 1, stage φ W n = stage φ W (n+1) := by
  by_contra h
  have growth : ∀ k ≤ Module.finrank ℂ A, k+1 ≤ Module.finrank ℂ (stage φ W k) := by
    intro k
    induction k with
    | zero =>
      intro _
      rw [zero_stage, finrank_span_singleton one_ne_zero]
    | succ k ih =>
      intro hk
      have neq : stage φ W k ≠ stage φ W (k+1) :=
        fun e => h ⟨k, by omega, e⟩
      have step' := Submodule.finrank_lt_finrank_of_lt
        (lt_of_le_of_ne (nested φ W hi (Nat.le_succ k)) neq)
      exact Nat.succ_le_of_lt (lt_of_le_of_lt (ih ((Nat.le_succ k).trans hk)) step')
  exact Nat.not_succ_le_self _ ((growth _ le_rfl).trans (Submodule.finrank_le _))

theorem by_dimension (m : ℕ) (hm : Module.finrank ℂ A - 1 ≤ m) :
    stage φ W m = stage φ W (Module.finrank ℂ A - 1) := by
  obtain ⟨n,hn,h⟩ := plateau φ W hi
  calc
    _ = stage φ W n := by
      simpa only [Nat.add_sub_of_le (hn.trans hm)] using stable φ W h (m-n)
    _ = _ := by
      simpa only [Nat.add_sub_of_le hn] using
        (stable φ W h (Module.finrank ℂ A - 1 - n)).symm

theorem all_words (l : List σ) :
    word φ W l ∈ stage φ W (Module.finrank ℂ A - 1) := by
  rcases le_total l.length (Module.finrank ℂ A - 1) with h|h
  · exact nested φ W hi h (occurs φ W l)
  · rw [← by_dimension φ W hi _ h]
    exact occurs φ W l

omit [Nontrivial A] in
/-- After saturation, translating one tick maps the space onto itself. -/
theorem onto {n : ℕ} (hs : stage φ W n = stage φ W (n+1)) :
    (stage φ W n).map φ.toLinearMap = stage φ W n := by
  have fwd : (stage φ W n).map φ.toLinearMap ≤ stage φ W n := by
    rintro _ ⟨x,hx,rfl⟩
    rw [hs]
    simpa only [AlgEquiv.toLinearMap_apply, hi, mul_one] using extend φ W n idle hx
  exact Submodule.eq_of_le_of_finrank_eq fwd
    (Submodule.equivMapOfInjective _ φ.toLinearEquiv.injective _).finrank_eq.symm

def letter (t : ℕ) (s : σ) := (φ^[t]) (W s)

omit [Nontrivial A] in
theorem right_close {n : ℕ} (hs : stage φ W n = stage φ W (n+1))
    (s : σ) (t : ℕ) {x : A} (hx : x ∈ stage φ W n) :
    x * letter φ W t s ∈ stage φ W n := by
  have eq := onto φ W hi hs
  induction t generalizing x with
  | zero =>
    rw [← eq] at hx
    obtain ⟨y,hy,rfl⟩ := hx
    rw [hs]
    exact extend φ W n s hy
  | succ t ih =>
    rw [← eq] at hx
    obtain ⟨y,hy,rfl⟩ := hx
    rw [← eq]
    refine ⟨y * letter φ W t s,ih hy,?_⟩
    simp only [AlgEquiv.toLinearMap_apply, letter, map_mul, Function.iterate_succ_apply']

/-- Any product of forward translates, in any order, lies in the
chronological span by the dimension bound. -/
def arbitraryProduct (l : List (ℕ × σ)) : A :=
  (l.map fun p => letter φ W p.1 p.2).prod

theorem any_order (l : List (ℕ × σ)) :
    arbitraryProduct φ W l ∈ stage φ W (Module.finrank ℂ A - 1) := by
  have hs := (by_dimension φ W hi _ (Nat.le_succ (Module.finrank ℂ A - 1))).symm
  induction l using List.reverseRecOn with
  | nil => exact one_mem φ W hi _
  | append_singleton l p ih =>
    simpa only [arbitraryProduct, List.map_append, List.map_cons, List.map_nil,
      List.prod_append, List.prod_cons, List.prod_nil, mul_one] using
      right_close φ W hi hs p.2 p.1 ih

theorem generating (h : Submodule.span ℂ (Set.range (arbitraryProduct φ W)) = ⊤) :
    stage φ W (Module.finrank ℂ A - 1) = ⊤ := by
  apply top_unique
  rw [← h]
  apply Submodule.span_le.mpr
  rintro _ ⟨l,rfl⟩
  exact any_order φ W hi l

def generated : Subalgebra ℂ A :=
  Algebra.adjoin ℂ {x | ∃ s t, letter φ W t s = x}

omit hi [Nontrivial A] [FiniteDimensional ℂ A] in
theorem inside (n : ℕ) : stage φ W n ≤ (generated φ W).toSubmodule := by
  apply Submodule.span_le.mpr
  rintro _ ⟨l,hn,rfl⟩
  clear hn
  have pw : ∀ k (x y : A), (φ^[k]) (x*y) = (φ^[k]) x * (φ^[k]) y := by
    intro k x y
    induction k with
    | zero => rfl
    | succ k ih => simp only [Function.iterate_succ_apply', ih, map_mul]
  have h : ∀ k, (φ^[k]) (word φ W l) ∈ generated φ W := by
    induction l with
    | nil =>
      intro k
      rw [word, Function.iterate_fixed (map_one φ) k]
      exact (generated φ W).one_mem
    | cons s l ih =>
      intro k
      rw [word, pw, ← Function.iterate_succ_apply]
      exact (generated φ W).mul_mem (ih (k+1)) (Algebra.subset_adjoin ⟨s,k,rfl⟩)
  exact h 0

/-- The sharper cutoff uses the generated algebra's own dimension even
when it is a proper subalgebra of the ambient matrices. -/
theorem generated_bound :
    stage φ W (Module.finrank ℂ (generated φ W).toSubmodule - 1) = (generated φ W).toSubmodule := by
  let D := Module.finrank ℂ (generated φ W).toSubmodule
  have exists_flat : ∃ n ≤ D-1, stage φ W n = stage φ W (n+1) := by
    by_contra h
    have growth : ∀ k ≤ D, k+1 ≤ Module.finrank ℂ (stage φ W k) := by
      intro k
      induction k with
      | zero =>
        intro _
        rw [zero_stage, finrank_span_singleton one_ne_zero]
      | succ k ih =>
        intro hk
        have neq : stage φ W k ≠ stage φ W (k+1) :=
          fun e => h ⟨k, by omega, e⟩
        have step' := Submodule.finrank_lt_finrank_of_lt
          (lt_of_le_of_ne (nested φ W hi (Nat.le_succ k)) neq)
        exact Nat.succ_le_of_lt (lt_of_le_of_lt (ih ((Nat.le_succ k).trans hk)) step')
    exact Nat.not_succ_le_self D ((growth _ le_rfl).trans
      (Submodule.finrank_mono (inside φ W D)))
  apply le_antisymm (inside φ W _)
  obtain ⟨n,hn,hs⟩ := exists_flat
  refine le_trans ?_ (nested φ W hi hn)
  intro x hx
  change x ∈ Algebra.adjoin ℂ {x | ∃ s t, letter φ W t s = x} at hx
  have right : ∀ y ∈ stage φ W n, y * x ∈ stage φ W n := by
    induction hx using Algebra.adjoin_induction with
    | mem x hx =>
      obtain ⟨s,t,rfl⟩ := hx
      exact fun _ hy => right_close φ W hi hs s t hy
    | algebraMap r =>
      intro y hy
      rw [Algebra.algebraMap_eq_smul_one, mul_smul_comm, mul_one]
      exact (stage φ W n).smul_mem r hy
    | add x y _ _ ix iy =>
      intro z hz
      rw [mul_add]
      exact (stage φ W n).add_mem (ix z hz) (iy z hz)
    | mul x y _ _ ix iy =>
      intro z hz
      rw [← mul_assoc]
      exact iy _ (ix z hz)
  simpa only [one_mul] using right 1 (one_mem φ W hi n)

end
end Growth347

#print axioms Growth347.occurs
#print axioms Growth347.zero_stage
#print axioms Growth347.extend
#print axioms Growth347.recurrence
#print axioms Growth347.advance_mono
#print axioms Growth347.stable
#print axioms Growth347.nested
#print axioms Growth347.one_mem
#print axioms Growth347.plateau
#print axioms Growth347.by_dimension
#print axioms Growth347.all_words
#print axioms Growth347.onto
#print axioms Growth347.right_close
#print axioms Growth347.any_order
#print axioms Growth347.generating
#print axioms Growth347.inside
#print axioms Growth347.generated_bound
