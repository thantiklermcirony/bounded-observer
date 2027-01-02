import Mathlib

namespace Contact

open Finset

theorem odd_sum (n : ℕ) : ∑ r ∈ range n, (2*r+1) = n^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    ring

theorem coefficient (n : ℕ) (a s d : ℝ) :
    (a/2)*(4*s)^n*d = (2*s)^n * (2:ℝ)^n * (a/2)*d := by
  rw [show (4*s)^n = (2*s)^n * (2:ℝ)^n by rw [← mul_pow]; ring]
  ring

theorem volume (a x b : ℝ) (p : a ≤ x+b) (q : x-b ≤ a) :
    |a-x| ≤ b := by
  rw [abs_le]
  constructor <;> linarith

theorem uniform_five (j : ℝ) :
    ((3:ℝ)/128)/2 * (4*(5*j))^5 * ((1:ℝ)/5)^5 = 12*j^5 := by ring

theorem random_five :
    ((3:ℝ)/8)*120*((1:ℝ)/5)^5 = 0.0144 := by norm_num

end Contact
#print axioms Contact.odd_sum
#print axioms Contact.coefficient
#print axioms Contact.volume
#print axioms Contact.uniform_five
#print axioms Contact.random_five
