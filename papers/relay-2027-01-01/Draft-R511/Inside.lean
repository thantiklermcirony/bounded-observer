import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Ring

namespace Inside511

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable (G : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
variable (symm : ∀ x y, G x y = G y x) (pos : ∀ x : V, x ≠ 0 → 0 < G x x)

theorem testSpan (B : Set V) (x z : V) (fit : ∀ b ∈ B, G x b = G z b)
    (y : V) (hy : y ∈ Submodule.span ℝ B) : G x y = G z y := by
  have h : Submodule.span ℝ B ≤ LinearMap.ker (G x - G z) := by
    apply Submodule.span_le.mpr
    intro b hb
    rw [SetLike.mem_coe,LinearMap.mem_ker,LinearMap.sub_apply,fit b hb,sub_self]
  exact sub_eq_zero.mp (show G x y - G z y = 0 from LinearMap.mem_ker.mp (h hy))

include symm in
theorem residual (B : Set V) (x z : V) (fit : ∀ b ∈ B, G x b = G z b)
    (hz : z ∈ Submodule.span ℝ B) :
    G x x - G z z = G (x-z) (x-z) := by
  have h := testSpan G B x z fit z hz
  simp only [map_sub,LinearMap.sub_apply,symm z x,h]
  ring

include symm pos in
theorem exactFit (B : Set V) (x z : V) (fit : ∀ b ∈ B, G x b = G z b)
    (hz : z ∈ Submodule.span ℝ B) (same : G x x = G z z) : x = z := by
  by_contra h
  have k := residual G symm B x z fit hz
  rw [same,sub_self] at k
  exact (pos _ (sub_ne_zero.mpr h)).ne k

theorem spanProduct (B : Set V) (A : V →ₗ[ℝ] V →ₗ[ℝ] V)
    (closed : ∀ x ∈ B, ∀ y ∈ B, A x y ∈ Submodule.span ℝ B)
    (x : V) (hx : x ∈ Submodule.span ℝ B) (y : V) (hy : y ∈ Submodule.span ℝ B) :
    A x y ∈ Submodule.span ℝ B := by
  let S := Submodule.span ℝ B
  have h : S ≤ S.comap (A.flip y) := by
    apply Submodule.span_le.mpr
    intro a ha
    have k : S ≤ S.comap (A a) := Submodule.span_le.mpr (fun b hb => closed a ha b hb)
    exact k hy
  exact h hx

variable {ι : Type*}
inductive Tree (B : Set V) (ι : Type*) where
  | leaf : (b : V) → b ∈ B → Tree B ι
  | join : ι → Tree B ι → Tree B ι → Tree B ι

def read (B : Set V) (A : ι → V →ₗ[ℝ] V →ₗ[ℝ] V) : Tree B ι → V
  | .leaf b _ => b
  | .join i l r => A i (read B A l) (read B A r)

include symm pos in
theorem fourInputs (B : Set V) (A : ι → V →ₗ[ℝ] V →ₗ[ℝ] V) :
    (∀ i, ∀ x ∈ B, ∀ y ∈ B, ∃ z ∈ Submodule.span ℝ B,
      (∀ b ∈ B, G (A i x y) b = G z b) ∧ G (A i x y) (A i x y) = G z z) ↔
    (∀ t : Tree B ι, read B A t ∈ Submodule.span ℝ B) := by
  constructor
  · intro tests t
    have closed (i : ι) (x : V) (hx : x ∈ B) (y : V) (hy : y ∈ B) :
        A i x y ∈ Submodule.span ℝ B := by
      obtain ⟨z,hz,h,k⟩ := tests i x hx y hy
      rw [exactFit G symm pos B _ z h hz k]
      exact hz
    induction t with
    | leaf b hb => exact Submodule.subset_span hb
    | join i l r hl hr => exact spanProduct B (A i) (closed i) _ hl _ hr
  · intro trees i x hx y hy
    exact ⟨A i x y,trees (.join i (.leaf x hx) (.leaf y hy)),fun _ _ => rfl,rfl⟩

end Inside511

#print axioms Inside511.testSpan
#print axioms Inside511.residual
#print axioms Inside511.exactFit
#print axioms Inside511.spanProduct
#print axioms Inside511.fourInputs
