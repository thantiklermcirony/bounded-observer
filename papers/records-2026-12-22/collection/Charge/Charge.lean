import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
Finite comparison for two halves of n entries each. The phase-sum inequality,
pointwise deficit bounds, and available alternative energy are hypotheses.
The sums compare systems at the same size.
-/

namespace Charge
open Finset

variable {n : ℕ} {L E P d K : ℝ} {φ : Fin n → Fin n → ℝ}

/-- Zero total momentum and energy bounds in opposite directions imply E ≥ 2P. -/
theorem net_zero {p q e f : Fin n → ℝ}
    (zero : (∑ i, p i) + (∑ i, q i) = 0)
    (hp : ∀ i, p i ≤ e i) (hq : ∀ i, -q i ≤ f i) :
    2 * (∑ i, p i) ≤ (∑ i, e i) + (∑ i, f i) := by
  have top := sum_le_sum (s := univ) (fun i _ => hp i)
  have bottom := sum_le_sum (s := univ) (fun i _ => hq i)
  rw [sum_neg_distrib] at bottom
  linarith

/-- Charge bound when each of the n² cross-pair deficits has the same floor. -/
theorem uniform_bound (hL : 0 < L)
    (quant : (∑ i, ∑ j, (Real.pi - φ i j)) ≤ L * P)
    (energy : 2 * P ≤ E) (floorBound : ∀ i j, d ≤ Real.pi - φ i j) :
    2 * (n : ℝ) ^ 2 * d / L ≤ E := by
  have h : (∑ _i : Fin n, ∑ _j : Fin n, d) ≤ L * P :=
    le_trans (sum_le_sum fun i _ => sum_le_sum fun j _ => floorBound i j) quant
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  rw [div_le_iff₀ hL]
  linarith only [h, mul_le_mul_of_nonneg_left energy hL.le]

/-- Divide by the common charge 2n. -/
theorem per_charge (hn : 0 < n) (hL : 0 < L)
    (bound : 2 * (n : ℝ) ^ 2 * d / L ≤ E) :
    (n : ℝ) * d / L ≤ E / (2 * n) := by
  rw [div_le_div_iff₀ hL (by positivity)]
  linarith only [(div_le_iff₀ hL).mp bound]

/-- A strict crossing with an explicit lower bound on the scaled energy difference. -/
theorem crossing {A : ℝ} (hn : 0 < n) (hL : 0 < L)
    (refBound : 2 * (n : ℝ) ^ 2 * d / L ≤ E) (altBound : A ≤ 2 * n * K)
    (margin : L * K < n * d) :
    2 * n * (n * d - L * K) ≤ L * (E - A) ∧ A < E := by
  have gap : 2 * n * (n * d - L * K) ≤ L * (E - A) := by
    linarith only [(div_le_iff₀ hL).mp refBound, mul_le_mul_of_nonneg_left altBound hL.le]
  have pos : 0 < 2 * (n : ℝ) * (n * d - L * K) := mul_pos (by positivity) (sub_pos.mpr margin)
  exact ⟨gap, sub_pos.mp (pos_of_mul_pos_right (pos.trans_le gap) hL.le)⟩

/-- Absolute errors can be different on the two energies. -/
theorem robust_crossing {A Eobs Aobs ε η : ℝ} (hL : 0 < L)
    (refBound : 2 * (n : ℝ) ^ 2 * d / L ≤ E) (altBound : A ≤ 2 * n * K)
    (refError : |Eobs - E| ≤ ε) (altError : |Aobs - A| ≤ η)
    (margin : L * (ε + η) < 2 * n * (n * d - L * K)) : Aobs < Eobs := by
  have sep : ε + η < E - A := by
    apply (mul_lt_mul_iff_right₀ hL).mp
    linarith only [margin, (div_le_iff₀ hL).mp refBound, mul_le_mul_of_nonneg_left altBound hL.le]
  linarith only [sep, (abs_le.mp refError).1, (abs_le.mp altError).2]

/-- A sufficient size for any fixed total tolerance t. At t = 0 this is
floor(L K / d) + 1. The model bounds are still required at that size. -/
theorem witness_size {t : ℝ} (hL : 0 < L) (hd : 0 < d) (ht : 0 ≤ t) :
    let k := ⌊(L * K + L * t / 2) / d⌋₊ + 1
    0 < k ∧ L * t < 2 * (k : ℝ) * (k * d - L * K) := by
  let k := ⌊(L * K + L * t / 2) / d⌋₊ + 1
  have hk : 1 ≤ (k : ℝ) := by
    unfold k
    rw [Nat.cast_add_one]
    exact le_add_of_nonneg_left (Nat.cast_nonneg _)
  have h : L * K + L * t / 2 < k * d := by
    rw [← div_lt_iff₀ hd, show (k : ℝ) = _ from Nat.cast_add_one _]
    exact Nat.lt_floor_add_one _
  have pos : 0 < k * d - L * K := by linarith [mul_nonneg hL.le ht]
  exact ⟨Nat.succ_pos _, by
    change L * t < 2 * (k : ℝ) * (k * d - L * K)
    linarith only [h, mul_le_mul_of_nonneg_right hk pos.le]⟩

/-- A tangent bound on an inverse, from the nonnegative square (t - b)². -/
theorem inverse_tangent {t c b q : ℝ} (ht : 0 < t) (hc : 0 ≤ c)
    (hq : c / t ≤ q) : c * (2 * b - t) ≤ b ^ 2 * q := by
  apply (mul_le_mul_iff_left₀ ht).mp
  linarith only [mul_le_mul_of_nonneg_left ((div_le_iff₀ ht).mp hq) (sq_nonneg b),
    mul_nonneg hc (sq_nonneg (t - b))]

/-- The inverse-deficit comparison uses a mean budget, allowing large individual
entries. Summing the tangent inequality gives the harmonic-mean estimate. -/
theorem inverse_bound {a B c : ℝ} {u v : Fin n → ℝ}
    (hn : 0 < n) (hL : 0 < L) (ha : 0 < a) (hc : 0 < c)
    (quant : (∑ i, ∑ j, (Real.pi - φ i j)) ≤ L * P)
    (energy : 2 * P ≤ E) (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i)
    (budget : (∑ i, (u i + v i)) ≤ n * B)
    (deficit : ∀ i j, c / (a + u i + v j) ≤ Real.pi - φ i j) :
    2 * c * (n : ℝ) ^ 2 ≤ E * L * (a + B) := by
  have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  have hB : 0 ≤ B := nonneg_of_mul_nonneg_right
    ((sum_nonneg fun i _ => add_nonneg (hu i) (hv i)).trans budget) hn'
  have hab := add_pos_of_pos_of_nonneg ha hB
  have h : (∑ i, ∑ j, c * (2 * (a + B) - (a + u i + v j))) ≤
      ∑ i, ∑ j, (a + B) ^ 2 * (Real.pi - φ i j) := by
    apply sum_le_sum
    intro i _
    apply sum_le_sum
    intro j _
    exact inverse_tangent
      (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg ha (hu i)) (hv j))
      hc.le (deficit i j)
  simp only [← mul_sum] at h
  have mean : (n : ℝ) ^ 2 * (a + B) ≤
      ∑ i, ∑ j, (2 * (a + B) - (a + u i + v j)) := by
    simp only [sum_sub_distrib, sum_add_distrib, sum_const, card_univ, Fintype.card_fin,
      nsmul_eq_mul, ← mul_sum]
    rw [sum_add_distrib] at budget
    linarith only [mul_le_mul_of_nonneg_left budget hn'.le]
  have low := (mul_le_mul_of_nonneg_left mean hc.le).trans h
  have high := mul_le_mul_of_nonneg_left quant (sq_nonneg (a + B))
  have bound := mul_le_mul_of_nonneg_left energy (mul_nonneg (sq_nonneg (a + B)) hL.le)
  apply (mul_le_mul_iff_left₀ hab).mp
  linarith only [low, high, bound]

end Charge

#print axioms Charge.net_zero
#print axioms Charge.uniform_bound
#print axioms Charge.per_charge
#print axioms Charge.crossing
#print axioms Charge.robust_crossing
#print axioms Charge.witness_size
#print axioms Charge.inverse_tangent
#print axioms Charge.inverse_bound
