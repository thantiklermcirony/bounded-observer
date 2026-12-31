import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Inside533.Seed

def hits (x y : Bool × Bool) : ℕ :=
  (if x.1 = y.1 then 1 else 0) + (if x.2 = y.2 then 1 else 0)

def best (u v x : Bool × Bool) : ℕ := max (hits x u) (hits x v)

theorem twoWords (u v : Bool × Bool) :
    best u v (true,true) + best u v (true,false) +
    best u v (false,true) + best u v (false,false) ≤ 6 := by
  rcases u with ⟨a,b⟩
  rcases v with ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem charge (r s : ℝ) (a : 0 ≤ r) (b : r ≤ 1) (e : ℝ)
    (z : 0 ≤ e) (miss : s ≤ 1/2 + e/2) :
    r * (s-1/2) ≤ e/2 := by
  by_cases pos : 0 ≤ s - 1/2
  · have t := mul_le_mul_of_nonneg_right b pos
    linarith
  · have t := mul_nonpos_of_nonneg_of_nonpos a (le_of_not_ge pos)
    linarith

theorem frontier (r : ℝ) : 4*r*(29/36-1/2) > 1 ↔ 9/11 < r := by
  constructor <;> intro h <;> linarith

theorem thinning (r p : ℝ) :
    1/2*(2*r)*p = r*p := by ring

end Inside533.Seed

#print axioms Inside533.Seed.twoWords
#print axioms Inside533.Seed.charge
#print axioms Inside533.Seed.frontier
#print axioms Inside533.Seed.thinning
