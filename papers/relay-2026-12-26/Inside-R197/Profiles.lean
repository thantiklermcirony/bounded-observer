import Continuation
import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Ring

open Filter Topology
open scoped InnerProductSpace

namespace Profiles

variable {X Y : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    [NormedAddCommGroup Y] [InnerProductSpace ℂ Y]

-- Boundary data. The kernel implication is the ordinary singular-matrix criterion.
structure Boundary (X Y : Type*) [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    [NormedAddCommGroup Y] [InnerProductSpace ℂ Y] (U : Set ℂ) (f : ℂ → ℂ) where
  a : ℕ → ℂ
  L : ℂ
  track : ∀ n, a n ∈ U
  limit : Tendsto (fun n => f (a n)) atTop (𝓝 L)
  A : X →ₗ[ℂ] X
  V : X →ₗ[ℂ] Y
  W : Y →ₗ[ℂ] X
  C : Y →ₗ[ℂ] Y
  M : Y →ₗ[ℂ] Y
  realA : ∀ x, (⟪x,A x⟫_ℂ).im = 0
  realC : ∀ r, (⟪C r,r⟫_ℂ).im = 0
  adj : ∀ x r, ⟪V x,r⟫_ℂ = ⟪x,W r⟫_ℂ
  visible : ∀ x, A x = 0 → V x = 0 → x = 0
  singular : L = 0 → ∃ x d, ¬(x = 0 ∧ d = 0) ∧ A x = W (M d) ∧ d + C (M d) = V x

variable {U : Set ℂ} {f : ℂ → ℂ} {z : ℂ}

theorem cancel (hol : AnalyticOnNhd ℂ f U) (conn : IsPreconnected U) (inside : z ∈ U)
    (band : ∃ᶠ w in 𝓝[≠] z, f w = 0) (B : Boundary X Y U f) :
    ∃ d : Y, d ≠ 0 ∧ (⟪d,B.M d⟫_ℂ).im = 0 := by
  by_contra! h
  exact Continuation.excludes hol conn inside band B.track B.limit B.A B.V B.W B.C B.M
    B.realA B.realC B.adj (fun d h0 => Classical.byContradiction fun n => h d n h0)
    B.visible B.singular

variable {n r k : ℕ}

theorem count (p : Fin n → ℂ) (distinct : Function.Injective p)
    (F : (Fin r × Fin k → ℂ) →ₗ[ℂ] (Fin n → ℂ))
    (rows : ∀ i, ∃ x, F x = (Matrix.vandermonde p).row i) : n ≤ r*k := by
  choose x hx using rows
  have eq : F ∘ x = (Matrix.vandermonde p).row := funext hx
  have ind : LinearIndependent ℂ (F ∘ x) := by
    rw [eq]
    exact Matrix.linearIndependent_rows_of_det_ne_zero (Matrix.det_vandermonde_ne_zero_iff.mpr distinct)
  have dim := (LinearIndependent.of_comp F ind).fintype_card_le_finrank
  simpa only [Module.finrank_pi,Fintype.card_prod,Fintype.card_fin] using dim

theorem needed (hol : AnalyticOnNhd ℂ f U) (conn : IsPreconnected U) (inside : z ∈ U)
    (band : ∃ᶠ w in 𝓝[≠] z, f w = 0)
    (p : Fin 5 → ℂ) (distinct : Function.Injective p)
    (B : Fin 5 → Boundary X Y U f)
    (F : (Fin r × Fin k → ℂ) →ₗ[ℂ] (Fin 5 → ℂ))
    (shape : ∀ i d, d ≠ 0 → (⟪d,(B i).M d⟫_ℂ).im = 0 →
      ∃ x l, l ≠ (0:ℂ) ∧ F x = l • (Matrix.vandermonde p).row i) : 5 ≤ r*k := by
  apply count p distinct F
  intro i
  obtain ⟨d,h,g⟩ := cancel hol conn inside band (B i)
  obtain ⟨x,l,hl,t⟩ := shape i d h g
  exact ⟨l⁻¹ • x,by rw [map_smul,t,smul_smul,inv_mul_cancel₀ hl,one_smul]⟩

theorem constant (size : 5 ≤ r*1) : 5 ≤ r := by simpa using size

theorem affine (size : 5 ≤ r*2) : 3 ≤ r := by omega

end Profiles

#print axioms Profiles.cancel
#print axioms Profiles.count
#print axioms Profiles.needed
#print axioms Profiles.constant
#print axioms Profiles.affine
