import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic

namespace Inside522.TraceStep

open Polynomial

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Cancel in the polynomial ring before evaluating at a possibly singular operator. -/
theorem geometric_poly (K : Type*) [Field K] (p k : ℕ) [Fact p.Prime] [CharP K p] :
    (∑ j ∈ Finset.range (p ^ k), (X : K[X]) ^ j) = (X - 1) ^ (p ^ k - 1) := by
  have hn : 1 ≤ p ^ k := Nat.one_le_iff_ne_zero.mpr
    (pow_ne_zero k (Fact.out : p.Prime).ne_zero)
  have hX : (X : K[X]) - 1 ≠ 0 := by
    simpa using (X_sub_C_ne_zero (1 : K))
  apply mul_right_cancel₀ hX
  rw [geom_sum_mul, ← pow_succ, Nat.sub_add_cancel hn, sub_pow_char_pow, one_pow]

variable (R B : Module.End K V)

/-- Evaluation keeps the geometric identity even on the zero vector space. -/
theorem geometric (p k : ℕ) [Fact p.Prime] [CharP K p] :
    (∑ j ∈ Finset.range (p ^ k), R ^ j) = (R - 1) ^ (p ^ k - 1) := by
  have h := congrArg (aeval R) (geometric_poly K p k)
  simpa only [map_sum, map_pow, map_sub, map_one, aeval_X] using h

/-- The trace equation on a fixed vector gives an explicit preimage. -/
theorem fixed_preimage (n : ℕ)
    (trace : (∑ j ∈ Finset.range n, R ^ j * B * R ^ (n - 1 - j)) = 1)
    (x : V) (hx : x ∈ LinearMap.ker (R - 1)) :
    (∑ j ∈ Finset.range n, R ^ j) (B x) = x := by
  change R x - x = 0 at hx
  have fixed : ∀ m : ℕ, (R ^ m) x = x := by
    intro m
    induction m with
    | zero => rfl
    | succ m ih =>
      rw [pow_succ]
      change (R ^ m) (R x) = x
      rw [sub_eq_zero.mp hx, ih]
  calc
    _ = (∑ j ∈ Finset.range n, R ^ j * B * R ^ (n - 1 - j)) x := by
      rw [LinearMap.sum_apply, LinearMap.sum_apply]
      apply Finset.sum_congr rfl
      intro j _
      change (R ^ j) (B x) = (R ^ j) (B ((R ^ (n - 1 - j)) x))
      rw [fixed]
    _ = x := by rw [trace]; rfl

/-- Characteristic three and cyclic order give nilpotence and the trace
equation lifts every fixed vector to the last possible power. -/
theorem trace_step [CharP K 3] (k n : ℕ) (hn : n = 3 ^ k) (period : R ^ n = 1)
    (trace : (∑ j ∈ Finset.range n, R ^ j * B * R ^ (n - 1 - j)) = 1) :
    (R - 1) ^ n = 0 ∧
    LinearMap.ker (R - 1) ≤ LinearMap.range ((R - 1) ^ (n - 1)) := by
  have hp : 1 ≤ n := by rw [hn]; exact Nat.one_le_pow k 3 (by decide)
  have h : (∑ j ∈ Finset.range n, R ^ j) = (R - 1) ^ (n - 1) := by
    rw [hn]
    exact geometric R 3 k
  constructor
  · calc
      _ = (R - 1) ^ (n - 1) * (R - 1) := by rw [← pow_succ, Nat.sub_add_cancel hp]
      _ = 0 := by rw [← h, geom_sum_mul, period, sub_self]
  · intro x hx
    refine ⟨B x, ?_⟩
    rw [← h]
    exact fixed_preimage R B n trace x hx

/-- Nilpotence also supplies the reverse inclusion, with no dimension hypothesis. -/
theorem ker_eq_range [CharP K 3] (k n : ℕ) (hn : n = 3 ^ k) (period : R ^ n = 1)
    (trace : (∑ j ∈ Finset.range n, R ^ j * B * R ^ (n - 1 - j)) = 1) :
    LinearMap.ker (R - 1) = LinearMap.range ((R - 1) ^ (n - 1)) := by
  obtain ⟨nilp, incl⟩ := trace_step R B k n hn period trace
  apply le_antisymm incl
  rintro x ⟨y, rfl⟩
  have hp : 1 ≤ n := by rw [hn]; exact Nat.one_le_pow k 3 (by decide)
  change ((R - 1) * (R - 1) ^ (n - 1)) y = 0
  rw [← pow_succ', Nat.sub_add_cancel hp, nilp]
  rfl

end Inside522.TraceStep

#print axioms Inside522.TraceStep.geometric_poly
#print axioms Inside522.TraceStep.geometric
#print axioms Inside522.TraceStep.fixed_preimage
#print axioms Inside522.TraceStep.trace_step
#print axioms Inside522.TraceStep.ker_eq_range
