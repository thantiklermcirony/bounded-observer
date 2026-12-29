import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Release405

theorem harmonics (c : ℝ) :
    (1-c^2)*(1-c)^2 =
    5/4-(1+c)/2-c^2-(2*c^2-1)^2/4+(1+(4*c^3-3*c))/2 := by ring

theorem qubitMax (c : ℝ) :
    1/4 + 4/9*((1-c^2)*(1-c)^2) ≤ 1 ∧
      (1/4 + 4/9*((1-c^2)*(1-c)^2) = 1 ↔ c = -1/2) := by
  have h : 1-(1/4 + 4/9*((1-c^2)*(1-c)^2)) =
      (2*c+1)^2*((2*c-3)^2+2)/36 := by ring
  have hp : 0 < (2*c-3)^2+2 := by positivity
  have hm := mul_nonneg (sq_nonneg (2*c+1)) hp.le
  refine ⟨by linarith, ?_⟩
  constructor
  · intro e
    have a : (2*c+1)^2*((2*c-3)^2+2) = 0 := by linarith
    have b := (mul_eq_zero.mp a).resolve_right hp.ne'
    nlinarith [sq_nonneg (2*c+1)]
  · intro e
    rw [e]
    norm_num

theorem mixedCapacity (d p lambda : ℝ) (hd : 0 ≤ d) (hl : lambda ≤ 1)
    (hp : p ≤ d*lambda/4) (pass : 3/4 < p) : 3 < d := by
  linarith [mul_le_mul_of_nonneg_left hl hd]

theorem dimensionException (d : ℕ) (h : 2 ≤ d) (r : d*(d-1) ≤ 2) :
    d = 2 := by
  by_contra e
  have a : 3 ≤ d := by omega
  have b : 2 ≤ d-1 := by omega
  have c := Nat.mul_le_mul a b
  omega

/-- The memory coordinates (u,v) are read by R in the first slot.
    Two calls replace both slots, whatever the initial memory. -/
theorem delayedReturn {Q : Type} (R : Q → Q) (a b c d u v : Q)
    (step : Q → Q × Q → Q × (Q × Q))
    (rule : ∀ x i j, step x (i,j) = (R i,(j,x))) :
    let p := step a (u,v)
    let q := step b p.2
    let r := step c q.2
    let s := step d r.2
    (r.1,s.1,s.2) = (R a,R b,(c,d)) := by
  simp [rule]

end Release405

#print axioms Release405.harmonics
#print axioms Release405.qubitMax
#print axioms Release405.mixedCapacity
#print axioms Release405.dimensionException
#print axioms Release405.delayedReturn
