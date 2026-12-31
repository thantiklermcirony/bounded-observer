import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside526.Plane

open Finset
variable {I : Type} [Fintype I]

theorem pathForm (w : I → I → ℝ) (z l q : I → ℝ) (symm : ∀ i j, w i j = w j i)
    (field : ∀ i, ∑ j, w i j * z j = l i*z i) :
    2*((∑ i, l i * (z i*q i)^2) -
      ∑ i, ∑ j, w i j * (z i*q i) * (z j*q j)) =
      ∑ i, ∑ j, w i j * z i * z j * (q i-q j)^2 := by
  have base : (∑ i, ∑ j, w i j * z i * z j * (q i)^2) =
      ∑ i, l i * (z i*q i)^2 := by
    refine sum_congr rfl fun i _ => ?_
    calc
      _ = (∑ j, w i j*z j) * (z i*q i^2) := by
        rw [sum_mul]
        exact sum_congr rfl fun j _ => by ring
      _ = _ := by rw [field i]; ring
  have rev : (∑ i, ∑ j, w i j * z i * z j * (q j)^2) =
      ∑ i, l i * (z i*q i)^2 := by
    rw [sum_comm, ← base]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [symm j i]; ring
  calc
    _ = ((∑ i, ∑ j, w i j * z i * z j * (q i)^2) +
        ∑ i, ∑ j, w i j * z i * z j * (q j)^2) -
        2*(∑ i, ∑ j, w i j * (z i*q i) * (z j*q j)) := by rw [base,rev]; ring
    _ = _ := by
      simp_rw [← sum_add_distrib, mul_sum, ← sum_sub_distrib]
      exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

theorem codim (Q : (I → ℝ) → ℝ) (x y : I → ℝ) (a b : ℝ)
    (cut : ∀ u v : ℝ, a*u+b*v = 0 → 0 ≤ Q (fun i => u*x i + v*y i))
    (neg : ∀ u v : ℝ, (fun i => u*x i + v*y i) ≠ 0 →
      Q (fun i => u*x i + v*y i) < 0) :
    ∃ u v : ℝ, (u ≠ 0 ∨ v ≠ 0) ∧ (fun i => u*x i + v*y i) = 0 := by
  have van : ∀ u v : ℝ, a*u+b*v = 0 → (fun i => u*x i + v*y i) = 0 := by
    intro u v h
    by_contra hn
    exact (neg u v hn).not_ge (cut u v h)
  by_cases ha : a = 0
  · exact ⟨1,0, Or.inl one_ne_zero, van 1 0 (by simp [ha])⟩
  · exact ⟨-b,a, Or.inr ha, van (-b) a (by ring)⟩

theorem inside (s t w x y : ℝ) (lb : -t ≤ w) (ub : w ≤ t)
    (even : x + t*y ≤ s ∧ x - t*y ≤ s) : x + w*y ≤ s := by
  rcases le_total 0 y with hy | hy
  · exact le_trans (add_le_add_right (mul_le_mul_of_nonneg_right ub hy) _) even.1
  · have hm := mul_le_mul_of_nonpos_right lb hy
    linarith [even.2]

end Inside526.Plane

#print axioms Inside526.Plane.pathForm
#print axioms Inside526.Plane.codim
#print axioms Inside526.Plane.inside
