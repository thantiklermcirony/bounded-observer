import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside526.Tag

open Finset
variable {I E : Type} [Fintype I] [NormedAddCommGroup E]

theorem marginal [DecidableEq I] (P : I → I → E) (i : I) :
    ‖(∑ j, P i j) - ∑ j, P j i‖ ≤
    (∑ j, if i = j then 0 else ‖P i j‖) + ∑ j, if j = i then 0 else ‖P j i‖ := by
  rw [← sum_sub_distrib, ← sum_add_distrib]
  refine le_trans (norm_sum_le _ _) (sum_le_sum fun j _ => ?_)
  by_cases h : i = j
  · simp [h]
  · simpa [h, Ne.symm h] using norm_sub_le (P i j) (P j i)

theorem edge [DecidableEq I] (P : I → I → E) :
    (∑ i, ‖(∑ j, P i j) - ∑ j, P j i‖) ≤
    2 * ∑ i, ∑ j, if i = j then 0 else ‖P i j‖ := by
  refine le_trans (sum_le_sum fun i _ => marginal P i) ?_
  rw [sum_add_distrib, two_mul]
  exact le_of_eq (congrArg (fun t => (∑ i, ∑ j, if i = j then 0 else ‖P i j‖) + t)
    (sum_comm (f := fun i j => if j = i then 0 else ‖P j i‖)))

theorem chain (X : ℕ → I → E) (e : ℕ → ℝ) (n : ℕ)
    (cost : ∀ j < n, (∑ i, ‖X j i - X (j+1) i‖) ≤ 2*e j) :
    (∑ i, ‖X 0 i - X n i‖) ≤ 2 * ∑ j ∈ range n, e j := by
  induction n with
  | zero => simp
  | succ n ih =>
    have a := ih (fun j H => cost j (Nat.lt_succ_of_lt H))
    have b := cost n (Nat.lt_succ_self n)
    rw [sum_range_succ, mul_add]
    refine le_trans (sum_le_sum fun i _ => norm_sub_le_norm_sub_add_norm_sub
      (X 0 i) (X n i) (X (n+1) i)) ?_
    rw [sum_add_distrib]
    exact add_le_add a b

theorem floor (p q w : ℝ) :
    (p+q)^2 - 4*w^2 = (p-q)^2 + 4*(p*q-w^2) := by
  ring

theorem step (x y d v t : ℝ)
    (relation : x-y = d*(1-x*y)) (visibility : v^2 + d^2 = 1)
    (transverse : t = v*(1-x*y)) :
    (1-x*y-v*t)/2 = d*(x-y)/2 := by
  rw [transverse, show d*(x-y) = d*(d*(1-x*y)) from congrArg (d*·) relation]
  linear_combination (x*y-1)/2 * visibility

theorem increment (x d : ℝ) (pos : 0 < 1 - d*x) :
    x - (x-d)/(1-d*x) = d*(1-x*((x-d)/(1-d*x))) := by
  have aux := div_mul_cancel₀ (x-d) (ne_of_gt pos)
  linear_combination -aux

theorem ends (d z : ℝ) :
    (1-z)/2 + d*(z-(-z))/2 + (1-z)/2 = d + (1-d)*(1-z) := by
  ring

theorem excess (d r : ℝ) (pos : 0 ≤ r) (hd : d ≤ 1) :
    (1-d)*(1-(1-r)/(1+r)) ≤ 2*(1-d)*r := by
  calc
    _ = (2*(1-d)*r)/(1+r) := by field_simp; ring
    _ ≤ _ := div_le_self (by have := sub_nonneg.mpr hd; positivity) (by linarith)

theorem forced (u slack mass : ℝ) (hu : 0 < u) (hm : 0 ≤ mass)
    (bound : u*mass ≤ slack) (tight : slack = 0) : mass = 0 := by
  by_contra h
  have := mul_pos hu (lt_of_le_of_ne hm (Ne.symm h))
  linarith

theorem obstruction (x : ℕ → ℝ) (L : ℕ) (a : x 0 = 1) (b : x L = 0)
    (next : ∀ j < L, x j = 1 → x (j+1) = 1) : False := by
  have aux : ∀ j ≤ L, x j = 1 := by
    intro j
    induction j with
    | zero => exact fun _ => a
    | succ k ih =>
      intro h
      exact next k (by omega) (ih (by omega))
  have := aux L le_rfl
  linarith

end Inside526.Tag

#print axioms Inside526.Tag.marginal
#print axioms Inside526.Tag.edge
#print axioms Inside526.Tag.chain
#print axioms Inside526.Tag.floor
#print axioms Inside526.Tag.step
#print axioms Inside526.Tag.increment
#print axioms Inside526.Tag.ends
#print axioms Inside526.Tag.excess
#print axioms Inside526.Tag.forced
#print axioms Inside526.Tag.obstruction
