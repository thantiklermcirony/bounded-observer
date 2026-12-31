import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside536.Copies
open Finset

theorem pairLoss (a b c : ℝ) (x y : ℝ) (overlap : c ≤ x + y)
    (pos : 0 ≤ c) (left : x^2 ≤ a) (right : y^2 ≤ b) :
    c^2 ≤ 2*(a+b) := by
  nlinarith [sq_nonneg (x-y), mul_nonneg (sub_nonneg.mpr overlap) (show 0 ≤ x+y+c by linarith)]

theorem crossCut (a b : ℕ → ℝ) (m : ℕ) (c : ℝ)
    (h : ∀ i < m, c^2 ≤ 2*(a i + b i)) :
    (m : ℝ)*c^2 ≤ 2*((∑ i ∈ range m, a i)+(∑ i ∈ range m, b i)) := by
  rw [← sum_add_distrib, mul_sum]
  have hh := sum_le_sum (s := range m) (f := fun _ => c^2)
    (g := fun i => 2*(a i + b i)) (fun i hi => h i (mem_range.mp hi))
  simpa using hh

theorem rateBound (m : ℕ) (c cost : ℝ) (a b : ℕ → ℝ)
    (h : ∀ i < m, c^2 ≤ 2*(a i + b i))
    (cap : (∑ i ∈ range m, a i)+(∑ i ∈ range m, b i) ≤ cost) :
    (m : ℝ)*c^2 ≤ 2*cost := by
  linarith [crossCut a b m c h]

theorem finiteWhole (c cost : ℝ) (pos : 0 < c)
    (returns : ∀ T : ℕ, ∃ m > T, (m : ℝ)*c^2 ≤ 2*cost) : False := by
  obtain ⟨T, hT⟩ := exists_nat_gt (2*cost / c^2)
  obtain ⟨m, hm, hc⟩ := returns T
  have hm' : (T : ℝ) < (m : ℝ) := by exact_mod_cast hm
  exact not_lt_of_ge hc ((div_lt_iff₀ (sq_pos_of_pos pos)).mp (hT.trans hm'))

end Inside536.Copies

#print axioms Inside536.Copies.pairLoss
#print axioms Inside536.Copies.crossCut
#print axioms Inside536.Copies.rateBound
#print axioms Inside536.Copies.finiteWhole
