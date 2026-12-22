import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Local balances for a weighted current, then arithmetic of the normalized
trace of the square given the two signed eigenvalue pairs. The field equations,
orthogonality and spectral restrictions are hypotheses.
-/

namespace Levels
open scoped RealInnerProductSpace

section Current

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

noncomputable def energy (w : ℝ → ℝ) (A B : ℝ → ℝ → V) (s r : ℝ) : ℝ :=
  w r * ((‖A s r‖ ^ 2 + ‖B s r‖ ^ 2) / 2)

noncomputable def flux (w : ℝ → ℝ) (A B : ℝ → ℝ → V) (s r : ℝ) : ℝ :=
  w r * ⟪A s r, B s r⟫

/-- At a differentiable point the commutator K drops out of both balances. -/
theorem balances {w : ℝ → ℝ} {A B : ℝ → ℝ → V} {s r h : ℝ} {Ar Br E K : V}
    (hw : HasDerivAt w (w r * h) r)
    (har : HasDerivAt (A s) Ar r) (hbr : HasDerivAt (B s) Br r)
    (has : HasDerivAt (fun t => A t r) (Br + h • B s r - A s r + E) s)
    (hbs : HasDerivAt (fun t => B t r) (Ar + K) s)
    (hkA : ⟪A s r, K⟫ = 0) (hkB : ⟪B s r, K⟫ = 0) :
    deriv (fun t => energy w A B t r) s =
      deriv (flux w A B s) r - w r * ‖A s r‖ ^ 2 + w r * ⟪A s r, E⟫ ∧
    deriv (fun t => flux w A B t r) s =
      deriv (energy w A B s) r + h * (energy w A B s r - w r * ‖A s r‖ ^ 2) -
      flux w A B s r + w r * ⟪B s r, E⟫ := by
  have es := (((has.norm_sq.add hbs.norm_sq).div_const 2).const_mul (w r)).deriv
  have er := (hw.mul ((har.norm_sq.add hbr.norm_sq).div_const 2)).deriv
  have ps := ((has.inner ℝ hbs).const_mul (w r)).deriv
  have pr := (hw.mul (har.inner ℝ hbr)).deriv
  change deriv (energy w A B s) r = _ at er
  change deriv (flux w A B s) r = _ at pr
  rw [er, pr]
  unfold energy flux
  simp only [Pi.add_apply] at es ⊢
  rw [es, ps]
  simp only [inner_add_left, inner_add_right, inner_sub_left, inner_sub_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_self_eq_norm_sq,
    real_inner_comm (B s r) Ar, real_inner_comm (B s r) Br,
    real_inner_comm (B s r) E, hkA, hkB]
  constructor <;> ring

end Current

/-- Integer label for a pair of traceless two-dimensional blocks. -/
def level (n m : ℤ) : ℤ := 2 * (n ^ 2 + m ^ 2)

/-- If the eigenvalues are ±2n and ±2m, the normalized trace of C² is the label. -/
theorem spectrum (n m : ℤ) :
    ((2 * (n : ℝ)) ^ 2 + (-(2 * (n : ℝ))) ^ 2 +
     (2 * (m : ℝ)) ^ 2 + (-(2 * (m : ℝ))) ^ 2) / 4 = (level n m : ℝ) := by
  norm_num [level]
  ring

theorem zero_iff {n m : ℤ} : level n m = 0 ↔ n = 0 ∧ m = 0 := by
  unfold level
  constructor
  · intro h
    have hn := sq_nonneg n
    have hm := sq_nonneg m
    exact ⟨sq_eq_zero_iff.mp (by omega), sq_eq_zero_iff.mp (by omega)⟩
  · rintro ⟨rfl, rfl⟩
    norm_num

/-- Distinct levels, including zero, are separated by at least two. -/
theorem spacing {n m i j : ℤ} (h : level n m < level i j) :
    level n m + 2 ≤ level i j := by
  unfold level at *
  omega

theorem gap {n m : ℤ} (h : level n m ≠ 0) : 2 ≤ level n m := by
  unfold level at *
  have hn := sq_nonneg n
  have hm := sq_nonneg m
  omega

/-- Restricting both labels to even integers multiplies the floor by four. -/
theorem even_gap {n m : ℤ} (hn : Even n) (hm : Even m) (h : level n m ≠ 0) :
    8 ≤ level n m := by
  obtain ⟨i, rfl⟩ := hn
  obtain ⟨j, rfl⟩ := hm
  have eq : level (i + i) (j + j) = 4 * level i j := by unfold level; ring
  have ne : level i j ≠ 0 := by omega
  have low := gap ne
  omega

/-- Arithmetic sharpness of the two lower bounds. -/
theorem sharp : level 1 0 = 2 ∧ level 2 0 = 8 := by norm_num [level]

end Levels

#print axioms Levels.balances
#print axioms Levels.spectrum
#print axioms Levels.zero_iff
#print axioms Levels.spacing
#print axioms Levels.gap
#print axioms Levels.even_gap
#print axioms Levels.sharp
