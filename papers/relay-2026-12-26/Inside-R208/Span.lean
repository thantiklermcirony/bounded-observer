import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.InnerProductSpace.Continuous
import Mathlib.Analysis.Normed.Operator.LinearIsometry
import Mathlib.Topology.Algebra.Module.Basic
import Mathlib.Analysis.Normed.Group.Constructions

namespace Span
open Set
noncomputable section

variable {E F ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F]
variable {x : ι → E} {y : ι → F}

def Total (x : ι → E) : Prop := Dense ((Submodule.span ℂ (Set.range x)) : Set E)

def paired (x : ι → E) (y : ι → F) : Submodule ℂ (E × F) :=
  Submodule.span ℂ (Set.range fun i => (x i,y i))

/-- All finite linear combinations with matching coefficients have equal pairings. -/
theorem product_gram (h : ∀ i j, inner ℂ (x i) (x j) = inner ℂ (y i) (y j))
    {u v : E × F} (hu : u ∈ paired x y) (hv : v ∈ paired x y) :
    inner ℂ u.1 v.1 = inner ℂ u.2 v.2 := by
  unfold paired at hu hv
  induction hu, hv using Submodule.span_induction₂
  · next p q hp hq =>
      obtain ⟨i, rfl⟩ := hp
      obtain ⟨j, rfl⟩ := hq
      exact h i j
  · simp
  · simp
  · next _ _ _ _ _ _ a b => simp only [Prod.fst_add, Prod.snd_add, inner_add_left, a, b]
  · next _ _ _ _ _ _ a b => simp only [Prod.fst_add, Prod.snd_add, inner_add_right, a, b]
  · next _ _ _ _ _ a => simp only [Prod.smul_fst, Prod.smul_snd, inner_smul_left, a]
  · next _ _ _ _ _ a => simp only [Prod.smul_fst, Prod.smul_snd, inner_smul_right, a]

/-- On the closed graph, equality of component norms excludes multivalued limits. -/
theorem same_norm (h : ∀ i j, inner ℂ (x i) (x j) = inner ℂ (y i) (y j))
    {z : E × F} (hz : z ∈ (paired x y).topologicalClosure) : ‖z.1‖ = ‖z.2‖ := by
  have onSpan : Set.EqOn (fun z : E × F => ‖z.1‖) (fun z => ‖z.2‖) (paired x y : Set _) := by
    intro u hu
    change ‖u.1‖ = ‖u.2‖
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    rw [norm_sq_eq_re_inner (𝕜 := ℂ), norm_sq_eq_re_inner (𝕜 := ℂ), product_gram h hu hu]
  exact onSpan.closure continuous_fst.norm continuous_snd.norm hz

def left (h : ∀ i j, inner ℂ (x i) (x j) = inner ℂ (y i) (y j)) :
    (paired x y).topologicalClosure →ₗᵢ[ℂ] E where
  toFun z := z.1.1
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
  norm_map' z := by
    change ‖z.1.1‖ = max ‖z.1.1‖ ‖z.1.2‖
    rw [same_norm h z.property, max_self]

def right (h : ∀ i j, inner ℂ (x i) (x j) = inner ℂ (y i) (y j)) :
    (paired x y).topologicalClosure →ₗᵢ[ℂ] F where
  toFun z := z.1.2
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
  norm_map' z := by
    change ‖z.1.2‖ = max ‖z.1.1‖ ‖z.1.2‖
    rw [same_norm h z.property, max_self]

def gen (x : ι → E) (y : ι → F) (i : ι) : (paired x y).topologicalClosure :=
  ⟨(x i, y i), (paired x y).le_topologicalClosure (Submodule.subset_span ⟨i, rfl⟩)⟩

theorem onto_of_total {Z : Type*} [NormedAddCommGroup Z] [NormedSpace ℂ Z] [CompleteSpace Z]
    (L : Z →ₗᵢ[ℂ] E) (hx : Total x) (mem : ∀ i, ∃ z, L z = x i) : Function.Surjective L := by
  have sp : Submodule.span ℂ (Set.range x) ≤ LinearMap.range L.toLinearMap := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact mem i
  have cl : IsClosed (Set.range L) := L.isometry.isClosedEmbedding.isClosed_range
  intro e
  exact closure_minimal (show (Submodule.span ℂ (Set.range x) : Set E) ⊆ Set.range L from sp)
    cl (hx e)

theorem extension [CompleteSpace E] [CompleteSpace F] (hx : Total x) (hy : Total y)
    (h : ∀ i j, inner ℂ (x i) (x j) = inner ℂ (y i) (y j)) :
    ∃ U : E ≃ₗᵢ[ℂ] F, ∀ i, U (x i) = y i := by
  let A := LinearIsometryEquiv.ofSurjective (left h)
    (onto_of_total (left h) hx (fun i => ⟨gen x y i, rfl⟩))
  let B := LinearIsometryEquiv.ofSurjective (right h)
    (onto_of_total (right h) hy (fun i => ⟨gen x y i, rfl⟩))
  refine ⟨A.symm.trans B, fun i => ?_⟩
  change B (A.symm (A (gen x y i))) = B (gen x y i)
  rw [A.symm_apply_apply]

/-- Readings against a total family separate vectors. -/
theorem separate (hx : Total x) {u v : E}
    (test : ∀ i, inner ℂ (x i) u = inner ℂ (x i) v) : u = v := by
  apply Dense.eq_of_inner_right ℂ hx
  intro z hz
  change z ∈ Submodule.span ℂ (Set.range x) at hz
  induction hz using Submodule.span_induction with
  | mem z hz => obtain ⟨i, rfl⟩ := hz; exact test i
  | zero => simp
  | add _ _ _ _ a b => rw [inner_add_left, inner_add_left, a, b]
  | smul _ _ _ a => rw [inner_smul_left, inner_smul_left, a]

theorem agree (hx : Total x) (L M : E →L[ℂ] F)
    (test : ∀ i, L (x i) = M (x i)) : ∀ z, L z = M z := by
  have onSpan : EqOn L M (Submodule.span ℂ (Set.range x) : Set E) := by
    intro z hz
    change z ∈ Submodule.span ℂ (Set.range x) at hz
    induction hz using Submodule.span_induction with
    | mem z hz => obtain ⟨i, rfl⟩ := hz; exact test i
    | zero => simp
    | add _ _ _ _ a b => rw [map_add, map_add, a, b]
    | smul _ _ _ a => rw [map_smul, map_smul, a]
  exact fun z => onSpan.closure L.continuous M.continuous (hx z)

theorem uniqueness (hx : Total x) (U V : E ≃ₗᵢ[ℂ] F)
    (test : ∀ i, U (x i) = V (x i)) : U = V := by
  ext z
  exact agree hx U.toContinuousLinearEquiv.toContinuousLinearMap
    V.toContinuousLinearEquiv.toContinuousLinearMap test z

theorem action (hx : Total x) (U : E ≃ₗᵢ[ℂ] F) (B : E →L[ℂ] E) (C : F →L[ℂ] F)
    (test : ∀ i, U (B (x i)) = C (U (x i))) : ∀ z, U (B z) = C (U z) := by
  let L := U.toContinuousLinearEquiv.toContinuousLinearMap
  exact agree hx (L.comp B) (C.comp L) test

/-- Equality of all inserted matrix elements is equivalent to intertwining. -/
theorem intertwine (hx : Total x) (hy : Total y) (U : E ≃ₗᵢ[ℂ] F) (hu : ∀ i, U (x i) = y i)
    (B : E →L[ℂ] E) (C : F →L[ℂ] F) :
    (∀ i j, inner ℂ (x i) (B (x j)) = inner ℂ (y i) (C (y j))) ↔
      ∀ z, U (B z) = C (U z) := by
  constructor
  · intro test
    apply action hx U B C
    intro j
    apply separate hy
    intro i
    rw [← hu i, U.inner_map_map, hu i, hu j]
    exact test i j
  · intro act i j
    rw [← hu i, ← hu j, ← act, U.inner_map_map]

/-- No bijection assumption is needed on the index action. -/
theorem relabel (hx : Total x) (U : E ≃ₗᵢ[ℂ] F) (hu : ∀ i, U (x i) = y i)
    (B : E →L[ℂ] E) (C : F →L[ℂ] F) (r : ι → ι)
    (hb : ∀ i, B (x i) = x (r i)) (hc : ∀ i, C (y i) = y (r i)) :
    ∀ z, U (B z) = C (U z) := by
  apply action hx U B C
  intro i
  rw [hb, hu, hu, hc]

/-- One and the same unique unitary identifies all bounded actions whose
    matrix elements agree, and every bounded common relabelling. -/
theorem identification [CompleteSpace E] [CompleteSpace F] (hx : Total x) (hy : Total y)
    (h : ∀ i j, inner ℂ (x i) (x j) = inner ℂ (y i) (y j)) :
    ∃! U : E ≃ₗᵢ[ℂ] F,
      (∀ i, U (x i) = y i) ∧
      (∀ (B : E →L[ℂ] E) (C : F →L[ℂ] F),
        (∀ i j, inner ℂ (x i) (B (x j)) = inner ℂ (y i) (C (y j))) ↔
          ∀ z, U (B z) = C (U z)) ∧
      (∀ (B : E →L[ℂ] E) (C : F →L[ℂ] F) (r : ι → ι),
        (∀ i, B (x i) = x (r i)) → (∀ i, C (y i) = y (r i)) →
          ∀ z, U (B z) = C (U z)) := by
  obtain ⟨U, hu⟩ := extension hx hy h
  refine ⟨U, ⟨hu, intertwine hx hy U hu, relabel hx U hu⟩, ?_⟩
  intro V hv
  exact uniqueness hx V U (fun i => (hv.1 i).trans (hu i).symm)

end
end Span

#print axioms Span.product_gram
#print axioms Span.same_norm
#print axioms Span.onto_of_total
#print axioms Span.extension
#print axioms Span.separate
#print axioms Span.agree
#print axioms Span.uniqueness
#print axioms Span.action
#print axioms Span.intertwine
#print axioms Span.relabel
#print axioms Span.identification
