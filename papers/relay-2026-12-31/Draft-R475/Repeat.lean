import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! An arbitrary finite sequence of ideal records. The real Hilbert
space can be the realification of a complex space. States are unnormalized
on the selected branch. The comparison vector evolves without the reads. -/
namespace Repeat475
open scoped RealInnerProductSpace

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

theorem protected_projection (P : H → H) (g y : H)
    (adj : ∀ a b, ⟪a, P b⟫ = ⟪P a, b⟫) (fix : P g = g) :
    ⟪g, P y⟫ = ⟪g, y⟫ := by rw [adj, fix]

theorem overlap_bound (g y : H) (h : ⟪g, y⟫ = ⟪g, g⟫) :
    ‖g‖ ^ 2 ≤ ‖y‖ ^ 2 := by
  have step : 0 ≤ ⟪y-g,y-g⟫ := real_inner_self_nonneg
  rw [inner_sub_left,inner_sub_right,inner_sub_right,real_inner_comm g y,h,
      real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq] at step
  linarith

theorem initial (P : H → H) (x : H)
    (adj : ∀ a b, ⟪a, P b⟫ = ⟪P a, b⟫) (idem : ∀ a, P (P a) = P a) :
    ⟪P x,x⟫ = ⟪P x,P x⟫ := (protected_projection P _ x adj (idem x)).symm

theorem overlap_trace (g y : ℕ → H) (U P : ℕ → H → H)
    (unit : ∀ i a b, ⟪U i a, U i b⟫ = ⟪a,b⟫)
    (adj : ∀ i a b, ⟪a, P i b⟫ = ⟪P i a, b⟫)
    (grow : ∀ i, g (i+1) = U i (g i))
    (readout : ∀ i, y (i+1) = P i (U i (y i)))
    (fixed : ∀ i, P i (g (i+1)) = g (i+1)) (n : ℕ) :
    ⟪g n,y n⟫ = ⟪g 0,y 0⟫ := by
  induction n with
  | zero => rfl
  | succ i ih =>
    rw [readout,protected_projection (P i) _ _ (adj i) (fixed i),grow,unit,ih]

theorem protected_weight (g : ℕ → H) (U : ℕ → H → H)
    (unit : ∀ i a b, ⟪U i a, U i b⟫ = ⟪a,b⟫)
    (grow : ∀ i, g (i+1) = U i (g i)) (n : ℕ) :
    ⟪g n,g n⟫ = ⟪g 0,g 0⟫ := by
  induction n with
  | zero => rfl
  | succ i ih => rw [grow,unit,ih]

theorem all_reads (g y : ℕ → H) (U P : ℕ → H → H)
    (unit : ∀ i a b, ⟪U i a, U i b⟫ = ⟪a,b⟫)
    (adj : ∀ i a b, ⟪a, P i b⟫ = ⟪P i a, b⟫)
    (grow : ∀ i, g (i+1) = U i (g i))
    (readout : ∀ i, y (i+1) = P i (U i (y i)))
    (fixed : ∀ i, P i (g (i+1)) = g (i+1))
    (base : ⟪g 0,y 0⟫ = ⟪g 0,g 0⟫) (n : ℕ) :
    ‖g 0‖ ^ 2 ≤ ‖y n‖ ^ 2 := by
  have a := overlap_trace g y U P unit adj grow readout fixed n
  have b := protected_weight g U unit grow n
  have c := overlap_bound (g n) (y n) (a.trans (base.trans b.symm))
  rw [real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq] at b
  exact b.symm.le.trans c

theorem project_both (α β : ℝ) : ((α+β)/2)^2 + ((α-β)/2)^2 = (α^2+β^2)/2 := by
  ring

theorem projected_drift (d p m : ℝ) (a : p ≤ d) (b : m ≤ d) :
    (p+m)/2 ≤ d := by linarith

theorem phase_unit : (29468 : ℤ)^2 + 8085^2 = 30557^2 := by decide

theorem interval : 16512 - 16256 + 1 = (257 : ℕ) ∧
    23168 - 22912 + 1 = (257 : ℕ) := by decide

end Repeat475

#print axioms Repeat475.protected_projection
#print axioms Repeat475.overlap_bound
#print axioms Repeat475.initial
#print axioms Repeat475.overlap_trace
#print axioms Repeat475.protected_weight
#print axioms Repeat475.all_reads
#print axioms Repeat475.project_both
#print axioms Repeat475.projected_drift
#print axioms Repeat475.phase_unit
#print axioms Repeat475.interval
