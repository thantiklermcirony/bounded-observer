import Reduce
import TraceStep
import Blocks

namespace Inside522.Refinement

open Module

variable {A K M : Type*} [Ring A] [Field K] [CharP K 3]
  [AddCommGroup M] [Module K M] [FiniteDimensional K M]

/-- Main algebraic implication. Apply to matrices in the common integral
basis, a scalar z, and the reduction of those matrices on the residue space. -/
theorem budget (f : A →+* Module.End K M) (z V U B : A) (k n : ℕ) (hn : n = 3^k)
    (central : ∀ x : A, z*x = x*z)
    (cancel : ∀ x y : A, z*x = z*y → x = y)
    (zero : f z = 0) (diff : V-U = z*B)
    (left : U^n = 1) (right : V^n = 1+z) :
    finrank K M = n * finrank K (LinearMap.ker (f U - 1)) ∧ n ∣ finrank K M := by
  have power : V^n - U^n = z := by rw [right, left, add_comm, add_sub_cancel_right]
  have period : (f U)^n = 1 := by rw [← map_pow, left, map_one]
  have trace := Reduce.reduce f z V U B n central cancel zero diff power
  obtain ⟨nil,lower⟩ := TraceStep.trace_step (f U) (f B) k n hn period trace
  exact ⟨Blocks.dimension (f U - 1) n nil lower, Blocks.divides (f U - 1) n nil lower⟩

/-- The residual sector must vanish below the cost of one full block. -/
theorem empty (n q m : ℕ) (div : n ∣ q) (bound : q ≤ m) (small : m < n) :
    q = 0 := by
  by_contra h
  have ge := Nat.le_of_dvd (Nat.pos_of_ne_zero h) div
  omega

theorem activePart (m q n : ℕ) (bound : q ≤ m) (div : n ∣ q) :
    m % n ≤ m - q := by
  have modEq : (m-q) % n = m % n := by
    conv => rhs; rw [← Nat.sub_add_cancel bound, Nat.add_mod, Nat.mod_eq_zero_of_dvd div]
    simp
  rw [← modEq]
  exact Nat.mod_le _ _

theorem fourLevels (q : ℕ) (bound : q ≤ 2) (div : 3 ∣ q) :
    2 - q = 2 := by
  rw [empty 3 q 2 div bound (by decide)]

end Inside522.Refinement

#print axioms Inside522.Refinement.budget
#print axioms Inside522.Refinement.empty
#print axioms Inside522.Refinement.activePart
#print axioms Inside522.Refinement.fourLevels
