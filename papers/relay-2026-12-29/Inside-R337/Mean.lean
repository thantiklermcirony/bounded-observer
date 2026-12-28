import Mathlib.Analysis.Complex.Norm
import Mathlib.Basic.Complex.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R337. A finite mean return calculation.

Distinct frequency labels are indexed by ι. The projection of the
launch state on a label has squared norm w i. Orthogonality over the
chosen sampling times is an explicit hypothesis, not a consequence
of distinct frequencies at arbitrary finite times.
-/

namespace Mean337
noncomputable section
open Finset
open scoped ComplexConjugate

variable {ι T : Type*} [Fintype ι] [Fintype T]

def amplitude (w : ι → ℝ) (z : ι → T → ℂ) (t : T) : ℂ :=
  ∑ i, (w i : ℂ) * z i t

/-- Finite orthogonality makes all cross terms vanish. This identity
also applies to signed differences of two weight lists. -/
theorem parseval [DecidableEq ι] (w : ι → ℝ) {z : ι → T → ℂ} {μ : T → ℝ}
    (hz : ∀ i j, ∑ t, (μ t : ℂ) * z i t * conj (z j t) = if i = j then 1 else 0) :
    ∑ t, μ t * ‖amplitude w z t‖^2 = ∑ i, (w i)^2 := by
  have coeff (i : ι) :
      ∑ t, (μ t : ℂ) * z i t * conj (amplitude w z t) = (w i : ℂ) := by
    simp only [amplitude, map_sum, map_mul, Complex.conj_ofReal, Finset.mul_sum]
    rw [Finset.sum_comm]
    calc
      _ = ∑ j, (w j : ℂ) * (∑ t, (μ t : ℂ) * z i t * conj (z j t)) := by
        refine sum_congr rfl fun j _ => ?_
        rw [Finset.mul_sum]
        exact sum_congr rfl fun t _ => by ring
      _ = _ := by simp [hz]
  apply Complex.ofReal_injective
  simp only [Complex.ofReal_sum, Complex.ofReal_mul, Complex.ofReal_pow,
    ← Complex.normSq_eq_norm_sq, ← Complex.mul_conj]
  calc
    _ = ∑ i, (w i : ℂ) * (∑ t, (μ t : ℂ) * z i t * conj (amplitude w z t)) := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm (s := (univ : Finset ι))]
      refine sum_congr rfl fun t _ => ?_
      rw [← mul_assoc, amplitude, Finset.mul_sum, Finset.sum_mul]
      exact sum_congr rfl fun i _ => by ring
    _ = _ := by simp only [coeff, sq]

variable [Nonempty ι] {w : ι → ℝ}

/-- The exact excess above the lower bound. -/
theorem excess (hw : ∑ i, w i = 1) :
    ∑ i, (w i - 1 / (Fintype.card ι : ℝ))^2 =
      (∑ i, (w i)^2) - 1 / (Fintype.card ι : ℝ) := by
  have hd : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have eq (x a : ℝ) : (x-a)^2 = x^2 - (2*a)*x + a^2 := by ring
  simp only [eq, sum_add_distrib, sum_sub_distrib, ← Finset.mul_sum, hw,
    sum_const, card_univ, nsmul_eq_mul]
  field_simp
  ring

theorem lower (hw : ∑ i, w i = 1) :
    1 / (Fintype.card ι : ℝ) ≤ ∑ i, (w i)^2 := by
  rw [← sub_nonneg, ← excess hw]
  exact sum_nonneg fun _ _ => sq_nonneg _

theorem uniform_iff (hw : ∑ i, w i = 1) :
    (∑ i, (w i)^2) = 1 / (Fintype.card ι : ℝ) ↔
      ∀ i, w i = 1 / (Fintype.card ι : ℝ) := by
  rw [← sub_eq_zero, ← excess hw, sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg _)]
  simp [sub_eq_zero]

theorem mean_return [DecidableEq ι] {z : ι → T → ℂ} {μ : T → ℝ}
    (hz : ∀ i j, ∑ t, (μ t : ℂ) * z i t * conj (z j t) = if i = j then 1 else 0)
    (hw : ∑ i, w i = 1) :
    let b := ∑ t, μ t * ‖amplitude w z t‖^2
    1 / (Fintype.card ι : ℝ) ≤ b ∧
      (b = 1 / (Fintype.card ι : ℝ) ↔ ∀ i, w i = 1 / (Fintype.card ι : ℝ)) := by
  dsimp only
  rw [parseval w hz]
  exact ⟨lower hw, uniform_iff hw⟩

omit [Nonempty ι] in
theorem frequency_error [DecidableEq ι] (u w : ι → ℝ) {z : ι → T → ℂ} {μ : T → ℝ}
    (hz : ∀ i j, ∑ t, (μ t : ℂ) * z i t * conj (z j t) = if i = j then 1 else 0) :
    ∑ t, μ t * ‖amplitude u z t - amplitude w z t‖^2 = ∑ i, (u i - w i)^2 := by
  simpa only [amplitude, Complex.ofReal_sub, sub_mul, sum_sub_distrib] using
    parseval (fun i => u i - w i) hz

variable {μ : T → ℝ} {x y : T → ℂ} {r : T → ℝ} {R δ q : ℝ}

/-- x is the ideal amplitude and y is the perturbed one. The term
r² is probability in an orthogonal component. A mean square error
budget suffices even without any pointwise approximation guarantee. -/
theorem leakage_l2 (hm : ∀ t, 0 ≤ μ t) (hR : 0 ≤ R) (hd : 0 ≤ δ)
    (hx : ∑ t, μ t * ‖x t‖^2 ≤ R^2)
    (he : ∑ t, μ t * ‖y t - x t‖^2 ≤ δ^2)
    (hr : ∑ t, μ t * (r t)^2 ≤ q^2) :
    ∑ t, μ t * (‖y t‖^2 + (r t)^2) ≤ (R + δ)^2 + q^2 := by
  have hcross : (∑ t, μ t * ‖x t‖ * ‖y t - x t‖) ≤ R * δ := by
    have hsq : (∑ t, μ t * ‖x t‖ * ‖y t - x t‖)^2 ≤ (R * δ)^2 := by
      rw [mul_pow]
      refine (sum_sq_le_sum_mul_sum_of_sq_le_mul univ
        (f := fun t => μ t * ‖x t‖^2) (g := fun t => μ t * ‖y t - x t‖^2)
        (fun t _ => mul_nonneg (hm t) (sq_nonneg _))
        (fun t _ => mul_nonneg (hm t) (sq_nonneg _))
        (fun t _ => le_of_eq (by ring))).trans ?_
      exact mul_le_mul hx he (sum_nonneg fun t _ => mul_nonneg (hm t) (sq_nonneg _))
        (sq_nonneg R)
    exact le_of_sq_le_sq hsq (mul_nonneg hR hd)
  have hpt (t : T) :
      μ t * (‖y t‖^2 + (r t)^2) ≤
        μ t * ‖x t‖^2 + 2 * (μ t * ‖x t‖ * ‖y t - x t‖) +
        μ t * ‖y t - x t‖^2 + μ t * (r t)^2 := by
    have hn : ‖y t‖ ≤ ‖x t‖ + ‖y t - x t‖ := by
      simpa using norm_add_le (x t) (y t - x t)
    have hs := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) hn 2) (hm t)
    linarith
  refine (sum_le_sum (s := univ) (fun t _ => hpt t)).trans ?_
  rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, ← Finset.mul_sum]
  linarith

theorem leakage {d : ℝ} (hD : 0 < d) (hm : ∀ t, 0 ≤ μ t) (hn : ∑ t, μ t = 1)
    (hd : 0 ≤ δ) (hx : ∑ t, μ t * ‖x t‖^2 ≤ 1 / d)
    (he : ∀ t, ‖y t - x t‖ ≤ δ) (hr : ∀ t, |r t| ≤ q) :
    ∑ t, μ t * (‖y t‖^2 + (r t)^2) ≤ (1 / Real.sqrt d + δ)^2 + q^2 := by
  have avg {f : T → ℝ} {b : ℝ} (h : ∀ t, |f t| ≤ b) : ∑ t, μ t * (f t)^2 ≤ b^2 := by
    calc
      _ ≤ ∑ t, μ t * b^2 := by
        refine sum_le_sum fun t _ => mul_le_mul_of_nonneg_left ?_ (hm t)
        simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) (h t) 2
      _ = _ := by rw [← Finset.sum_mul, hn, one_mul]
  refine leakage_l2 (x := x) hm (by positivity) hd ?_ (avg (fun t => ?_)) (avg hr)
  · simpa only [div_pow, one_pow, Real.sq_sqrt hD.le] using hx
  · simpa only [abs_of_nonneg (norm_nonneg _)] using he t

end

#print axioms parseval
#print axioms excess
#print axioms lower
#print axioms uniform_iff
#print axioms mean_return
#print axioms frequency_error
#print axioms leakage_l2
#print axioms leakage

end Mean337
