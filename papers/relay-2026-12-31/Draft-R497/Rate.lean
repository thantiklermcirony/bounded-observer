import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Rate497

theorem budget (k m : ℕ) (hk : 1 ≤ k) :
    (2*k*m)^k*m^(k^2-1) = (2*k)^k*m^(k^2+k-1) := by
  have hk2 : 1 ≤ k^2 := by nlinarith
  have h : k^2+k-1 = k+(k^2-1) := by omega
  rw [mul_pow, mul_assoc, ← pow_add, h]

theorem exponent (k : ℕ) (hk : 1 ≤ k) :
    k*(k+7) = k*(k+4)+3+3*(k-1) := by
  have h' : k-1+1 = k := by omega
  nlinarith

theorem reducePower (k : ℕ) (hk : 1 ≤ k)
    (r : ℝ) (hr : 0 ≤ r) (hr1 : r ≤ 1) :
    r^(k*(k+7)) ≤ r^(2+k*(k+4))*r := by
  have h : 2+k*(k+4)+1 ≤ k*(k+7) := by nlinarith
  rw [← pow_succ]
  exact pow_le_pow_of_le_one hr hr1 h

theorem extrapolate (D : ℕ → ℕ → ℝ) (E : ℝ) (hE : 0 ≤ E)
    (init : ∀ s, D s 0 ≤ E)
    (base : ∀ j, D 0 (j+1) ≤ D 0 j)
    (step : ∀ s j, D (s+1) (j+1) ≤ D (s+1) j + 2*D s j)
    (s n : ℕ) : D s n ≤ (1+2*(n:ℝ))^s * E := by
  induction s generalizing n with
  | zero =>
    simp only [pow_zero, one_mul]
    induction n with
    | zero => exact init 0
    | succ n ih => exact (base n).trans ih
  | succ s ih =>
    have hp : 1 ≤ (1+2*(n:ℝ))^s := by
      apply one_le_pow₀
      linarith [Nat.cast_nonneg (α := ℝ) n]
    have hx : ∀ j ≤ n, D (s+1) j ≤ E + 2*(j:ℝ)*((1+2*(n:ℝ))^s*E) := by
      intro j
      induction j with
      | zero =>
        intro _
        simpa using init (s+1)
      | succ j prev =>
        intro hj
        have hj' : j ≤ n := Nat.le_of_succ_le hj
        have hcast : (j:ℝ) ≤ (n:ℝ) := Nat.cast_le.mpr hj'
        have hpow : (1+2*(j:ℝ))^s ≤ (1+2*(n:ℝ))^s :=
          pow_le_pow_left₀ (by linarith [Nat.cast_nonneg (α := ℝ) j]) (by linarith) _
        have hbound := (ih j).trans (mul_le_mul_of_nonneg_right hpow hE)
        rw [Nat.cast_succ]
        linarith only [prev hj', step s j, hbound]
    rw [pow_succ]
    linarith only [hx n (le_refl n), mul_le_mul_of_nonneg_right hp hE]

theorem average (n : ℕ) (p z : ℕ → ℝ) (K : ℝ)
    (hp : ∀ i, 0 ≤ p i) (sum : ∑ i ∈ Finset.range n, p i = 1)
    (bound : ∀ i, z i ≤ K) :
    ∑ i ∈ Finset.range n, p i*z i ≤ K := by
  calc
    _ ≤ ∑ i ∈ Finset.range n, p i*K := by
      exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (bound i) (hp i)
    _ = K := by rw [← Finset.sum_mul, sum, one_mul]

theorem record (n : ℕ) (p v : ℕ → ℝ) (B : ℝ)
    (control : ∑ i ∈ Finset.range n, p i*(2*v i) ≤ B) :
    ∑ i ∈ Finset.range n, p i*v i ≤ B/2 := by
  have d : ∑ i ∈ Finset.range n, p i*(2*v i) =
      2*(∑ i ∈ Finset.range n, p i*v i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  linarith

end Rate497

#print axioms Rate497.budget
#print axioms Rate497.exponent
#print axioms Rate497.reducePower
#print axioms Rate497.extrapolate
#print axioms Rate497.average
#print axioms Rate497.record
