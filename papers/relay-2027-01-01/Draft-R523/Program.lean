import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Inside523.Program

open Module
open scoped InnerProductSpace

/-- Matrix form of the overlap identity for two distinct programmed
unitaries. An entry of the cross matrix satisfies c I = d M. -/
theorem incompatible {K I : Type*} [Field K] [DecidableEq I] [Nonempty I]
    (c d : K) (M : I → I → K)
    (overlap : ∀ i j, (if i = j then c else 0) = d * M i j)
    (distinct : ¬ ∃ z : K, ∀ i j, M i j = if i = j then z else 0) : c = 0 := by
  by_cases h : d = 0
  · obtain ⟨i⟩ := ‹Nonempty I›
    simpa [h] using overlap i i
  exfalso
  refine distinct ⟨c / d, ?_⟩
  intro i j
  apply mul_left_cancel₀ h
  rw [← overlap]
  split
  · exact (mul_div_cancel₀ c h).symm
  · exact (mul_zero _).symm

theorem dimension {H P : Type*} [Fintype H] [NormedAddCommGroup P]
    [InnerProductSpace ℂ P] [FiniteDimensional ℂ P]
    (v : H → P) (unit : ∀ a, ‖v a‖ = 1)
    (apart : ∀ a b, a ≠ b → ⟪v a,v b⟫_ℂ = 0) :
    Fintype.card H ≤ finrank ℂ P := by
  have ortho : Orthonormal ℂ v := ⟨unit, fun {a b} h => apart a b h⟩
  exact ortho.linearIndependent.fintype_card_le_finrank

theorem returnGap (m : ℝ) (big : 1 ≤ m) :
    (m+2) / (2*(2*m+1)) < 1 - 2*(2*m-1)/(2*m*(2*m+1)) := by
  have a : 0 < m := by linarith
  have b : 0 < 2*m+1 := by linarith
  rw [lt_sub_iff_add_lt,div_add_div _ _ (by positivity) (by positivity),
    div_lt_iff₀ (by positivity)]
  nlinarith only [show 0 < (2*m+1)*((3*m-2)^2 + 2) by positivity]

end Inside523.Program

#print axioms Inside523.Program.incompatible
#print axioms Inside523.Program.dimension
#print axioms Inside523.Program.returnGap
