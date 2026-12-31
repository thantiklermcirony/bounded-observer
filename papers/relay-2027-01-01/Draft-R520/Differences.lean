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

namespace Inside520.Differences

/-- Convert the alternating binomial sum to mathlib's forward difference
convention, with an arbitrary starting point. -/
theorem stencil (n : ℕ) (f : ℝ → ℝ) (x : ℝ) :
    ∑ j ∈ Finset.range (n+1), (-1 : ℝ)^j * (n.choose j : ℝ) * f (x+j) =
      (-1 : ℝ)^n * (fwdDiff 1)^[n] f x := by
  rw [fwdDiff_iter_eq_sum_shift, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j hj
  have lt := Finset.mem_range.mp hj
  have sign : (-1 : ℝ)^n * (-1 : ℝ)^(n-j) = (-1 : ℝ)^j := by
    rw [← pow_add, show n + (n-j) = j + 2*(n-j) by omega, pow_add, pow_mul]
    norm_num
  rw [zsmul_eq_mul, Int.cast_mul, Int.cast_pow, Int.cast_neg, Int.cast_one,
    Int.cast_natCast, nsmul_eq_mul, mul_one, ← mul_assoc, ← mul_assoc, sign]

/-- Every ordinary moment strictly below n cancels. -/
theorem lower (n m : ℕ) (lt : m < n) :
    ∑ j ∈ Finset.range (n+1), (-1 : ℝ)^j * (n.choose j : ℝ) * (j : ℝ)^m = 0 := by
  simpa only [zero_add, fwdDiff_iter_pow_eq_zero_of_lt lt, Pi.zero_apply, mul_zero]
    using stencil n (fun x => x^m) 0

/-- The first surviving moment is exactly the signed factorial. -/
theorem first (n : ℕ) :
    ∑ j ∈ Finset.range (n+1), (-1 : ℝ)^j * (n.choose j : ℝ) * (j : ℝ)^n =
      (-1 : ℝ)^n * (n.factorial : ℝ) := by
  simpa only [zero_add, fwdDiff_iter_eq_factorial, Pi.natCast_apply]
    using stencil n (fun x => x^n) 0

theorem polynomial (n : ℕ) (P : Polynomial ℝ) (lt : P.natDegree < n) (x : ℝ) :
    ∑ j ∈ Finset.range (n+1), (-1 : ℝ)^j * (n.choose j : ℝ) * P.eval (x+j) = 0 := by
  rw [stencil n P.eval x, Polynomial.fwdDiff_iter_eq_zero_of_degree_lt lt, Pi.zero_apply, mul_zero]

theorem leading (P : Polynomial ℝ) (x : ℝ) :
    ∑ j ∈ Finset.range (P.natDegree+1),
      (-1 : ℝ)^j * (P.natDegree.choose j : ℝ) * P.eval (x+j) =
      (-1 : ℝ)^P.natDegree * (P.leadingCoeff * (P.natDegree.factorial : ℝ)) := by
  rw [stencil P.natDegree P.eval x, P.fwdDiff_iter_degree_eq_factorial, Pi.smul_apply,
    Pi.natCast_apply, smul_eq_mul]

/-- The signs select disjoint supports and both weights are nonnegative. -/
theorem disjoint (n j : ℕ) :
    let p := (1 + (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n
    let q := (1 - (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n
    0 ≤ p ∧ 0 ≤ q ∧ p*q = 0 := by
  dsimp
  rcases Nat.even_or_odd j with even | odd
  · rw [even.neg_one_pow, sub_self, zero_mul, zero_div, mul_zero]
    exact ⟨by positivity, le_rfl, rfl⟩
  · rw [odd.neg_one_pow, add_neg_cancel, zero_mul, zero_div, zero_mul, sub_neg_eq_add]
    exact ⟨le_rfl, by positivity, rfl⟩

/-- The common denominator 2^n normalizes both whenever n is positive. -/
theorem mass (n : ℕ) (pos : 0 < n) (a : ℝ) :
    ∑ j ∈ Finset.range (n+1),
      (1 + a*(-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n = 1 := by
  have h := lower n 0 pos
  simp only [pow_zero, mul_one] at h
  have total : ∑ j ∈ Finset.range (n+1), (n.choose j : ℝ) = 2^n := by
    simpa only [one_pow, one_mul, one_add_one_eq_two] using (add_pow (1:ℝ) 1 n).symm
  rw [← Finset.sum_div]
  simp only [add_mul, one_mul, mul_assoc, Finset.sum_add_distrib]
  rw [← Finset.mul_sum, h, mul_zero, add_zero, total, div_self (by positivity)]

/-- Difference in the two normalized readings for any observable. -/
theorem contrast (n : ℕ) (f : ℕ → ℝ) :
    (∑ j ∈ Finset.range (n+1), (1 + (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n * f j) -
    (∑ j ∈ Finset.range (n+1), (1 - (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n * f j) =
      2 / 2^n * ∑ j ∈ Finset.range (n+1), (-1 : ℝ)^j * (n.choose j : ℝ) * f j := by
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem matching (n m : ℕ) (lt : m < n) :
    (∑ j ∈ Finset.range (n+1), (1 + (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n * (j : ℝ)^m) =
    (∑ j ∈ Finset.range (n+1), (1 - (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n * (j : ℝ)^m) := by
  apply sub_eq_zero.mp
  rw [contrast n (fun j => (j : ℝ)^m), lower n m lt, mul_zero]

theorem separate (n : ℕ) :
    (∑ j ∈ Finset.range (n+1), (1 + (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n * (j : ℝ)^n) ≠
    (∑ j ∈ Finset.range (n+1), (1 - (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n * (j : ℝ)^n) := by
  apply sub_ne_zero.mp
  rw [contrast n (fun j => (j : ℝ)^n), first]
  exact mul_ne_zero (by positivity)
    (mul_ne_zero (pow_ne_zero _ (by norm_num)) (Nat.cast_ne_zero.mpr n.factorial_ne_zero))


/-- One pair of distributions, with the same law for every lower degree
reading. The top moment is a direct way to distinguish the distributions. -/
theorem finiteObserver (n : ℕ) (hn : 0 < n) :
    ∃ p q : ℕ → ℝ, (∀ j, 0 ≤ p j ∧ 0 ≤ q j ∧ p j*q j = 0) ∧
      (∑ j ∈ Finset.range (n+1), p j) = 1 ∧
      (∑ j ∈ Finset.range (n+1), q j) = 1 ∧
      (∀ P : Polynomial ℝ, P.natDegree < n →
        (∑ j ∈ Finset.range (n+1), p j * P.eval (j : ℝ)) =
          ∑ j ∈ Finset.range (n+1), q j * P.eval (j : ℝ)) ∧
      (∑ j ∈ Finset.range (n+1), p j * (j : ℝ)^n) ≠
        ∑ j ∈ Finset.range (n+1), q j * (j : ℝ)^n := by
  refine ⟨fun j => (1 + (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n,
    fun j => (1 - (-1 : ℝ)^j) * (n.choose j : ℝ) / 2^n,
    disjoint n, ?_, ?_, ?_, separate n⟩
  · simpa only [one_mul] using mass n hn 1
  · simpa only [neg_one_mul, ← sub_eq_add_neg] using mass n hn (-1)
  · intro P hp
    apply sub_eq_zero.mp
    rw [contrast n (fun j => P.eval (j : ℝ))]
    have h := polynomial n P hp 0
    simp only [zero_add] at h
    rw [h, mul_zero]

end Inside520.Differences

#print axioms Inside520.Differences.stencil
#print axioms Inside520.Differences.lower
#print axioms Inside520.Differences.first
#print axioms Inside520.Differences.polynomial
#print axioms Inside520.Differences.leading
#print axioms Inside520.Differences.disjoint
#print axioms Inside520.Differences.mass
#print axioms Inside520.Differences.contrast
#print axioms Inside520.Differences.matching
#print axioms Inside520.Differences.separate
#print axioms Inside520.Differences.finiteObserver
