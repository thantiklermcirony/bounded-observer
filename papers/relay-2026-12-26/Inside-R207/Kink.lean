import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.TangentCone.Real
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

namespace Kink
open Set
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {D : ℝ → ℝ} {F G : ℝ → E} {s U : Set ℝ} {x : ℝ}

-- Right derivative minus left derivative. Only used where both exist.
def jump (f : ℝ → E) (x : ℝ) : E :=
  derivWithin f (Ici x) x - derivWithin f (Iic x) x

def Corner (D : ℝ → ℝ) (x : ℝ) : Prop :=
  DifferentiableWithinAt ℝ D (Ici x) x ∧
  DifferentiableWithinAt ℝ D (Iic x) x ∧ jump D x ≠ 0

theorem from_slopes {a b : ℝ}
    (right : HasDerivWithinAt D a (Ici x) x)
    (left : HasDerivWithinAt D b (Iic x) x) (ne : a ≠ b) : Corner D x := by
  refine ⟨right.differentiableWithinAt,left.differentiableWithinAt,?_⟩
  rw [jump,right.derivWithin (uniqueDiffWithinAt_Ici x),
    left.derivWithin (uniqueDiffWithinAt_Iic x)]
  exact sub_ne_zero.mpr ne

theorem smooth (h : DifferentiableAt ℝ F x) : jump F x = 0 := by
  rw [jump,h.hasDerivAt.hasDerivWithinAt.derivWithin (uniqueDiffWithinAt_Ici x),
    h.hasDerivAt.hasDerivWithinAt.derivWithin (uniqueDiffWithinAt_Iic x),sub_self]

theorem product (h : Corner D x) (hg : DifferentiableAt ℝ G x) :
    jump (D • G) x = jump D x • G x := by
  have right := h.1.hasDerivWithinAt.smul hg.hasDerivAt.hasDerivWithinAt
  have left := h.2.1.hasDerivWithinAt.smul hg.hasDerivAt.hasDerivWithinAt
  rw [jump,right.derivWithin (uniqueDiffWithinAt_Ici x),
    left.derivWithin (uniqueDiffWithinAt_Iic x),jump,sub_smul]
  abel

theorem vanishing (h : Corner D x) (hg : DifferentiableAt ℝ G x)
    (hdg : DifferentiableAt ℝ (D • G) x) : G x = 0 := by
  have zero := smooth hdg
  rw [product h hg] at zero
  exact (smul_eq_zero.mp zero).resolve_left h.2.2

theorem dense_set (hs : Dense s) (corners : ∀ t ∈ s, Corner D t)
    (cont : Continuous G) (hg : ∀ t ∈ s, DifferentiableAt ℝ G t)
    (hdg : ∀ t ∈ s, DifferentiableAt ℝ (D • G) t) : G = 0 :=
  Continuous.ext_on hs cont continuous_zero
    (fun t ht => vanishing (corners t ht) (hg t ht) (hdg t ht))

theorem relative (incl : s ⊆ U) (hs : U ⊆ closure s)
    (corners : ∀ t ∈ s, Corner D t)
    (cont : ContinuousOn G U) (hg : ∀ t ∈ s, DifferentiableAt ℝ G t)
    (hdg : ∀ t ∈ s, DifferentiableAt ℝ (D • G) t) : EqOn G 0 U :=
  Set.EqOn.of_subset_closure
    (fun t ht => vanishing (corners t ht) (hg t ht) (hdg t ht))
    cont continuousOn_const incl hs

theorem residual (h : Corner D x) (hf : DifferentiableAt ℝ F x)
    (hg : DifferentiableAt ℝ G x) :
    jump (F - D • G) x = -(jump D x) • G x := by
  have right := hf.hasDerivAt.hasDerivWithinAt.sub
    (h.1.hasDerivWithinAt.smul hg.hasDerivAt.hasDerivWithinAt)
  have left := hf.hasDerivAt.hasDerivWithinAt.sub
    (h.2.1.hasDerivWithinAt.smul hg.hasDerivAt.hasDerivWithinAt)
  rw [jump,right.derivWithin (uniqueDiffWithinAt_Ici x),
    left.derivWithin (uniqueDiffWithinAt_Iic x),neg_smul,jump,sub_smul]
  abel

theorem recover (h : Corner D x) (hf : DifferentiableAt ℝ F x)
    (hg : DifferentiableAt ℝ G x) :
    (-(jump D x))⁻¹ • jump (F - D • G) x = G x := by
  rw [residual h hf hg,inv_smul_smul₀ (neg_ne_zero.mpr h.2.2)]

end
end Kink

#print axioms Kink.from_slopes
#print axioms Kink.smooth
#print axioms Kink.product
#print axioms Kink.vanishing
#print axioms Kink.dense_set
#print axioms Kink.relative
#print axioms Kink.residual
#print axioms Kink.recover
