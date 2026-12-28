import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith

/-!
R334. One transmitted bit, two questions and three possible answers.
Labels 0,1,2 are N,O,C. Rows 0,1,2,3 are 00,01,10,11.
A message selects one whole answer string before the question is known.
-/

namespace Full334
open Finset

abbrev Answer := Fin 3 × Fin 3

/-- Columns are N,O,C. Question B exchanges the two middle rows. -/
def r00 (l : Fin 3) : ℤ := if l = 0 then 7 else if l = 1 then 0 else 6
def r01 (l : Fin 3) : ℤ := if l = 0 then 0 else if l = 1 then 9 else 4
def r10 (l : Fin 3) : ℤ := if l = 0 then 4 else if l = 1 then 0 else 5
def r11 (l : Fin 3) : ℤ := if l = 0 then 3 else if l = 1 then 1 else 0

def rewardA (i : Fin 4) (l : Fin 3) : ℤ :=
  if i = 0 then r00 l else if i = 1 then r01 l else if i = 2 then r10 l else r11 l

def rewardB (i : Fin 4) (l : Fin 3) : ℤ :=
  if i = 0 then r00 l else if i = 1 then r10 l else if i = 2 then r01 l else r11 l

def row (i : Fin 4) (x : Answer) : ℤ := rewardA i x.1 + rewardB i x.2

def top (x y : Answer) (i : Fin 4) : ℤ := max (row i x) (row i y)

def envelope (x y : Answer) : ℤ := top x y 0 + top x y 1 + top x y 2 + top x y 3

/-- All 81 ordered pairs. Row maxima allow the best of the 16 encodings. -/
theorem pairs : ∀ a b c d : Fin 3, envelope (a,b) (c,d) ≤ 38 := by
  decide

def total (x y : Answer) (send : Fin 4 → Bool) : ℤ :=
  ∑ i, row i (if send i then y else x)

theorem oneBit (x y : Answer) (send : Fin 4 → Bool) : total x y send ≤ 38 := by
  calc
    _ ≤ ∑ i, top x y i := by
      apply sum_le_sum
      intro i _
      unfold top
      split
      · exact le_max_right _ _
      · exact le_max_left _ _
    _ = envelope x y := Fin.sum_univ_four _
    _ ≤ 38 := pairs x.1 x.2 y.1 y.2

/-- Use OC on 01 and NO elsewhere. Row totals are 7,14,13,4. -/
theorem attained :
    total (0,1) (1,2) (fun i => decide (i = 1)) = 38 := by
  unfold total
  rw [Fin.sum_univ_four]
  decide

/-- Shared randomness independent of the input and question. -/
theorem mixture {ι : Type*} [Fintype ι] (w : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∑ i, w i = 1)
    (x y : ι → Answer) (send : ι → Fin 4 → Bool) :
    ∑ i, w i * (total (x i) (y i) (send i) : ℝ) ≤ 38 := by
  calc
    _ ≤ ∑ i, w i * 38 := by
      apply sum_le_sum
      intro i _
      apply mul_le_mul_of_nonneg_left _ (hw i)
      exact_mod_cast oneBit (x i) (y i) (send i)
    _ = 38 := by rw [← sum_mul,hs,one_mul]

#print axioms pairs
#print axioms oneBit
#print axioms attained
#print axioms mixture

end Full334
