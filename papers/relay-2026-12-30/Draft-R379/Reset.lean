import Mathlib

/-! R379. For a square table of normalized bath histories, orthogonal
columns force orthogonal rows. Use the row equation on each entry of
an arbitrary reference matrix. The physical identification of entries
with a tracial experiment remains a premise. -/
namespace Reset379
open Matrix
open scoped BigOperators

variable {B W R : Type*} [Fintype B] [DecidableEq B] [Fintype W]

theorem turn {n : Type*} [Fintype n] [DecidableEq n] (M : Matrix n n ℂ)
    (h : Mᴴ * M = 1) : M * Mᴴ = 1 := by
  exact mul_eq_one_comm.mp h

def rowSum (A : Matrix (B × B) W ℂ) (a b i j : B) : ℂ :=
  ∑ w, A (a,i) w * star (A (b,j) w)

theorem entries (M : Matrix (B × B) (B × B) ℂ) (h : Mᴴ * M = 1)
    (a b i j : B) :
    rowSum M a b i j = if a = b ∧ i = j then 1 else 0 := by
  have hh := congrArg (fun T : Matrix (B × B) (B × B) ℂ => T (a,i) (b,j)) (turn M h)
  simpa [rowSum, Matrix.mul_apply, Matrix.one_apply, Prod.mk.injEq] using hh

def step (A : Matrix (B × B) W ℂ) (s : ℂ)
    (Y : Matrix (R × B) (R × B) ℂ) (r t : R) (a b : B) : ℂ :=
  s * ∑ i, ∑ j, Y (r,i) (t,j) * rowSum A a b i j

theorem factor (M : Matrix (B × B) (B × B) ℂ) (h : Mᴴ * M = 1)
    (s : ℂ) (Y : Matrix (R × B) (R × B) ℂ) (r t : R) (a b : B) :
    step M s Y r t a b = if a = b then s * ∑ i, Y (r,i) (t,i) else 0 := by
  by_cases he : a = b
  · subst b
    simp [step, entries M h]
  · simp [step, entries M h, he]

theorem preserves (M : Matrix (B × B) (B × B) ℂ) (h : Mᴴ * M = 1)
    (s : ℂ) (hs : (Fintype.card B : ℂ) * s = 1)
    (Y : Matrix (R × B) (R × B) ℂ) (r t : R) :
    ∑ a, step M s Y r t a a = ∑ i, Y (r,i) (t,i) := by
  simp [factor M h, ← mul_assoc, hs]

#print axioms turn
#print axioms entries
#print axioms factor
#print axioms preserves

end Reset379
