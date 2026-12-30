import InsideKernel.Law
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Prod
import Mathlib.LinearAlgebra.Matrix.FiniteDimensional

open InsideKernel.Reconstruction

namespace Finite412

variable {σ A : Type*} [AddCommGroup A] [Module ℂ A]

def run (T : σ → A →ₗ[ℂ] A) (v : A) : List σ → A
  | [] => v
  | s :: w => T s (run T v w)

def reach (T : σ → A →ₗ[ℂ] A) (v : A) (n : ℕ) : Submodule ℂ A :=
  Submodule.span ℂ {x | ∃ w : List σ, w.length < n ∧ run T v w = x}

theorem nested (T : σ → A →ₗ[ℂ] A) (v : A) (n : ℕ) :
    reach T v n ≤ reach T v (n+1) := by
  apply Submodule.span_mono
  rintro _ ⟨w, hw, rfl⟩
  exact ⟨w, by omega, rfl⟩

theorem plateau (T : σ → A →ₗ[ℂ] A) (v : A) {n : ℕ}
    (h : reach T v n = reach T v (n+1)) (w : List σ) :
    run T v w ∈ reach T v n := by
  induction w with
  | nil =>
    rw [h]
    exact Submodule.subset_span ⟨[], by simp, rfl⟩
  | cons s w ih =>
    have step : reach T v n ≤ (reach T v (n+1)).comap (T s) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨l, hl, rfl⟩
      exact Submodule.subset_span ⟨s :: l, by simpa, rfl⟩
    rw [h]
    exact step ih

theorem finiteZero [FiniteDimensional ℂ A] (T : σ → A →ₗ[ℂ] A)
    (v : A) (readout : A →ₗ[ℂ] ℂ) (n : ℕ) (hd : Module.finrank ℂ A ≤ n)
    (h : ∀ w, List.length w < n → readout (run T v w) = 0) (w : List σ) :
    readout (run T v w) = 0 := by
  by_contra bad
  have grow (i : ℕ) (hi : i ≤ n) : reach T v i < reach T v (i+1) := by
    refine lt_of_le_of_ne (nested T v i) ?_
    intro flat
    have kill : reach T v i ≤ LinearMap.ker readout := by
      apply Submodule.span_le.mpr
      rintro _ ⟨l, hl, rfl⟩
      exact h l (by omega)
    exact bad (kill (plateau T v flat w))
  have dim (i : ℕ) (hi : i ≤ n+1) : i ≤ Module.finrank ℂ (reach T v i) := by
    induction i with
    | zero => exact Nat.zero_le _
    | succ i ih =>
      exact (ih (by omega)).trans_lt (Submodule.finrank_lt_finrank_of_lt (grow i (by omega)))
  exact (Nat.not_succ_le_self n) ((dim (n+1) le_rfl).trans
    ((Submodule.finrank_le (reach T v (n+1))).trans hd))

variable {B : Type*} [AddCommGroup B] [Module ℂ B]
  [FiniteDimensional ℂ A] [FiniteDimensional ℂ B]

theorem sameReturns (T : σ → A →ₗ[ℂ] A) (U : σ → B →ₗ[ℂ] B)
    (v : A) (u : B) (a : A →ₗ[ℂ] ℂ) (b : B →ₗ[ℂ] ℂ)
    (r d : ℕ) (ha : Module.finrank ℂ A ≤ r) (hb : Module.finrank ℂ B ≤ d)
    (h : ∀ l : List σ, l.length < r+d → a (run T v l) = b (run U u l)) :
    ∀ l, a (run T v l) = b (run U u l) := by
  let V := fun s => (T s).prodMap (U s)
  let c := (a.comp (LinearMap.fst ℂ A B)) - (b.comp (LinearMap.snd ℂ A B))
  have pair (l : List σ) : run V (v,u) l = (run T v l, run U u l) := by
    induction l with
    | nil => rfl
    | cons s l ih => rw [run, run, run, ih]; rfl
  have hd : Module.finrank ℂ (A × B) ≤ r+d := by
    rw [Module.finrank_prod]
    omega
  have zero := finiteZero V (v,u) c (r+d) hd
  have test (l : List σ) (hl : l.length < r+d) : c (run V (v,u) l) = 0 := by
    rw [pair]
    exact sub_eq_zero.mpr (h l hl)
  intro l
  have eq := zero test l
  rw [pair] at eq
  exact sub_eq_zero.mp eq


variable {M : Type*} [Monoid M] [StarMul M]

theorem lawOnShortWords (W : M → ℂ) (gen : σ → M)
    (covers : ∀ g : M, ∃ l : List σ, (l.map gen).prod = g)
    (T : σ → A →ₗ[ℂ] A) (v : A) (a : A →ₗ[ℂ] ℂ)
    (records : ∀ l, W (List.map gen l).prod = a (run T v l))
    (r n : ℕ) (hr : Module.finrank ℂ A ≤ r) (hn : W 1 = n) :
    Law W ↔ ∃ Q : QuantumWeb M n, ∀ l : List σ, l.length < r+n*n →
      (Q.act (l.map gen).prod).trace = W (l.map gen).prod := by
  constructor
  · intro law
    obtain ⟨m,Q,h⟩ := (one_law_iff_quantum W).mp law
    have eq : (m : ℂ) = n := by simpa using (h 1).trans hn
    have e : m = n := Nat.cast_injective (R := ℂ) eq
    subst m
    exact ⟨Q, fun l _ => h _⟩
  · rintro ⟨Q,matchShort⟩
    let U := fun s => LinearMap.mulLeft ℂ (Q.act (gen s))
    let b := Matrix.traceLinearMap (Fin n) ℂ ℂ
    have expand (l : List σ) : run U 1 l = Q.act (l.map gen).prod := by
      induction l with
      | nil => simp [run]
      | cons s l ih =>
        rw [run, ih, List.map_cons, List.prod_cons, map_mul]
        rfl
    have hd : Module.finrank ℂ (Matrix (Fin n) (Fin n) ℂ) ≤ n*n := by
      simp [Module.finrank_matrix]
    have h (l : List σ) (hl : l.length < r+n*n) : a (run T v l) = b (run U 1 l) := by
      rw [← records l, expand]
      exact (matchShort l hl).symm
    refine (one_law_iff_quantum W).mpr ⟨n,Q,?_⟩
    intro g
    obtain ⟨l,rfl⟩ := covers g
    have hs := sameReturns T U v 1 a b r (n*n) hr hd h l
    rw [← records l, expand] at hs
    exact hs.symm

end Finite412

#print axioms Finite412.nested
#print axioms Finite412.plateau
#print axioms Finite412.finiteZero
#print axioms Finite412.sameReturns
#print axioms Finite412.lawOnShortWords
