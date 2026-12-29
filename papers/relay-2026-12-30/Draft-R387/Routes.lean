import Mathlib
namespace Routes387
open Finset

/-- Twice the deficit in the maximal coherent gain, after phase alignment. -/
theorem gain {ι : Type*} [Fintype ι] (a : ι → ℝ) :
    (∑ i, ∑ j, (a i - a j)^2) =
      2 * ((Fintype.card ι : ℝ) * (∑ i, (a i)^2) - (∑ i, a i)^2) := by
  simp_rw [sub_sq, sum_add_distrib, sum_sub_distrib, ← mul_sum, sum_const,
    card_univ, nsmul_eq_mul, ← sum_mul, ← mul_sum]
  ring

theorem equality {ι : Type*} [Fintype ι] (a : ι → ℝ)
    (sat : (Fintype.card ι : ℝ) * (∑ i, (a i)^2) = (∑ i, a i)^2)
    (x y : ι) : a x = a y := by
  have e := gain a
  rw [sat,sub_self,mul_zero] at e
  have h := (sum_eq_zero_iff_of_nonneg
    (fun i _ => sum_nonneg (fun j _ => sq_nonneg (a i - a j)))).mp e x (mem_univ x)
  have h' := (sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg (a x - a j))).mp h y (mem_univ y)
  nlinarith [sq_nonneg (a x - a y)]

theorem opposite_edges {x y z u : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hu : 0 < u) (square : x*y = z*u) (paths : x*z = y*u) :
    x = u ∧ y = z := by
  have h : (x+u)*(y-z) = 0 := by linarith
  have yz := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (by positivity))
  rw [← yz,mul_comm y] at paths
  exact ⟨mul_right_cancel₀ hy.ne' paths,yz⟩

/-- The lower bound for the weight of an unlocked event. -/
theorem rate_floor {w d d' locked unlocked : ℝ}
    (edge : d - d' = 2*w - locked - unlocked)
    (unit : d - d' = 2) (l : 0 ≤ locked) (u : 0 ≤ unlocked) :
    1 ≤ w := by linarith

/-- The scalar coefficient of the failure vector after a phase pair. -/
theorem amplify (z : ℂ) (cycle : z^2-z+1 = 0) (q : ℝ) :
    1 + (z-1) * (q + z*(1-q)) = z*q := by
  linear_combination (1-(q : ℂ)) * cycle

/-- A balanced sign pattern eliminates the unwanted transition. -/
theorem cancel {ι : Type*} [Fintype ι] (f : ι → ℝ) (p : Equiv.Perm ι)
    (opp : ∀ i, f (p i) = -f i) : ∑ i, f i = 0 := by
  have e := Equiv.sum_comp p f
  simp_rw [opp,sum_neg_distrib] at e
  linarith

end Routes387
#print axioms Routes387.gain
#print axioms Routes387.equality
#print axioms Routes387.opposite_edges
#print axioms Routes387.rate_floor
#print axioms Routes387.amplify
#print axioms Routes387.cancel
