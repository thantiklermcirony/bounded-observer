import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod

/-! Reversible histories, in a finite classical workspace. Distinct symbols
must give distinct reports on reachable states, not on impossible inputs. -/
namespace History
open Function
variable {A R W : Type*} 

def state (start : R → W) (step : ℕ → A → W → W) :
    ℕ → R → ((i : ℕ) → A) → W
  | 0, r, _ => start r
  | n + 1, r, x => step n (x n) (state start step n r x)

theorem reconstruct (start : R → W) (step : ℕ → A → W → W)
    (readout : ℕ → W → A) (N : ℕ)
    (init : Injective start)
    (rev : ∀ n a, Injective (step n a))
    (ok : ∀ n, n < N → ∀ r x, readout n (state start step (n+1) r x) = x n)
    (n : ℕ) (hn : n ≤ N) (r s : R) (x y : ℕ → A)
    (same : state start step n r x = state start step n s y) :
    r = s ∧ ∀ i, i < n → x i = y i := by
  induction n with
  | zero => exact ⟨init same, fun i hi => (Nat.not_lt_zero i hi).elim⟩
  | succ n ih =>
    have last : x n = y n := (ok n hn r x).symm.trans
      ((congrArg (readout n) same).trans (ok n hn s y))
    rw [state, state, last] at same
    have prev := ih (Nat.le_of_succ_le hn) (rev n (y n) same)
    exact ⟨prev.1, fun i h => (Nat.lt_or_eq_of_le (Nat.le_of_lt_succ h)).elim
      (prev.2 i) (fun e => e.symm ▸ last)⟩

theorem capacity [Fintype A] [Fintype R] [Fintype W] [Inhabited A] (start : R → W) (step : ℕ → A → W → W)
    (readout : ℕ → W → A) (N : ℕ)
    (init : Injective start)
    (rev : ∀ n a, Injective (step n a))
    (ok : ∀ n, n < N → ∀ r x, readout n (state start step (n+1) r x) = x n) :
    Fintype.card R * Fintype.card A ^ N ≤ Fintype.card W := by
  let extn (x : Fin N → A) (i : ℕ) : A := if h : i < N then x ⟨i,h⟩ else default
  let last (p : R × (Fin N → A)) := state start step N p.1 (extn p.2)
  have inj : Injective last := by
    intro x y h
    have z := reconstruct start step readout N init rev ok N le_rfl
      x.1 y.1 (extn x.2) (extn y.2) h
    apply Prod.ext z.1
    funext i
    simpa [extn,i.isLt] using z.2 i.val i.isLt
  simpa [Fintype.card_prod, Fintype.card_fun] using Fintype.card_le_of_injective last inj

end History
#print axioms History.reconstruct
#print axioms History.capacity
