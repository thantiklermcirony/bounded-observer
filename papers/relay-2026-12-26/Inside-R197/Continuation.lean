import Mathlib.Analysis.Analytic.IsolatedZeros
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

open Filter Topology
open scoped InnerProductSpace

namespace Continuation

theorem boundary {U : Set ℂ} {f : ℂ → ℂ} {z L : ℂ} {a : ℕ → ℂ}
    (hol : AnalyticOnNhd ℂ f U) (conn : IsPreconnected U) (inside : z ∈ U)
    (band : ∃ᶠ w in 𝓝[≠] z, f w = 0) (track : ∀ n, a n ∈ U)
    (limit : Tendsto (fun n => f (a n)) atTop (𝓝 L)) : L = 0 := by
  have h := hol.eqOn_zero_of_preconnected_of_frequently_eq_zero conn inside band
  have e : (fun n => f (a n)) = (fun _ : ℕ => (0 : ℂ)) := funext (fun n => h (track n))
  rw [e] at limit
  exact tendsto_nhds_unique limit tendsto_const_nhds

section
variable {X Y : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    [NormedAddCommGroup Y] [InnerProductSpace ℂ Y]

-- A is the port block minus the proposed energy. M is the outgoing boundary value.
theorem kernel (A : X →ₗ[ℂ] X) (V : X →ₗ[ℂ] Y) (W : Y →ₗ[ℂ] X)
    (C M : Y →ₗ[ℂ] Y)
    (realA : ∀ x, (⟪x,A x⟫_ℂ).im = 0) (realC : ∀ r, (⟪C r,r⟫_ℂ).im = 0)
    (adj : ∀ x r, ⟪V x,r⟫_ℂ = ⟪x,W r⟫_ℂ)
    (openShell : ∀ d, (⟪d,M d⟫_ℂ).im = 0 → d = 0)
    (visible : ∀ x, A x = 0 → V x = 0 → x = 0)
    (x : X) (d : Y) (top : A x = W (M d))
    (bottom : d + C (M d) = V x) : x = 0 ∧ d = 0 := by
  have h := adj x (M d)
  rw [← bottom,inner_add_left,← top] at h
  have hi := congrArg Complex.im h
  rw [Complex.add_im,realC,realA,add_zero] at hi
  have hd := openShell d hi
  subst d
  simp only [map_zero,add_zero] at top bottom
  exact ⟨visible x top bottom.symm,rfl⟩

theorem excludes {U : Set ℂ} {f : ℂ → ℂ} {z L : ℂ} {a : ℕ → ℂ}
    (hol : AnalyticOnNhd ℂ f U) (conn : IsPreconnected U) (inside : z ∈ U)
    (band : ∃ᶠ w in 𝓝[≠] z, f w = 0) (track : ∀ n, a n ∈ U)
    (limit : Tendsto (fun n => f (a n)) atTop (𝓝 L))
    (A : X →ₗ[ℂ] X) (V : X →ₗ[ℂ] Y) (W : Y →ₗ[ℂ] X)
    (C M : Y →ₗ[ℂ] Y)
    (realA : ∀ x, (⟪x,A x⟫_ℂ).im = 0) (realC : ∀ r, (⟪C r,r⟫_ℂ).im = 0)
    (adj : ∀ x r, ⟪V x,r⟫_ℂ = ⟪x,W r⟫_ℂ)
    (openShell : ∀ d, (⟪d,M d⟫_ℂ).im = 0 → d = 0)
    (visible : ∀ x, A x = 0 → V x = 0 → x = 0)
    (singular : L = 0 → ∃ x d, ¬(x = 0 ∧ d = 0) ∧
      A x = W (M d) ∧ d + C (M d) = V x) : False := by
  obtain ⟨x,d,n,u,v⟩ := singular (boundary hol conn inside band track limit)
  exact n (kernel A V W C M realA realC adj openShell visible x d u v)

end
end Continuation

#print axioms Continuation.boundary
#print axioms Continuation.kernel
#print axioms Continuation.excludes
