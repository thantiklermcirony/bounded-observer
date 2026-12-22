import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Menu
open Finset

-- Apply a rational coordinate with value 0 on 1 and 1 on the irrational turn.
-- The trace argument in the paper supplies the following finite coefficients.
theorem bounded_coordinate {ι : Type} (s : Finset ι) (u v h : ι → ℝ)
    (x : ι → ℝ) (hu : ∀ i ∈ s, 0 ≤ u i ∧ u i ≤ h i)
    (hv : ∀ i ∈ s, 0 ≤ v i ∧ v i ≤ h i) :
    |∑ i ∈ s, (u i - v i)*x i| ≤ ∑ i ∈ s, h i*|x i| := by
  refine le_trans (abs_sum_le_sum_abs _ _) ?_
  refine sum_le_sum (fun i hi => ?_)
  rw [abs_mul]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  obtain ⟨a,b⟩ := hu i hi
  obtain ⟨c,d⟩ := hv i hi
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem menu_obstruction {ι : Type} (s : Finset ι) (h x : ι → ℝ)
    (N : ℕ) (large : (∑ i ∈ s, h i*|x i|) < (N:ℝ))
    (u v : ι → ℝ) (hu : ∀ i ∈ s, 0 ≤ u i ∧ u i ≤ h i)
    (hv : ∀ i ∈ s, 0 ≤ v i ∧ v i ≤ h i)
    (coordinate : (N:ℝ) = ∑ i ∈ s, (u i - v i)*x i) : False := by
  have H := bounded_coordinate s u v h x hu hv
  rw [← coordinate, abs_of_nonneg (Nat.cast_nonneg _)] at H
  exact (not_lt_of_ge H) large

-- Each diagonal offset is cancelled by two reflected pairs and a carry.
theorem five (a t t' z : ℝ) (carry : z = a - t + t') :
    (1+t) + (1-t') + z = 2+a := by linarith

-- The sum of the projection shifts in a forward and reverse sweep.
theorem match_lift (m β r : ℝ) :
    m + β*r - 2*(β/2)*(2+r) = m-2*β := by ring

theorem triple_jump (a b c : ℝ) (p : ℕ)
    (unit : 2*a+b=1) (zero : 2*a^p+b^p=0) :
    a*c + b*c + a*c = c ∧ a^p*c + b^p*c + a^p*c = 0 := by
  constructor
  · rw [show a*c+b*c+a*c = (2*a+b)*c by ring,unit,one_mul]
  · rw [show a^p*c+b^p*c+a^p*c = (2*a^p+b^p)*c by ring,zero,zero_mul]

end Menu
#print axioms Menu.bounded_coordinate
#print axioms Menu.menu_obstruction
#print axioms Menu.five
#print axioms Menu.match_lift
#print axioms Menu.triple_jump
