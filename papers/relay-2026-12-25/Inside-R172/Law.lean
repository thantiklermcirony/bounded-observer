import Moment
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.LinearCombination
open Finset Complex
noncomputable section
namespace Law
set_option maxHeartbeats 1200000

theorem expand (j d : ℕ) (h : j ≤ d) (z : ℂ) :
    z^j = ∑ k ∈ range (d+1), (z-1)^k * (j.choose k : ℂ) := by
  have e := add_pow (z-1) 1 j
  simp only [sub_add_cancel, one_pow, mul_one] at e
  rw [e]
  apply sum_subset (range_mono (Nat.succ_le_succ h))
  intro k _ hk
  simp only [mem_range] at hk
  simp [Nat.choose_eq_zero_of_lt (show j < k by omega)]

variable {ι E : Type*} [Fintype ι] [NormedAddCommGroup E] [NormedSpace ℂ E]

def readout (j : ι → ℕ) (v : ι → E) (z : ℂ) : E :=
  ∑ i, z ^ (j i) • v i

def coeff (j : ι → ℕ) (v : ι → E) (k : ℕ) : E :=
  ∑ i, ((j i).choose k : ℂ) • v i

variable {d : ℕ} {j : ι → ℕ} {v : ι → E}
  (bounded : ∀ i, j i ≤ d) (dark : ∀ k < d, coeff j v k = 0)

include bounded dark in
theorem collapse (z : ℂ) :
    readout j v z = (z-1)^d • coeff j v d := by
  unfold readout
  calc
    _ = ∑ i, ∑ k ∈ range (d+1), (z-1)^k • (((j i).choose k : ℂ) • v i) := by
      apply sum_congr rfl
      intro i _
      rw [expand _ _ (bounded i), sum_smul]
      simp only [mul_smul]
    _ = ∑ k ∈ range (d+1), (z-1)^k • coeff j v k := by
      rw [sum_comm]
      simp only [coeff, smul_sum]
    _ = _ := by
      rw [sum_range_succ, sum_eq_zero, zero_add]
      intro k hk
      rw [dark k (mem_range.mp hk), smul_zero]

include bounded dark in
theorem shape (z : ℂ) :
    readout j v z = ((1-z)/2)^d • readout j v (-1) := by
  rw [collapse bounded dark z, collapse bounded dark (-1), smul_smul, ← mul_pow]
  rw [show (1-z)/2 * (-1-1) = z-1 by ring]

theorem chord (t : ℝ) :
    ‖(1-cexp (-(2:ℂ)*t*I))/2‖ = |Real.sin t| := by
  have e : (1-cexp (-(2:ℂ)*t*I))/2 =
      cexp (↑(-t) * I) * ((Real.sin t : ℂ) * I) := by
    rw [ofReal_sin, ofReal_neg]
    rw [show sin (t:ℂ) * I = (cexp (t*I) - cexp (-(t:ℂ)*I))/2 by
      rw [exp_mul_I, exp_mul_I, Complex.cos_neg, Complex.sin_neg]; ring]
    rw [← mul_div_assoc, mul_sub, ← exp_add, ← exp_add,
      show -(t:ℂ)*I + t*I = 0 by ring, exp_zero,
      show -(t:ℂ)*I + -(t:ℂ)*I = -(2:ℂ)*t*I by ring]
  rw [e, norm_mul, norm_exp_ofReal_mul_I, norm_mul, norm_I, norm_real,
    Real.norm_eq_abs, one_mul, mul_one]

include bounded dark in
theorem probability (t : ℝ) (hit : ‖readout j v (-1)‖ = 1) :
    ‖readout j v (cexp (-(2:ℂ)*t*I))‖^2 = Real.sin t ^ (2*d) := by
  rw [shape bounded dark, norm_smul, hit, mul_one, norm_pow, chord, ← pow_mul,
    mul_comm d 2, pow_mul, sq_abs, pow_mul]

end Law
#print axioms Law.expand
#print axioms Law.collapse
#print axioms Law.shape
#print axioms Law.chord
#print axioms Law.probability
