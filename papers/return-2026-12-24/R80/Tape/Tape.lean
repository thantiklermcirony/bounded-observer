import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite extraction and resource bounds. The construction of the selector
   matrices is replayed in check.py. The physical reduction is in the note. -/
namespace Tape
open Matrix Finset
noncomputable section

section Extraction
variable {Y S D B : Type*} [Fintype Y] [DecidableEq Y] [DecidableEq S]
  [Fintype D] [DecidableEq D] [Fintype B]

theorem selectOne (C : Y → Matrix S S ℂ) (L : Matrix S S ℂ →ₗ[ℂ] ℂ)
    (tag : Y) (pick : ∀ y, L (C y) = if y = tag then 1 else 0)
    (unit : L 1 = 1) (g : Y → ℂ) (d : ℂ)
    (gram : ∑ y, g y • C y = d • (1 : Matrix S S ℂ)) :
    g tag = d := by
  have h := congrArg L gram
  simpa [map_sum, pick, unit] using h

theorem leftInverseBound (A : Matrix D B ℂ) (V : Matrix B D ℂ)
    (inv : A * V = 1) : Fintype.card D ≤ Fintype.card B := by
  have h := Matrix.rank_mul_le_right A V
  rw [inv, Matrix.rank_one] at h
  exact h.trans (Matrix.rank_le_card_height V)

theorem storageBound (C : Y → Matrix S S ℂ) (L : Matrix S S ℂ →ₗ[ℂ] ℂ)
    (tag : Y) (pick : ∀ y, L (C y) = if y = tag then 1 else 0)
    (unit : L 1 = 1) (V : Y → Matrix B D ℂ)
    (gram : ∀ d e, ∑ y, ((V y)ᴴ * V y) d e • C y =
        (1 : Matrix D D ℂ) d e • (1 : Matrix S S ℂ)) :
    Fintype.card D ≤ Fintype.card B := by
  apply leftInverseBound (V tag)ᴴ (V tag)
  ext d e
  exact selectOne C L tag pick unit (fun y => ((V y)ᴴ * V y) d e)
    ((1 : Matrix D D ℂ) d e) (gram d e)

-- The relaxed selector stacks multiple selected hidden vectors.
theorem stackedBound {K : Type*} [Fintype K] (A : Matrix D (K × B) ℂ)
    (V : Matrix (K × B) D ℂ) (inv : A * V = 1) :
    Fintype.card D ≤ Fintype.card K * Fintype.card B := by
  simpa only [Fintype.card_prod] using leftInverseBound A V inv

end Extraction

theorem storageError (capacity words success : ℝ)
    (p : 0 < words) (bound : words * success ≤ capacity) :
    1 - capacity / words ≤ 1 - success := by
  have h := (le_div_iff₀ p).2 (by rw [mul_comm]; exact bound : success * words ≤ capacity)
  linarith

-- U preserves the two adjacent total energies. Diagonal X terms vanish.
theorem recovery (f₀ f₁ cross prob good : ℝ)
    (p : 2 * prob = f₀ + f₁)
    (g : 2 * good = prob + cross)
    (overlap : cross ≤ Real.sqrt f₀ * Real.sqrt f₁) :
    (f₀ + f₁ - 2 * Real.sqrt f₀ * Real.sqrt f₁) / 4 ≤ prob - good := by
  linarith

theorem lossIdentity (f₀ f₁ : ℝ) (a : 0 ≤ f₀) (b : 0 ≤ f₁) :
    f₀ + f₁ - 2 * Real.sqrt f₀ * Real.sqrt f₁ =
    (Real.sqrt f₀ - Real.sqrt f₁)^2 := by
  rw [sub_sq, Real.sq_sqrt a, Real.sq_sqrt b]
  ring

theorem irreversible (f₀ f₁ : ℝ) (a : 0 ≤ f₀) (b : 0 ≤ f₁) (ne : f₀ ≠ f₁) :
    0 < f₀ + f₁ - 2 * Real.sqrt f₀ * Real.sqrt f₁ := by
  rw [lossIdentity f₀ f₁ a b]
  apply sq_pos_of_ne_zero
  intro h
  apply ne
  calc f₀ = (Real.sqrt f₀)^2 := (Real.sq_sqrt a).symm
       _ = (Real.sqrt f₁)^2 := by rw [sub_eq_zero.mp h]
       _ = f₁ := Real.sq_sqrt b

theorem heat (betaQ S S' I D : ℝ)
    (balance : betaQ = S - S' + I + D) (mi : 0 ≤ I) (rel : 0 ≤ D) :
    S - S' ≤ betaQ := by linarith

#print axioms selectOne
#print axioms leftInverseBound
#print axioms storageBound
#print axioms stackedBound
#print axioms storageError
#print axioms recovery
#print axioms lossIdentity
#print axioms irreversible
#print axioms heat
end
end Tape
