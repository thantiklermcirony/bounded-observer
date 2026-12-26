import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith

namespace Imitation
open Polynomial Set

noncomputable def correction (q : ℝ[X]) (h : ℝ) : ℝ :=
  h * Real.exp (-h) * (eval h q)^2

theorem positive (q : ℝ[X]) {h : ℝ} (hh : 0 ≤ h) : 0 ≤ correction q h :=
  mul_nonneg (mul_nonneg hh (Real.exp_pos _).le) (sq_nonneg _)

theorem matchList (s : Finset ℝ) (F E S : ℝ → ℝ) :
    ∃ q : ℝ[X],
      (∀ h : ℝ, 0 ≤ h → E h + S h ≤ E h + S h + correction q h) ∧
      ∀ h ∈ s, E h + S h + correction q h =
        E h + S h + h * Real.exp (-h) * (F h)^2 := by
  classical
  refine ⟨Lagrange.interpolate s id F,fun h hh => le_add_of_nonneg_right (positive _ hh),?_⟩
  intro h hh
  have k := Lagrange.eval_interpolate_at_node F (v := id) (Set.injOn_id (s : Set ℝ)) hh
  rw [correction,show eval h (Lagrange.interpolate s id F) = F h from k]

theorem close {δ : ℝ} (h : 0 ≤ δ) (K : ℝ → ℝ)
    (ct : ContinuousOn K (Icc 0 δ)) (pos : 0 ≤ K δ) :
    ∃ x ∈ Icc 0 δ, x + x * K x = δ := by
  have p : ContinuousOn (fun x => x + x*K x) (Icc 0 δ) :=
    continuousOn_id.add (continuousOn_id.mul ct)
  apply intermediate_value_Icc h p
  exact ⟨by simpa using h,by simpa using mul_nonneg h pos⟩

end Imitation

#print axioms Imitation.positive
#print axioms Imitation.matchList
#print axioms Imitation.close
