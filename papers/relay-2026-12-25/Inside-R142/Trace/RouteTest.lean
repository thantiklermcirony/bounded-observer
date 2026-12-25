import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace RouteTest
noncomputable section
variable {V F : Type} {E : V → V → Prop} {U : V → V → F → F}

/-- Both the endpoint and the actual internal state of a finite walk. -/
inductive Reach (E : V → V → Prop) (U : V → V → F → F) (o : V) (x : F) :
    ℕ → V → F → Prop
  | start : Reach E U o x 0 o x
  | hop {n : ℕ} {v w : V} {y : F} (p : Reach E U o x n v y) (e : E v w) :
      Reach E U o x (n+1) w (U v w y)

theorem chain {n m : ℕ} {o v w : V} {x y z : F}
    (p : Reach E U o x n v y) (q : Reach E U v y m w z) :
    Reach E U o x (n+m) w z := by
  induction q with
  | start => exact p
  | hop _ e ih => exact .hop ih e

/-- Transport a test state backwards. Coming back to the initial state identifies the test state. -/
theorem pull (symm : ∀ {v w}, E v w → E w v)
    (undo : ∀ {v w}, E v w → ∀ t, U w v (U v w t) = t)
    {n : ℕ} {o v : V} {x y : F} (p : Reach E U o x n v y) (z : F) :
    ∃ a, Reach E U v z n o a ∧ (a = x → z = y) := by
  induction p generalizing z with
  | start => exact ⟨z, .start, fun h => h⟩
  | @hop n v w y _ e ih =>
      obtain ⟨a, path, hit⟩ := ih (U w v z)
      refine ⟨a, ?_, ?_⟩
      · have t : Reach E U w z 1 v (U w v z) := .hop .start (symm e)
        rw [Nat.add_comm]
        exact chain t path
      · intro h
        rw [← hit h, undo (symm e)]

/-- Checking loops of length n+m enforces agreement of two arrivals. -/
theorem closePair (symm : ∀ {v w}, E v w → E w v)
    (undo : ∀ {v w}, E v w → ∀ t, U w v (U v w t) = t)
    {n m : ℕ} {o v : V} {x y z : F}
    (p : Reach E U o x n v y) (q : Reach E U o x m v z)
    (fixed : ∀ a, Reach E U o x (n+m) o a → a=x) : y=z := by
  obtain ⟨a, path, hit⟩ := pull symm undo q y
  exact hit (fixed a (chain p path))

/-- A finite loop test controls arrivals by arbitrarily long walks. -/
theorem allArrivals (symm : ∀ {v w}, E v w → E w v)
    (undo : ∀ {v w}, E v w → ∀ t, U w v (U v w t) = t)
    {R : ℕ} {o : V} {x : F}
    (rep : ∀ v, ∃ n y, n ≤ R ∧ Reach E U o x n v y)
    (fixed : ∀ k, k ≤ 2*R+1 → ∀ a, Reach E U o x k o a → a=x)
    {n : ℕ} {v : V} {y : F} (p : Reach E U o x n v y) :
    ∀ {m z}, m ≤ R → Reach E U o x m v z → y=z := by
  induction p with
  | start =>
      intro m z hm q
      exact (fixed m (by omega) _ q).symm
  | @hop n v w y _ e ih =>
      intro m z hm q
      obtain ⟨k,b,hk,r⟩ := rep v
      rw [ih hk r]
      exact closePair symm undo (.hop r e) q (fixed _ (by omega))

theorem pathIndependent (symm : ∀ {v w}, E v w → E w v)
    (undo : ∀ {v w}, E v w → ∀ t, U w v (U v w t) = t)
    {R : ℕ} {o : V} {x : F}
    (rep : ∀ v, ∃ n y, n ≤ R ∧ Reach E U o x n v y)
    (fixed : ∀ k, k ≤ 2*R+1 → ∀ a, Reach E U o x k o a → a=x)
    {n m : ℕ} {v : V} {y z : F} (p : Reach E U o x n v y) (q : Reach E U o x m v z) :
    y = z := by
  obtain ⟨k,b,hk,r⟩ := rep v
  exact (allArrivals symm undo rep fixed p hk r).trans
    (allArrivals symm undo rep fixed q hk r).symm

end
end RouteTest

#print axioms RouteTest.chain
#print axioms RouteTest.pull
#print axioms RouteTest.closePair
#print axioms RouteTest.allArrivals
#print axioms RouteTest.pathIndependent
