import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Matrix.Basis
import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.LinearAlgebra.Multilinear.Basic
import Mathlib.Algebra.Module.Submodule.Bilinear
import Mathlib.LinearAlgebra.Span.Basic

namespace Interference439

open Matrix

-- Free one slot at a time. The agreement hypothesis is on all independent
-- choices from the indicated sets, including tuples with unequal entries.
theorem multilinearExt {ι : Type*} [Fintype ι] {M : ι → Type*} {F : Type*}
    [∀ i, AddCommMonoid (M i)] [∀ i, Module ℂ (M i)] [AddCommMonoid F] [Module ℂ F]
    (S : ∀ i, Set (M i)) (spans : ∀ i, Submodule.span ℂ (S i) = ⊤)
    (f g : (Π i, M i) →ₘₗ[ℂ] F)
    (agree : ∀ x, (∀ i, x i ∈ S i) → f x = g x) : f = g := by
  classical
  have free (t : Finset ι) :
      ∀ x : ∀ i, M i, (∀ i, i ∉ t → x i ∈ S i) → f x = g x := by
    induction t using Finset.induction_on with
    | empty =>
      intro x hx
      exact agree x (fun i => hx i (Finset.notMem_empty i))
    | @insert i t _ ih =>
      intro x hx
      have eq : f.toLinearMap x i = g.toLinearMap x i := by
        apply LinearMap.ext_on (spans i)
        intro y hy
        change f (Function.update x i y) = g (Function.update x i y)
        apply ih
        intro j hj
        by_cases e : j = i
        · subst j
          simpa using hy
        · rw [Function.update_of_ne e]
          exact hx j (by simp [hj, e])
      have h := DFunLike.congr_fun eq (x i)
      change f (Function.update x i (x i)) = g (Function.update x i (x i)) at h
      simpa only [Function.update_eq_self] using h
  exact DFunLike.ext f g fun x => free Finset.univ x (by simp)

variable {d : Type*} [Fintype d] [DecidableEq d]

abbrev Mat (d : Type*) := Matrix d d ℂ
abbrev Super (d : Type*) := Mat d →ₗ[ℂ] Mat d

-- The second slot here is already the adjoint matrix.
noncomputable def sandwich : Mat d →ₗ[ℂ] Mat d →ₗ[ℂ] Super d :=
  LinearMap.mk₂ ℂ (fun A B =>
    { toFun := fun X => A * X * B
      map_add' := fun X Y => by rw [mul_add, add_mul]
      map_smul' := fun c X => by
        change A * (c • X) * B = c • (A * X * B)
        rw [mul_smul_comm, smul_mul_assoc] })
    (fun A B C => LinearMap.ext fun X => by
      change (A+B) * X * C = A * X * C + B * X * C
      rw [add_mul, add_mul])
    (fun c A B => LinearMap.ext fun X => by
      change (c • A) * X * B = c • (A * X * B)
      rw [smul_mul_assoc, smul_mul_assoc])
    (fun A B C => LinearMap.ext fun X => by
      change A * X * (B+C) = A * X * B + A * X * C
      rw [mul_add])
    (fun c A B => LinearMap.ext fun X => by
      change A * X * (c • B) = c • (A * X * B)
      rw [mul_smul_comm])

theorem unitSandwich (i j k l : d) (z : ℂ) (X : Mat d) :
    sandwich (single k i z) (single j l 1) X = single k l (z * X i j) := by
  change single k i z * X * single j l 1 = _
  rw [Matrix.single_mul_mul_single, mul_one]

theorem oneEntry (i j : d) (A X : Mat d) :
    X i j • A = ∑ k, ∑ l, sandwich (single k i (A k l)) (single j l 1) X := by
  calc
    _ = ∑ k, ∑ l, single k l ((X i j • A) k l) := Matrix.matrix_eq_sum_single _
    _ = _ := by simp only [unitSandwich, Matrix.smul_apply, smul_eq_mul, mul_comm]

theorem expansion (L : Super d) :
    L = ∑ i, ∑ j, ∑ k, ∑ l,
      sandwich (single k i (L (single i j 1) k l)) (single j l 1) := by
  apply LinearMap.ext
  intro X
  simp only [LinearMap.sum_apply]
  calc
    L X = L (∑ i, ∑ j, single i j (X i j)) := congrArg L (Matrix.matrix_eq_sum_single X)
    _ = ∑ i, ∑ j, X i j • L (single i j 1) := by
      simp only [map_sum, ← map_smul, Matrix.smul_single, smul_eq_mul, mul_one]
    _ = _ := by simp only [oneEntry]

theorem sandwichSpan (S T : Set (Mat d))
    (hs : Submodule.span ℂ S = ⊤) (ht : Submodule.span ℂ T = ⊤) :
    Submodule.span ℂ (Set.image2 (fun A B => sandwich A B) S T) = ⊤ := by
  rw [← Submodule.map₂_span_span ℂ sandwich S T, hs, ht]
  apply top_unique
  intro L _
  rw [expansion L]
  apply Submodule.sum_mem
  intro i _
  apply Submodule.sum_mem
  intro j _
  apply Submodule.sum_mem
  intro k _
  apply Submodule.sum_mem
  intro l _
  exact Submodule.apply_mem_map₂ sandwich (by simp) (by simp)

omit [Fintype d] [DecidableEq d] in
theorem adjointSpan (T : Set (Mat d)) (ht : Submodule.span ℂ T = ⊤) :
    Submodule.span ℂ (Matrix.conjTranspose '' T) = ⊤ := by
  let e := Matrix.conjTransposeLinearEquiv d d ℂ ℂ
  change Submodule.span ℂ (e '' T) = ⊤
  rw [Submodule.span_image_linearEquiv, ht, Submodule.map_top]
  exact LinearMap.range_eq_top.mpr e.surjective

noncomputable def cross (A B : Mat d) : Super d := sandwich A Bᴴ

theorem pairedSpan (S T : Set (Mat d))
    (hs : Submodule.span ℂ S = ⊤) (ht : Submodule.span ℂ T = ⊤) :
    Submodule.span ℂ (Set.image2 cross S T) = ⊤ := by
  apply top_unique
  rw [← sandwichSpan S _ hs (adjointSpan T ht)]
  apply Submodule.span_mono
  rintro _ ⟨A,hA,_,⟨B,hB,rfl⟩,rfl⟩
  exact ⟨A,hA,B,hB,rfl⟩

theorem complete {ι : Type*} [Fintype ι] (S T : ι → Set (Mat d))
    (hs : ∀ i, Submodule.span ℂ (S i) = ⊤) (ht : ∀ i, Submodule.span ℂ (T i) = ⊤)
    (f g : (ι → Super d) →ₘₗ[ℂ] ℂ)
    (agree : ∀ A B : ι → Mat d, (∀ i, A i ∈ S i) → (∀ i, B i ∈ T i) →
      f (fun i => cross (A i) (B i)) = g (fun i => cross (A i) (B i))) : f = g := by
  apply multilinearExt (fun i => Set.image2 cross (S i) (T i))
    (fun i => pairedSpan _ _ (hs i) (ht i))
  intro x hx
  change ∀ i, ∃ A ∈ S i, ∃ B ∈ T i, cross A B = x i at hx
  choose A hA B hB hEq using hx
  rw [← show (fun i => cross (A i) (B i)) = x from funext hEq]
  exact agree A B hA hB

-- A concrete finite alphabet. Pick any permutation with a nonzero entry
-- at (i,j), then choose whether to put a minus sign on output row i.
-- Cyclic shifts work, as do transpositions on an unordered label set.
noncomputable def gate (i : d) (σ : Equiv.Perm d) (b : Bool) : Mat d :=
  Matrix.of fun k l => if σ k = l then (if b ∧ i = k then -1 else 1) else 0

theorem reversible (i : d) (σ : Equiv.Perm d) (b : Bool) :
    gate i σ b * (gate i σ b)ᴴ = 1 ∧ (gate i σ b)ᴴ * gate i σ b = 1 := by
  constructor
  · ext k l
    rw [Matrix.mul_apply, Matrix.one_apply]
    simp only [gate, Matrix.of_apply, Matrix.conjTranspose_apply, ite_mul, zero_mul,
      Finset.sum_ite_eq, Finset.mem_univ, ite_true]
    by_cases h : k = l
    · subst l
      by_cases hb : b ∧ i = k <;> simp [hb]
    · simp [h, Ne.symm h]
  · ext k l
    rw [Matrix.mul_apply, Matrix.one_apply]
    simp only [gate, Matrix.of_apply, Matrix.conjTranspose_apply, ← Equiv.eq_symm_apply σ,
      mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
    by_cases h : k = l
    · subst l
      by_cases hb : b ∧ i = σ.symm k <;> simp [hb]
    · simp [h, Ne.symm h]

omit [Fintype d] in
theorem gateDiff (i j : d) (σ : Equiv.Perm d) (hσ : σ i = j) :
    gate i σ false - gate i σ true = single i j (2 : ℂ) := by
  ext k l
  by_cases h : i = k
  · subst k
    by_cases hj : j = l <;> simp [gate, hσ, hj, one_add_one_eq_two]
  · simp [gate, h]

def alphabet (σ : d → d → Equiv.Perm d) : Set (Mat d) :=
  { A | ∃ i j b, gate i (σ i j) b = A }

theorem alphabetSpan (σ : d → d → Equiv.Perm d) (hσ : ∀ i j, σ i j i = j) :
    Submodule.span ℂ (alphabet σ) = ⊤ := by
  apply top_unique
  intro X _
  rw [Matrix.matrix_eq_sum_single X]
  apply Submodule.sum_mem
  intro i _
  apply Submodule.sum_mem
  intro j _
  have pair (b : Bool) : gate i (σ i j) b ∈ Submodule.span ℂ (alphabet σ) :=
    Submodule.subset_span ⟨i,j,b,rfl⟩
  have h := Submodule.sub_mem _ (pair false) (pair true)
  rw [gateDiff i j _ (hσ i j)] at h
  have h' := Submodule.smul_mem _ (X i j / 2) h
  rwa [Matrix.smul_single, smul_eq_mul, div_mul_cancel₀ _ two_ne_zero] at h'

theorem alphabetComplete {ι : Type*} [Fintype ι] (σ : d → d → Equiv.Perm d)
    (hσ : ∀ i j, σ i j i = j) (f g : (ι → Super d) →ₘₗ[ℂ] ℂ)
    (agree : ∀ A B : ι → Mat d, (∀ i, A i ∈ alphabet σ) → (∀ i, B i ∈ alphabet σ) →
      f (fun i => cross (A i) (B i)) = g (fun i => cross (A i) (B i))) : f = g :=
  complete _ _ (fun _ => alphabetSpan σ hσ) (fun _ => alphabetSpan σ hσ) f g agree

theorem swapComplete {ι : Type*} [Fintype ι] (f g : (ι → Super d) →ₘₗ[ℂ] ℂ)
    (agree : ∀ A B : ι → Mat d, (∀ i, A i ∈ alphabet Equiv.swap) →
      (∀ i, B i ∈ alphabet Equiv.swap) →
      f (fun i => cross (A i) (B i)) = g (fun i => cross (A i) (B i))) : f = g :=
  alphabetComplete Equiv.swap Equiv.swap_apply_left f g agree

end Interference439

#print axioms Interference439.multilinearExt
#print axioms Interference439.unitSandwich
#print axioms Interference439.oneEntry
#print axioms Interference439.expansion
#print axioms Interference439.sandwichSpan
#print axioms Interference439.adjointSpan
#print axioms Interference439.pairedSpan
#print axioms Interference439.complete
#print axioms Interference439.reversible
#print axioms Interference439.gateDiff
#print axioms Interference439.alphabetSpan
#print axioms Interference439.alphabetComplete
#print axioms Interference439.swapComplete
