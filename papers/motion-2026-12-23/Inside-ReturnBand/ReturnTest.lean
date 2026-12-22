import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

open Finset
namespace ReturnTest

-- Separating the two furthest-left starts when a third phase is present.
theorem endpoint_factor (u v w r : ℝ) (h : u < v) (k : v < w)
    (span : w-u < 1) (j : 1 ≤ r) :
    0 < r^2 - (w-u)^2 ∧ r^2 - (w-u)^2 < r^2 - (w-v)^2 := by
  constructor
  · nlinarith
  · nlinarith

theorem first_pair {ι : Type} (s : Finset ι) (ne : s.Nonempty)
    (value : ι → ℝ) (u v : ℝ) (h : u < v)
    (k : ∀ i ∈ s, v < value i) (span : ∀ i ∈ s, value i - u < 1)
    (gap : ι → ℝ) (j : ∀ i ∈ s, 1 ≤ gap i) (common : ℝ) (hc : 0 < common) :
    common * ∏ i ∈ s, ((gap i)^2 - (value i-u)^2) <
    common * ∏ i ∈ s, ((gap i)^2 - (value i-v)^2) := by
  apply mul_lt_mul_of_pos_left _ hc
  have step := fun i hi => endpoint_factor u v (value i) (gap i) h (k i hi) (span i hi) (j i hi)
  apply prod_lt_prod₀
  · exact fun i hi => (step i hi).1
  · exact fun i hi => (step i hi).2.le
  · obtain ⟨i,hi⟩ := ne
    exact ⟨i,hi,(step i hi).2⟩

-- In the ratio spectrum the identity and g already occur. Any two-copy product
-- in that same pair forces g to square to the identity.
theorem two_copies {G : Type} [Group G] (g : G) (h : g*g = 1 ∨ g*g = g) :
    g*g = 1 := by
  rcases h with h|h
  · exact h
  · have hg : g = 1 := mul_left_cancel (h.trans (mul_one g).symm)
    simp [hg]

theorem projective_group {G : Type} [Group G] (h : ∀ a : G, a*a=1) (a b : G) :
    a*b=b*a := by
  have inv : ∀ g : G, g⁻¹=g := fun g => inv_eq_of_mul_eq_one_right (h g)
  calc
    a*b = (a*b)⁻¹ := (inv _).symm
    _ = b⁻¹ * a⁻¹ := mul_inv_rev _ _
    _ = b*a := by rw [inv,inv]

-- A calibration condition after the dual polynomials and rounding estimates.
theorem amplitude_band (x y : ℝ) (re : |x+12/49| ≤ 10001/500000)
    (im : |y| ≤ 1/2000) :
    5057/100000 < x^2+y^2 ∧ x^2+y^2 < 7018/100000 := by
  obtain ⟨a,b⟩ := abs_le.mp re
  obtain ⟨c,d⟩ := abs_le.mp im
  have e : y^2 ≤ (1/2000:ℝ)^2 := by nlinarith
  constructor <;> nlinarith [sq_nonneg y]

end ReturnTest
#print axioms ReturnTest.endpoint_factor
#print axioms ReturnTest.first_pair
#print axioms ReturnTest.two_copies
#print axioms ReturnTest.projective_group
#print axioms ReturnTest.amplitude_band

