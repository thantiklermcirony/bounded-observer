import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Intervals

namespace Tail444

open Finset Real
noncomputable section

-- The threshold includes ties. At zero the contribution is always zero.
def part (x a : ℝ) : ℝ := if x ≤ exp (-a) then x else 0

theorem below (x a : ℝ) (hx : 0 ≤ x) (cap : x ≤ exp (-a)) :
    a * x ≤ -(x * log x) := by
  rcases hx.eq_or_lt with hz | hp
  · simp [← hz]
  · rw [mul_comm, ← mul_neg]
    apply mul_le_mul_of_nonneg_left _ hx
    simpa only [neg_neg] using neg_le_neg ((log_le_iff_le_exp hp).mpr cap)

theorem partLe (x a : ℝ) (hx : 0 ≤ x) : part x a ≤ x := by
  unfold part
  split
  · exact le_rfl
  · exact hx

theorem gridCap (x δ : ℝ) (hx : 0 ≤ x) (k : ℕ) :
    (∑ j ∈ Icc 1 k, part x (j * δ)) ≤ (k : ℝ) * x := by
  have h := sum_le_sum (s := Icc 1 k) (fun j _ => partLe x (j * δ) hx)
  simpa only [sum_const, Nat.card_Icc, Nat.add_sub_cancel, nsmul_eq_mul] using h

-- Either the last level contributes nothing or its threshold pays for all k levels.
theorem oneLevel (x δ : ℝ) (hx : 0 ≤ x) (h1 : x ≤ 1) (hδ : 0 ≤ δ) (k : ℕ) :
    δ * (∑ j ∈ Icc 1 k, part x (j * δ)) ≤ -(x * log x) := by
  induction k with
  | zero =>
    simp only [Icc_eq_empty_of_lt (Nat.zero_lt_one), sum_empty, mul_zero]
    exact neg_nonneg.mpr (mul_nonpos_of_nonneg_of_nonpos hx (log_nonpos hx h1))
  | succ k ih =>
    by_cases cap : x ≤ exp (-((↑(k+1) : ℝ) * δ))
    · refine (mul_le_mul_of_nonneg_left (gridCap x δ hx (k+1)) hδ).trans ?_
      rw [← mul_assoc, mul_comm δ]
      exact below x _ hx cap
    · rw [sum_Icc_succ_top (Nat.succ_pos k)]
      have zero : part x ((↑(k+1) : ℝ) * δ) = 0 := ite_eq_right cap
      simpa only [zero, add_zero] using ih

variable {I : Type*} [Fintype I] (p : I → ℝ)

def tail (a : ℝ) : ℝ := ∑ i ∈ univ.filter (fun i => p i ≤ exp (-a)), p i

theorem expand (a : ℝ) : tail p a = ∑ i, part (p i) a := by
  rw [tail, sum_filter]
  rfl

theorem integrated (δ : ℝ) (k : ℕ) (hp : ∀ i, 0 ≤ p i)
    (total : ∑ i, p i = 1) (hδ : 0 ≤ δ) :
    δ * (∑ j ∈ Icc 1 k, tail p (j * δ)) ≤ -(∑ i, p i * log (p i)) := by
  simp_rw [expand]
  rw [sum_comm, mul_sum, ← sum_neg_distrib]
  apply sum_le_sum
  intro i _
  have h1 : p i ≤ 1 := (single_le_sum (fun j _ => hp j) (mem_univ i)).trans_eq total
  exact oneLevel _ _ (hp i) h1 hδ _

theorem entropy (δ ε : ℝ) (k : ℕ) (q : ℕ → ℝ) (hp : ∀ i, 0 ≤ p i)
    (total : ∑ i, p i = 1) (hδ : 0 ≤ δ)
    (survival : ∀ j ∈ Icc 1 k, q j - ε ≤ tail p (j * δ)) :
    δ * (∑ j ∈ Icc 1 k, (q j - ε)) ≤ -(∑ i, p i * log (p i)) :=
  (mul_le_mul_of_nonneg_left (sum_le_sum survival) hδ).trans (integrated p δ k hp total hδ)

-- The support counts only positive eigenvalues, independently of ambient size.
def rank : ℕ := (univ.filter (fun i => 0 < p i)).card

theorem rankCap (a : ℝ) (hp : ∀ i, 0 ≤ p i) :
    tail p a ≤ (rank p : ℝ) * exp (-a) := by
  rw [expand, rank, ← nsmul_eq_mul, ← sum_const, sum_filter]
  apply sum_le_sum
  intro i _
  rcases (hp i).eq_or_lt with hz | hi
  · simp [part, ← hz]
  · rw [ite_eq_left hi]
    unfold part
    split
    · assumption
    · exact (exp_pos _).le

theorem rankLower (a q ε : ℝ) (hp : ∀ i, 0 ≤ p i) (survival : q - ε ≤ tail p a) :
    (q - ε) * exp a ≤ (rank p : ℝ) := by
  have h := mul_le_mul_of_nonneg_right (survival.trans (rankCap p a hp)) (exp_pos a).le
  rwa [mul_assoc, ← exp_add, neg_add_cancel, exp_zero, mul_one] at h

end
end Tail444

#print axioms Tail444.below
#print axioms Tail444.partLe
#print axioms Tail444.gridCap
#print axioms Tail444.oneLevel
#print axioms Tail444.expand
#print axioms Tail444.integrated
#print axioms Tail444.entropy
#print axioms Tail444.rankCap
#print axioms Tail444.rankLower
