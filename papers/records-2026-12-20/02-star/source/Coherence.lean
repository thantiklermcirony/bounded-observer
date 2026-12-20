import Mathlib

/-!
Two cells in the invariant span of |20> and |02>. On this span the
occupation cost is g times the identity and the full swap interchanges
the basis vectors. In the open span |01>, |10> use g = 0 instead.
-/
namespace Coherence
open Matrix

abbrev Pair := Matrix (Fin 2) (Fin 2) ℝ

noncomputable def rho (s : ℝ) : Pair := !![1/2, s/2; s/2, 1/2]
def h (g J : ℝ) : Pair := !![g, J; J, g]
def swap : Pair := !![0, 1; 1, 0]

theorem pure {s : ℝ} (hs : s ^ 2 = 1) :
    (rho s)ᵀ = rho s ∧ rho s * rho s = rho s ∧ trace (rho s) = 1 := by
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;> rfl
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [rho, Matrix.mul_apply, Fin.sum_univ_two] <;> nlinarith
  · norm_num [rho, Matrix.trace, Fin.sum_univ_two]

theorem same_diagonal (s t : ℝ) : (rho s).diag = (rho t).diag := by
  funext i
  fin_cases i <;> rfl

theorem energy (g J s : ℝ) : trace (rho s * h g J) = g + J * s := by
  norm_num [rho, h, Matrix.trace, Matrix.mul_apply, Fin.sum_univ_two]
  ring

/-- No function of the common diagonal estimates both energies with
absolute error below the magnitude of the exchange coefficient. -/
theorem obstruction (g J : ℝ) (f : (Fin 2 → ℝ) → ℝ) :
    |J| ≤ max |f (rho 1).diag - trace (rho 1 * h g J)|
              |f (rho (-1)).diag - trace (rho (-1) * h g J)| := by
  rw [energy, energy, same_diagonal (-1) 1]
  generalize f (rho 1).diag = x
  by_contra! hbad
  obtain ⟨ha, hb⟩ := max_lt_iff.mp hbad
  obtain ⟨la, ra⟩ := abs_lt.mp ha
  obtain ⟨lb, rb⟩ := abs_lt.mp hb
  rcases le_total 0 J with hp | hn
  · rw [abs_of_nonneg hp] at la rb
    linarith
  · rw [abs_of_nonpos hn] at lb ra
    linarith

theorem repair (g J : ℝ) (R : Pair) :
    trace (R * h g J) = g * trace R + J * trace (R * swap) := by
  simp [h, swap, Matrix.trace, Matrix.mul_apply, Fin.sum_univ_two]
  ring

#print axioms pure
#print axioms same_diagonal
#print axioms energy
#print axioms obstruction
#print axioms repair
end Coherence
