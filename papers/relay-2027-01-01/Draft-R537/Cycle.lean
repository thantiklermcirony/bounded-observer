import InsideKernel.Law
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open scoped RealInnerProductSpace
open Finset

namespace Inside537.Loop

variable {X : Type*}

def steps (a b c d : Equiv.Perm X) (p : Fin 8 × X) : Fin 8 × X :=
  if p.1 = 0 then (1, a p.2) else
  if p.1 = 1 then (2, b p.2) else
  if p.1 = 2 then (3, c p.2) else
  if p.1 = 3 then (4, d p.2) else
  if p.1 = 4 then (5, d.symm p.2) else
  if p.1 = 5 then (6, c.symm p.2) else
  if p.1 = 6 then (7, b.symm p.2) else (0, a.symm p.2)

theorem peak (a b c d : Equiv.Perm X) (x : X) :
    (steps a b c d)^[4] (0,x) = (4, d (c (b (a x)))) := by
  rfl

set_option maxHeartbeats 1600000

theorem period (a b c d : Equiv.Perm X) (z : Fin 8 × X) :
    (steps a b c d)^[8] z = z := by
  rcases z with ⟨i,x⟩
  fin_cases i <;> norm_num [Function.iterate_succ_apply,steps]

theorem inverseStep (a b c d : Equiv.Perm X) :
    Function.LeftInverse ((steps a b c d)^[7]) (steps a b c d) ∧
    Function.RightInverse ((steps a b c d)^[7]) (steps a b c d) := by
  constructor
  · intro z
    exact period a b c d z
  · intro z
    rw [← Function.iterate_succ_apply' (steps a b c d) 7 z]
    exact period a b c d z

end Inside537.Loop

namespace Inside537.Race

theorem ratio (G r : ℝ → ℝ) (x a : ℝ) (pos : 0 < a)
    (steady : ContinuousOn G (Set.Icc x (x+2*a)))
    (slope : ∀ y ∈ Set.Ioo x (x+2*a), HasDerivAt G (r (G y)/r y) y)
    (win : G x+3*a < G (x+2*a)) :
    ∃ y ∈ Set.Ioo x (x+2*a), 3/2 < r (G y)/r y := by
  have h : x < x+2*a := by linarith
  obtain ⟨y,hy,eq⟩ := exists_hasDerivAt_eq_slope G (fun t => r (G t)/r t) h steady slope
  refine ⟨y,hy,?_⟩
  rw [eq,lt_div_iff₀ (sub_pos.mpr h)]
  linarith

theorem staticOrder (f : ℝ → ℝ) (strict : StrictMono f) (a b x : ℝ)
    (ha : 0 < a) : f (x+2*a+b) < f (x+b+3*a) := by
  apply strict
  linarith

end Inside537.Race

#print axioms Inside537.Loop.peak
#print axioms Inside537.Loop.period
#print axioms Inside537.Loop.inverseStep
#print axioms Inside537.Race.ratio
#print axioms Inside537.Race.staticOrder
