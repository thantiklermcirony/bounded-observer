import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic

namespace Loss490

theorem join (d x m e y n : ℝ) (hm : 0 ≤ m) (hn : 0 ≤ n)
    (h : d^2+x^2 ≤ m^2) (g : e^2+y^2 ≤ n^2) :
    (d+e)^2+(x+y)^2 ≤ (m+n)^2 := by
  have h1 : (d*e+x*y)^2 ≤ (m*n)^2 := by
    nlinarith [mul_le_mul_of_nonneg_right h (show 0 ≤ e^2+y^2 by nlinarith [sq_nonneg e,sq_nonneg y]),
      mul_le_mul_of_nonneg_left g (sq_nonneg m),sq_nonneg (d*y-x*e)]
  have h2 : d*e+x*y ≤ m*n := by
    by_contra! u
    nlinarith [mul_nonneg hm hn]
  nlinarith

theorem aggregate {α : Type} (t : Finset α) (d x m : α → ℝ)
    (hm : ∀ i ∈ t, 0 ≤ m i)
    (h : ∀ i ∈ t, (d i)^2+(x i)^2 ≤ (m i)^2) :
    (∑ i ∈ t, d i)^2+(∑ i ∈ t, x i)^2 ≤ (∑ i ∈ t, m i)^2 := by
  classical
  induction t using Finset.induction_on with
  | empty => simp
  | @insert a t ha ih =>
    have pos : ∀ i ∈ t, 0 ≤ m i :=
      fun i hi => hm i (Finset.mem_insert_of_mem hi)
    simp only [Finset.sum_insert ha]
    exact join _ _ _ _ _ _ (hm a (Finset.mem_insert_self _ _))
      (Finset.sum_nonneg pos) (h a (Finset.mem_insert_self _ _))
      (ih pos (fun i hi => h i (Finset.mem_insert_of_mem hi)))

theorem deficit (d x : ℝ) (h : d^2+x^2 ≤ 1) :
    x^2 ≤ 2*(1-d) := by
  nlinarith [sq_nonneg (d-1)]

theorem sector (m d c : ℝ) (hm : 0 < m) (hd : 0 ≤ d)
    (h : d^2+c^2=m^2) : c^2/2 ≤ m*(m-d) ∧ m*(m-d) ≤ c^2 := by
  have e : d ≤ m := by nlinarith [sq_nonneg c]
  constructor
  · nlinarith [sq_nonneg (m-d)]
  · nlinarith [mul_nonneg hd (sub_nonneg.mpr e)]

end Loss490

#print axioms Loss490.join
#print axioms Loss490.aggregate
#print axioms Loss490.deficit
#print axioms Loss490.sector
