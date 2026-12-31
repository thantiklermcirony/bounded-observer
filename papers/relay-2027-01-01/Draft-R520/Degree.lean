import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside520.Degree

variable {K : Type*} [Field K]

/-- The sampled m-th power is a geometric sum with ratio z^m. -/
theorem geometric (z u : K) (n m : ℕ) :
    ∑ j ∈ Finset.range n, (u*z^j)^m = u^m * ∑ j ∈ Finset.range n, (z^m)^j := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm j m]

/-- A frequency whose ratio is nontrivial vanishes on a full cycle. -/
theorem vanish (z u : K) (n m : ℕ) (cycle : z^n = 1) (off : z^m ≠ 1) :
    ∑ j ∈ Finset.range n, (u*z^j)^m = 0 := by
  have root : (z^m)^n = 1 := by
    rw [← pow_mul, Nat.mul_comm, pow_mul, cycle, one_pow]
  rw [geometric, geom_sum_eq off, root, sub_self, zero_div, mul_zero]

theorem agree (z u v : K) (n m : ℕ) (cycle : z^n = 1) (off : z^m ≠ 1) :
    ∑ j ∈ Finset.range n, (u*z^j)^m = ∑ j ∈ Finset.range n, (v*z^j)^m := by
  rw [vanish z u n m cycle off, vanish z v n m cycle off]

/-- At frequency n the offset is retained. -/
theorem survive (z u : K) (n : ℕ) (cycle : z^n = 1) :
    ∑ j ∈ Finset.range n, (u*z^j)^n = (n : K)*u^n := by
  rw [geometric, cycle]
  simp only [one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one, mul_comm]

/-- In arbitrary characteristic the number of samples must remain
nonzero in the field for the two unnormalized sums to differ. -/
theorem distinguish (z u v : K) (n : ℕ) (cycle : z^n = 1) (hn : (n : K) ≠ 0)
    (different : u^n ≠ v^n) :
    ∑ j ∈ Finset.range n, (u*z^j)^n ≠ ∑ j ∈ Finset.range n, (v*z^j)^n := by
  rw [survive z u n cycle, survive z v n cycle]
  exact fun h => different (mul_left_cancel₀ hn h)

/-- For a rotation of exact order n, all polynomial readings of degree
strictly below n agree across offsets, including the constant term. -/
theorem polynomial (z u v : K) (n : ℕ) (cycle : z^n = 1)
    (order : ∀ m, 0 < m → m < n → z^m ≠ 1) (c : ℕ → K) :
    (∑ j ∈ Finset.range n, ∑ m ∈ Finset.range n, c m * (u*z^j)^m) =
    (∑ j ∈ Finset.range n, ∑ m ∈ Finset.range n, c m * (v*z^j)^m) := by
  rw [Finset.sum_comm, Finset.sum_comm (s := Finset.range n) (t := Finset.range n)
    (f := fun j m => c m * (v*z^j)^m)]
  apply Finset.sum_congr rfl
  intro m hm
  by_cases zero : m = 0
  · simp [zero]
  rw [← Finset.mul_sum, ← Finset.mul_sum, agree z u v n m cycle
    (order m (Nat.pos_of_ne_zero zero) (Finset.mem_range.mp hm))]

/-- The exact change at the first surviving degree comes entirely from
the leading coefficient. -/
theorem firstDifference (z u v : K) (n : ℕ) (cycle : z^n = 1)
    (order : ∀ m, 0 < m → m < n → z^m ≠ 1) (c : ℕ → K) :
    (∑ j ∈ Finset.range n, ∑ m ∈ Finset.range (n+1), c m * (u*z^j)^m) -
    (∑ j ∈ Finset.range n, ∑ m ∈ Finset.range (n+1), c m * (v*z^j)^m) =
    (n : K) * c n * (u^n-v^n) := by
  simp only [Finset.sum_range_succ, Finset.sum_add_distrib]
  rw [polynomial z u v n cycle order c, ← Finset.mul_sum, ← Finset.mul_sum,
    survive z u n cycle, survive z v n cycle]
  ring

/-- In characteristic zero the first surviving frequency separates the
offsets whenever their nth powers differ. -/
theorem threshold [CharZero K] (z u v : K) (n : ℕ) (cycle : z^n = 1)
    (order : ∀ m, 0 < m → m < n → z^m ≠ 1) (different : u^n ≠ v^n) :
    (∀ c : ℕ → K,
      (∑ j ∈ Finset.range n, ∑ m ∈ Finset.range n, c m * (u*z^j)^m) =
      (∑ j ∈ Finset.range n, ∑ m ∈ Finset.range n, c m * (v*z^j)^m)) ∧
    (∑ j ∈ Finset.range n, (u*z^j)^n) ≠ (∑ j ∈ Finset.range n, (v*z^j)^n) := by
  have hn : n ≠ 0 := fun h => different (by simp [h])
  exact ⟨polynomial z u v n cycle order,
    distinguish z u v n cycle (Nat.cast_ne_zero.mpr hn) different⟩

end Inside520.Degree

#print axioms Inside520.Degree.geometric
#print axioms Inside520.Degree.vanish
#print axioms Inside520.Degree.agree
#print axioms Inside520.Degree.survive
#print axioms Inside520.Degree.distinguish
#print axioms Inside520.Degree.polynomial
#print axioms Inside520.Degree.firstDifference
#print axioms Inside520.Degree.threshold
