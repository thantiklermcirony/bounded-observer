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

namespace Inside521.Totals

open Polynomial

variable {ι : Type*} [Fintype ι]

/-- Successive differences in the record count remove the constant one.
This identity is independent of the form of the increment. -/
theorem differences (w x : ι → ℝ) (k : ℕ)
    (observed : ∀ j ≤ k, ∑ i, w i * (1 + x i)^j = 0)
    (l j : ℕ) (bound : j+l ≤ k) :
    ∑ i, w i * (x i)^l * (1 + x i)^j = 0 := by
  induction l generalizing j with
  | zero => simpa using observed j bound
  | succ l ih =>
    have h₁ := ih (j+1) (by omega)
    have h₀ := ih j (by omega)
    calc
      _ = (∑ i, w i * (x i)^l * (1 + x i)^(j+1)) -
          (∑ i, w i * (x i)^l * (1 + x i)^j) := by
        rw [← Finset.sum_sub_distrib]
        apply Finset.sum_congr rfl
        intro i _
        ring
      _ = 0 := by rw [h₁, h₀, sub_self]

/-- If all powers are shifted by the same exponent, evaluating at all t
still determines every coefficient. No division at zero is necessary. -/
theorem coefficients (n : ℕ) (c : ℕ → ℝ)
    (vanish : ∀ t : ℝ, ∑ j ∈ Finset.range (n+1), c j * t^(n+j) = 0)
    (r : ℕ) (hr : r ≤ n) : c r = 0 := by
  have eq : (∑ j ∈ Finset.range (n+1), C (c j) * X^(n+j)) = 0 := by
    apply Polynomial.funext
    intro t
    simp only [eval_finsetSum, eval_mul, eval_C, eval_pow, eval_X, eval_zero]
    exact vanish t
  have h := congrArg (fun P : Polynomial ℝ => P.coeff (n+r)) eq
  change (∑ j ∈ Finset.range (n+1), C (c j) * X^(n+j)).coeff (n+r) = (0 : Polynomial ℝ).coeff (n+r) at h
  rw [finsetSum_coeff, coeff_zero, Finset.sum_eq_single r] at h
  · simpa only [coeff_C_mul, coeff_X_pow, ite_true, mul_one] using h
  · intro j _ ne
    rw [coeff_C_mul, coeff_X_pow, ite_eq_right (by omega), mul_zero]
  · intro absent
    exact False.elim (absent (Finset.mem_range.mpr (Nat.lt_succ_of_le hr)))

variable (w a b : ι → ℝ) (k : ℕ)
    (histograms : ∀ j ≤ k, ∀ t : ℝ, ∑ i, w i * (1 + t*(a i + t*b i))^j = 0)

include histograms

/-- The shifted binomial expansion separates every mixed moment up to
total degree k, even for signed weights. -/
theorem mixed (n r : ℕ) (hn : n ≤ k) (hr : r ≤ n) :
    ∑ i, w i * (a i)^(n-r) * (b i)^r = 0 := by
  let c := fun j : ℕ => (n.choose j : ℝ) * ∑ i, w i * (a i)^(n-j) * (b i)^j
  have vanish (t : ℝ) : ∑ j ∈ Finset.range (n+1), c j * t^(n+j) = 0 := by
    have h := differences w (fun i => t * (a i + t*b i)) k
      (fun j hj => histograms j hj t) n 0 (by omega)
    simp only [pow_zero, mul_one] at h
    rw [← h]
    unfold c
    simp only [Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    rw [mul_pow, add_comm (a i), add_pow]
    simp only [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [pow_add, mul_pow]
    ring
  have result := coefficients n c vanish r hr
  have pos : (n.choose r : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.choose_pos hr).ne'
  exact (mul_eq_zero.mp result).resolve_left pos

/-- Recovery of the requested pure marginal moment at the top degree. -/
theorem marginal : ∑ i, w i * (a i)^k = 0 := by
  simpa only [Nat.sub_zero, pow_zero, mul_one] using
    mixed w a b k histograms k 0 le_rfl (Nat.zero_le _)

omit histograms in
/-- The tested histograms and the full triangular array of mixed moments
carry exactly the same equality information at a fixed budget. -/
theorem equivalent :
    (∀ j ≤ k, ∀ t : ℝ, ∑ i, w i * (1 + t*(a i + t*b i))^j = 0) ↔
    (∀ n ≤ k, ∀ r ≤ n, ∑ i, w i * (a i)^(n-r) * (b i)^r = 0) := by
  constructor
  · exact fun h n hn r hr => mixed w a b k h n r hn hr
  intro h j hj t
  have power (n : ℕ) (hn : n ≤ k) : ∑ i, w i * (t*(a i+t*b i))^n = 0 := by
    calc
      _ = ∑ r ∈ Finset.range (n+1), t^(n+r) * (n.choose r : ℝ) *
          ∑ i, w i * (a i)^(n-r) * (b i)^r := by
        simp only [Finset.mul_sum]
        rw [Finset.sum_comm]
        apply Finset.sum_congr rfl
        intro i _
        rw [mul_pow, add_comm (a i), add_pow]
        simp only [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro r _
        rw [pow_add, mul_pow]
        ring
      _ = 0 := by
        apply Finset.sum_eq_zero
        intro r hr
        rw [h n hn r (Nat.le_of_lt_succ (Finset.mem_range.mp hr)), mul_zero]
  calc
    _ = ∑ n ∈ Finset.range (j+1), (∑ i, w i * (t*(a i+t*b i))^n) * (j.choose n : ℝ) := by
      simp only [Finset.sum_mul]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      rw [add_comm 1, add_pow]
      simp only [one_pow, mul_one, Finset.mul_sum, mul_assoc]
    _ = 0 := by
      apply Finset.sum_eq_zero
      intro n hn
      rw [power n ((Nat.le_of_lt_succ (Finset.mem_range.mp hn)).trans hj), zero_mul]

end Inside521.Totals

#print axioms Inside521.Totals.differences
#print axioms Inside521.Totals.coefficients
#print axioms Inside521.Totals.mixed
#print axioms Inside521.Totals.marginal
#print axioms Inside521.Totals.equivalent
