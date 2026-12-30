import InsideKernel.Law
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Matrix.ToLin

open InsideKernel.Reconstruction Module
namespace Sector437
noncomputable section

variable {ι V : Type*} [AddCommGroup V] [Module ℂ V]
  (A B : V →ₗ[ℂ] V) (C : ι → V →ₗ[ℂ] V)

def step (S : Submodule ℂ V) : Submodule ℂ V :=
  ⨅ i, ((A - B).ker.comap (C i) ⊓ S.comap (A.comp (C i)))

theorem pass {S : Submodule ℂ V} {x : V} :
    x ∈ step A B C S ↔
    ∀ i, A (C i x) = B (C i x) ∧ A (C i x) ∈ S := by
  simp only [step, Submodule.mem_iInf, Submodule.mem_inf, Submodule.mem_comap,
    LinearMap.mem_ker, LinearMap.sub_apply, sub_eq_zero, LinearMap.comp_apply]

theorem mono {S R : Submodule ℂ V} (h : S ≤ R) :
    step A B C S ≤ step A B C R := by
  intro x hx
  exact (pass A B C).mpr fun i =>
    ⟨((pass A B C).mp hx i).1, h ((pass A B C).mp hx i).2⟩

def quiet : ℕ → Submodule ℂ V
  | 0 => ⊤
  | n+1 => step A B C (quiet n)

theorem descent (n : ℕ) : quiet A B C (n+1) ≤ quiet A B C n := by
  induction n with
  | zero => exact le_top
  | succ n ih => exact mono A B C ih

theorem maximal {S : Submodule ℂ V} (h : S ≤ step A B C S) (n : ℕ) :
    S ≤ quiet A B C n := by
  induction n with
  | zero => exact le_top
  | succ n ih => exact h.trans (mono A B C ih)

variable [FiniteDimensional ℂ V]

theorem rankDrop (n : ℕ) :
    quiet A B C (n+1) = quiet A B C n ∨
    finrank ℂ (quiet A B C n) + n ≤ finrank ℂ V := by
  induction n with
  | zero => exact Or.inr (Submodule.finrank_le _)
  | succ n ih =>
    rcases ih with h | h
    · exact Or.inl (congrArg (step A B C) h)
    · by_cases k : finrank ℂ (quiet A B C n) ≤ finrank ℂ (quiet A B C (n+1))
      · exact Or.inl (congrArg (step A B C)
          (Submodule.eq_of_le_of_finrank_le (descent A B C n) k))
      · exact Or.inr (by omega)

theorem stable (n : ℕ) (hn : finrank ℂ V ≤ n) :
    step A B C (quiet A B C n) = quiet A B C n := by
  rcases rankDrop A B C n with h | h
  · exact h
  · have zero : quiet A B C n = ⊥ :=
      Submodule.finrank_eq_zero.mp (by omega)
    exact le_antisymm (descent A B C n) (by rw [zero]; exact bot_le)

theorem forever (n : ℕ) (hn : finrank ℂ V ≤ n) (x : V) :
    x ∈ quiet A B C n ↔ ∀ k, x ∈ quiet A B C k := by
  exact ⟨fun h k => maximal A B C (stable A B C n hn).ge k h, fun h => h n⟩

theorem invariant (n : ℕ) (hn : finrank ℂ V ≤ n) (e : ι) (he : C e = LinearMap.id)
    (ha : Function.Injective A) :
    ∀ x ∈ quiet A B C n, A x = B x ∧ A x ∈ quiet A B C n ∧
      ∀ i, C i x ∈ quiet A B C n := by
  let S := quiet A B C n
  have passing : ∀ x ∈ S, ∀ i, A (C i x) = B (C i x) ∧ A (C i x) ∈ S := by
    intro x hx
    exact (pass A B C).mp ((stable A B C n hn).ge hx)
  have whole : ∀ x ∈ S, A x = B x ∧ A x ∈ S := by
    intro x hx
    simpa only [he, LinearMap.id_apply] using (passing x hx e)
  let L : S →ₗ[ℂ] S := A.restrict (fun x hx => (whole x hx).2)
  have hL : Function.Injective L := by
    intro x y h
    exact Subtype.ext (ha (congrArg Subtype.val h))
  have onto : Function.Surjective L := LinearMap.surjective_of_injective hL
  intro x hx
  refine ⟨(whole x hx).1, (whole x hx).2, fun i => ?_⟩
  obtain ⟨y,hy⟩ := onto ⟨A (C i x), (passing x hx i).2⟩
  have hxy : (y : V) = C i x := ha (congrArg Subtype.val hy)
  rw [← hxy]
  exact y.property

omit [FiniteDimensional ℂ V] in
theorem largest {S : Submodule ℂ V}
    (ok : ∀ x ∈ S, A x = B x ∧ A x ∈ S ∧ ∀ i, C i x ∈ S) (n : ℕ) :
    S ≤ quiet A B C n := by
  apply maximal
  intro x hx
  refine (pass A B C).mpr fun i => ?_
  have hi := ok _ ((ok _ hx).2.2 i)
  exact ⟨hi.1,hi.2.1⟩

variable {M : Type*} [Monoid M] [StarMul M]

def run {n : ℕ} (Q : QuantumWeb M n) (a : M) :=
  Matrix.mulVecLin (Q.act a)

theorem reversible {n : ℕ} (Q : QuantumWeb M n) (a : M) (ha : star a * a = 1) :
    Function.Injective (run Q a) := by
  have h : (run Q (star a)).comp (run Q a) = LinearMap.id := by
    unfold run
    rw [← Matrix.mulVecLin_mul, ← map_mul, ha, map_one, Matrix.mulVecLin_one]
  intro x y eq
  have h' := congrArg (run Q (star a)) eq
  change ((run Q (star a)).comp (run Q a)) x = ((run Q (star a)).comp (run Q a)) y at h'
  rwa [h, LinearMap.id_apply, LinearMap.id_apply] at h'

theorem fromLaw (W : M → ℂ) (law : Law W)
    (a b : M) (c : ι → M) (e : ι) (he : c e = 1) (ha : star a * a = 1) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), W 1 = n ∧
      (∀ x, (Q.act x).trace = W x) ∧
      let L := run Q a
      let R := run Q b
      let U := fun i => run Q (c i)
      ∀ S : Submodule ℂ (Fin n → ℂ),
        S ≤ quiet L R U n ↔
        ∃ P : Submodule ℂ (Fin n → ℂ), S ≤ P ∧
          ∀ x ∈ P, L x = R x ∧ L x ∈ P ∧ ∀ i, U i x ∈ P := by
  obtain ⟨n,Q,hQ⟩ := (one_law_iff_quantum W).mp law
  have hw : W 1 = n := by simpa [Matrix.trace_one] using (hQ 1).symm
  refine ⟨n,Q,hw,hQ,?_⟩
  intro L R U S
  have he' : U e = LinearMap.id := by
    change Matrix.mulVecLin (Q.act (c e)) = _
    rw [he, map_one, Matrix.mulVecLin_one]
  have hn : finrank ℂ (Fin n → ℂ) ≤ n := by simp
  constructor
  · exact fun h => ⟨_,h,invariant L R U n hn e he' (reversible Q a ha)⟩
  · rintro ⟨P,h,k⟩
    exact h.trans (largest L R U k n)

end

end Sector437

#print axioms Sector437.pass
#print axioms Sector437.mono
#print axioms Sector437.descent
#print axioms Sector437.maximal
#print axioms Sector437.rankDrop
#print axioms Sector437.stable
#print axioms Sector437.forever
#print axioms Sector437.invariant
#print axioms Sector437.largest
#print axioms Sector437.reversible
#print axioms Sector437.fromLaw
