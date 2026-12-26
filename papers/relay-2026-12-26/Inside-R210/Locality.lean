import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Locality210
noncomputable section
open Real Finset

variable {ι : Type*} {C a c w W ε : ℝ}

-- Positive errors are essential because the real logarithm in Lean is total.
def rate (ε : ℝ) := log (1 / (2*ε))
def floorError (C w : ℝ) := exp (-(C/w)) / 2

theorem rate_iff (hε : 0 < ε) (r : ℝ) :
    r ≤ rate ε ↔ ε ≤ exp (-r) / 2 := by
  rw [rate, log_div one_ne_zero (by positivity), log_one, zero_sub, le_neg,
    ← exp_le_exp, exp_log (by positivity), le_div_iff₀ (by norm_num : (0 : ℝ) < 2),
    mul_comm (2 : ℝ)]

theorem aperture (hw : 0 < w) (hε : 0 < ε) :
    w * rate ε ≤ C ↔ floorError C w ≤ ε := by
  rw [mul_comm, ← le_div_iff₀ hw, rate, log_div one_ne_zero (by positivity),
    log_one, zero_sub, neg_le, ← exp_le_exp, exp_log (by positivity),
    floorError, div_le_iff₀ (by norm_num : (0 : ℝ) < 2), mul_comm (2 : ℝ)]

theorem aperture_mono (hC : 0 ≤ C) (hw : 0 < w) (hle : w ≤ W) :
    floorError C w ≤ floorError C W := by
  apply div_le_div_of_nonneg_right _ (by norm_num : (0 : ℝ) ≤ 2)
  exact exp_le_exp.mpr (neg_le_neg (div_le_div_of_nonneg_left hC hw hle))

-- Any nonnegative weighted lower envelope consumes part of the same budget.
theorem lower_envelope (s : Finset ι) (weight L lo : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hl : ∀ i ∈ s, lo i ≤ L i)
    (cost : (∑ i ∈ s, weight i * L i) ≤ C) :
    (∑ i ∈ s, weight i * lo i) ≤ C := by
  exact (sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hl i hi) (hw i hi)).trans cost

theorem common_aperture (s : Finset ι) (weight L : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hW : 0 < ∑ i ∈ s, weight i)
    (hε : 0 < ε) (hl : ∀ i ∈ s, rate ε ≤ L i)
    (cost : (∑ i ∈ s, weight i * L i) ≤ C) :
    floorError C (∑ i ∈ s, weight i) ≤ ε := by
  apply (aperture hW hε).mp
  rw [sum_mul]
  exact lower_envelope s weight L (fun _ => rate ε) hw hl cost

-- Disjointness enters through the budget for the selected finite family.
-- No geometric spacing is required by the algebraic estimate itself.
theorem shell_count (s : Finset ι) (R weight L : ι → ℝ)
    (ha : 0 < a) (hc : 0 < c) (hr : ∀ i ∈ s, 0 < R i)
    (hw : ∀ i ∈ s, c / R i ≤ weight i) (hl : ∀ i ∈ s, a * R i ≤ L i)
    (cost : (∑ i ∈ s, weight i * L i) ≤ C) :
    (s.card : ℝ) * a * c ≤ C := by
  calc
    _ = ∑ _i ∈ s, a*c := by simp [mul_assoc]
    _ ≤ ∑ i ∈ s, weight i * L i := by
      apply sum_le_sum
      intro i hi
      have h := hr i hi
      have w0 : 0 ≤ weight i := (div_pos hc h).le.trans (hw i hi)
      calc
        a*c = c / R i * (a * R i) := by field_simp
        _ ≤ weight i * L i := mul_le_mul (hw i hi) (hl i hi) (mul_pos ha h).le w0
    _ ≤ C := cost

theorem dyadic_count (s : Finset ℕ) (weight err : ℕ → ℝ)
    (ha : 0 < a) (hc : 0 < c)
    (hw : ∀ i ∈ s, c / 2^i ≤ weight i)
    (he : ∀ i ∈ s, 0 < err i)
    (decay : ∀ i ∈ s, err i ≤ exp (-(a * 2^i)) / 2)
    (cost : (∑ i ∈ s, weight i * rate (err i)) ≤ C) :
    (s.card : ℝ) * a * c ≤ C := by
  apply shell_count s (fun i => 2^i) weight (fun i => rate (err i)) ha hc
    (fun _ _ => by positivity) hw _ cost
  exact fun i hi => (rate_iff (he i hi) _).mpr (decay i hi)

-- One integer cutoff works for every family satisfying the displayed bounds.
theorem finite_cutoff (C : ℝ) (ha : 0 < a) (hc : 0 < c) :
    ∃ N : ℕ, ∀ (s : Finset ι) (R weight L : ι → ℝ),
      (∀ i ∈ s, 0 < R i) → (∀ i ∈ s, c / R i ≤ weight i) →
      (∀ i ∈ s, a * R i ≤ L i) → (∑ i ∈ s, weight i * L i) ≤ C → s.card < N := by
  obtain ⟨N, hN⟩ := exists_nat_gt (C / (a*c))
  refine ⟨N, ?_⟩
  intro s R weight L hr hw hl cost
  have b := shell_count s R weight L ha hc hr hw hl cost
  rw [mul_assoc] at b
  have h := ((le_div_iff₀ (mul_pos ha hc)).mpr b).trans_lt hN
  exact_mod_cast h

-- Every tail of the dyadic sequence has a shell that violates the claimed
-- exponential accuracy. This does not say that every large shell violates it.
theorem dyadic_failure (weight err : ℕ → ℝ) (ha : 0 < a) (hc : 0 < c)
    (hw : ∀ i, c / 2^i ≤ weight i) (he : ∀ i, 0 < err i)
    (cost : ∀ s : Finset ℕ, (∑ i ∈ s, weight i * rate (err i)) ≤ C) (k : ℕ) :
    ∃ i ≥ k, exp (-(a * 2^i)) / 2 < err i := by
  obtain ⟨n, hn⟩ := exists_nat_gt (C / (a*c))
  by_contra h
  have decay : ∀ i ∈ Ico k (k+n), err i ≤ exp (-(a * 2^i)) / 2 := by
    intro i hi
    exact le_of_not_gt fun hgt => h ⟨i, (mem_Ico.mp hi).1, hgt⟩
  have b := dyadic_count (Ico k (k+n)) weight err ha hc
    (fun i _ => hw i) (fun i _ => he i) decay (cost _)
  rw [Nat.card_Ico, Nat.add_sub_cancel_left, mul_assoc] at b
  exact ((div_lt_iff₀ (mul_pos ha hc)).mp hn).not_ge b

end
end Locality210

#print axioms Locality210.rate_iff
#print axioms Locality210.aperture
#print axioms Locality210.aperture_mono
#print axioms Locality210.lower_envelope
#print axioms Locality210.common_aperture
#print axioms Locality210.shell_count
#print axioms Locality210.dyadic_count
#print axioms Locality210.finite_cutoff
#print axioms Locality210.dyadic_failure
