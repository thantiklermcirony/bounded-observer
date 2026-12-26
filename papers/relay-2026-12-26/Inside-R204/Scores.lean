import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.LocallyConvex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Filter Topology

namespace Scores
noncomputable section
variable {ι : Type} {S T : Set (ι → ℝ)}

-- Continuous linear payoffs on a product use only finitely many records.
theorem finitePay (f : (ι → ℝ) →L[ℝ] ℝ) :
    ∃ I : Finset ι, ∃ w : ι → ℝ, ∀ x, f x = ∑ i ∈ I, w i * x i := by
  classical
  have op : (f ⁻¹' Set.Iio (1 : ℝ)) ∈ 𝓝 (0 : ι → ℝ) :=
    f.continuous.continuousAt.preimage_mem_nhds (Iio_mem_nhds (by simp))
  rw [nhds_pi] at op
  obtain ⟨I,t,openT,sub⟩ := Filter.mem_pi'.mp op
  have van : ∀ x : ι → ℝ, (∀ i ∈ I, x i = 0) → f x = 0 := by
    intro x hx
    by_contra hn
    have h : (f x)⁻¹ • x ∈ Set.pi (↑I) t := by
      intro i hi
      simpa [hx i hi] using mem_of_mem_nhds (openT i)
    have bound : f ((f x)⁻¹ • x) < 1 := sub h
    rw [map_smul,smul_eq_mul,inv_mul_cancel₀ hn] at bound
    exact lt_irrefl _ bound
  refine ⟨I,fun i => f (Pi.single i (1 : ℝ)),fun x => ?_⟩
  have d := van (x - ∑ i ∈ I, x i • Pi.single i (1 : ℝ)) (by
    intro j hj
    simp [Finset.sum_apply,Pi.single_apply,hj])
  rw [map_sub,map_sum] at d
  exact (sub_eq_zero.mp d).trans (Finset.sum_congr rfl fun i _ => by
    rw [map_smul,smul_eq_mul,mul_comm])

def Covers (S T : Set (ι → ℝ)) : Prop :=
  ∀ (I : Finset ι) (w : ι → ℝ), ∀ x ∈ S, ∃ y ∈ T,
    (∑ i ∈ I, w i * x i) ≤ ∑ i ∈ I, w i * y i

theorem inclusion (conv : Convex ℝ T) (closed : IsClosed T)
    (pay : Covers S T) : S ⊆ T := by
  intro x hx
  by_contra bad
  obtain ⟨f,r,all,gt⟩ := geometric_hahn_banach_closed_point conv closed bad
  obtain ⟨I,w,form⟩ := finitePay f
  obtain ⟨y,hy,h⟩ := pay I w x hx
  rw [← form,← form] at h
  exact (not_lt_of_ge h) (lt_trans (all y hy) gt)

theorem columns (a : Convex ℝ S) (b : IsClosed S)
    (c : Convex ℝ T) (d : IsClosed T) (p : Covers S T) (q : Covers T S) :
    S = T := Set.Subset.antisymm (inclusion c d p) (inclusion a b q)

structure Room (ι E : Type) [AddCommGroup E] [Module ℝ E] where
  effects : Set E
  unit : E
  readout : E →ₗ[ℝ] (ι → ℝ)
  separates : Function.Injective readout
  normalized : readout unit = fun _ => 1
  spans : Submodule.span ℝ effects = ⊤
  mix : Convex ℝ (readout '' effects)
  closed : IsClosed (readout '' effects)

variable {E F : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
def Room.body (A : Room ι E) := A.readout '' A.effects

theorem full (A : Room ι E) :
    Submodule.span ℝ A.body = A.readout.range := by
  unfold Room.body
  rw [← Submodule.map_span,A.spans,Submodule.map_top]

theorem recover (A : Room ι E) (B : Room ι F)
    (p : Covers A.body B.body) (q : Covers B.body A.body) :
    ∃! L : E ≃ₗ[ℝ] F, (∀ x, B.readout (L x) = A.readout x) ∧
      L A.unit = B.unit ∧ (∀ x, x ∈ A.effects ↔ L x ∈ B.effects) := by
  have eq : A.body = B.body := columns A.mix A.closed B.mix B.closed p q
  have re : A.readout.range = B.readout.range := by rw [← full,← full,eq]
  let m := LinearEquiv.ofInjective A.readout A.separates
  let n := LinearEquiv.ofInjective B.readout B.separates
  let t := LinearEquiv.ofEq A.readout.range B.readout.range re
  let L := (m.trans t).trans n.symm
  have preserve : ∀ x, B.readout (L x) = A.readout x := by
    intro x
    change ↑(n (n.symm (t (m x)))) = A.readout x
    rw [n.apply_symm_apply]
    rfl
  refine ⟨L,⟨preserve,?_,?_⟩,?_⟩
  · exact B.separates (by rw [preserve,A.normalized,B.normalized])
  · intro x
    constructor
    · intro hx
      have k : A.readout x ∈ B.body := eq ▸ (show A.readout x ∈ A.body from ⟨x,hx,rfl⟩)
      obtain ⟨y,hy,d⟩ := k
      rwa [B.separates ((preserve x).trans d.symm)]
    · intro hx
      have k : A.readout x ∈ A.body := by
        rw [eq]
        exact ⟨L x,hx,preserve x⟩
      obtain ⟨y,hy,d⟩ := k
      rwa [← A.separates d]
  · rintro K ⟨k,_,_⟩
    exact LinearEquiv.ext (fun x => B.separates ((k x).trans (preserve x).symm))

theorem nested (A : Room ι E) (B : Room ι F) (L : E ≃ₗ[ℝ] F)
    (eq : ∀ x, B.readout (L x) = A.readout x) {X : Set E} {Y : Set F}
    (same : A.readout '' X = B.readout '' Y) : L '' X = Y := by
  apply Set.image_injective.mpr B.separates
  rw [Set.image_image]
  simpa only [eq] using same

end
end Scores

#print axioms Scores.finitePay
#print axioms Scores.inclusion
#print axioms Scores.columns
#print axioms Scores.full
#print axioms Scores.recover
#print axioms Scores.nested
