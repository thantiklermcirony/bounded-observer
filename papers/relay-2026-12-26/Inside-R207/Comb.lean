import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Comb
noncomputable section

theorem perturbation {z w e₁ e₂ observed : ℂ} {E noise c : ℝ}
    (signal : z = (c:ℂ)*w+e₁+e₂)
    (first : ‖e₁‖ ≤ E) (second : ‖e₂‖ ≤ E) (err : ‖observed-z‖ ≤ noise) :
    ‖observed-(c:ℂ)*w‖ ≤ 2*E+noise := by
  rw [show observed-(c:ℂ)*w = (e₁+e₂)+(observed-z) by rw [signal]; ring]
  apply (norm_add_le _ _).trans
  linarith [norm_add_le e₁ e₂]

theorem recovery {z w e₁ e₂ observed : ℂ} {E noise c : ℝ} (hc : 0 < c)
    (signal : z = (c:ℂ)*w+e₁+e₂)
    (first : ‖e₁‖ ≤ E) (second : ‖e₂‖ ≤ E) (err : ‖observed-z‖ ≤ noise) :
    ‖observed / (c:ℂ) - w‖ ≤ (2*E+noise)/c := by
  have nz : (c:ℂ) ≠ 0 := by exact_mod_cast hc.ne'
  rw [show observed / (c:ℂ)-w = (observed-(c:ℂ)*w)/(c:ℂ) by field_simp,
    norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hc]
  exact div_le_div_of_nonneg_right (perturbation signal first second err) hc.le

theorem rate {L E C noise : ℝ} (hl : 0 < L) (decay : E ≤ C/L^3) :
    (2*E+noise)/(1/(2*L^2)) ≤ 4*C/L+2*L^2*noise := by
  calc
    _ ≤ (2*(C/L^3)+noise)/(1/(2*L^2)) := by
      exact div_le_div_of_nonneg_right (by linarith) (by positivity)
    _ = _ := by field_simp; ring

theorem resolved {z w e₁ e₂ observed : ℂ} {E noise L C : ℝ} (hl : 0 < L)
    (decay : E ≤ C/L^3)
    (signal : z = ((1/(2*L^2):ℝ):ℂ)*w+e₁+e₂)
    (first : ‖e₁‖ ≤ E) (second : ‖e₂‖ ≤ E) (err : ‖observed-z‖ ≤ noise) :
    ‖observed / ((1/(2*L^2):ℝ):ℂ) - w‖ ≤ 4*C/L+2*L^2*noise :=
  (recovery (by positivity) signal first second err).trans (rate hl decay)

theorem doubling {n k : ℕ} (h : n < k) :
    2 * (2:ℝ)^n ≤ (2:ℝ)^k := by
  rw [mul_comm,← pow_succ]
  exact pow_le_pow_right₀ (by norm_num) h

theorem separation {n k : ℕ} (h : n ≠ k) :
    (2:ℝ)^n / 2 ≤ |(2:ℝ)^n-(2:ℝ)^k| := by
  rcases lt_or_gt_of_ne h with lt|gt
  · linarith [doubling lt, neg_le_abs ((2:ℝ)^n-(2:ℝ)^k),
      show 0 < (2:ℝ)^n by positivity]
  · linarith [doubling gt, le_abs_self ((2:ℝ)^n-(2:ℝ)^k)]

theorem opposite (n k : ℕ) :
    (2:ℝ)^n ≤ |(2:ℝ)^n-(-(2:ℝ)^k)| := by
  rw [sub_neg_eq_add,abs_of_pos (by positivity)]
  exact le_add_of_nonneg_right (by positivity)

-- A dyadic scale can be picked to meet a requested finite accuracy.
theorem bracket {A : ℝ} (ha : 1 ≤ A) : ∃ n : ℕ, A ≤ (2:ℝ)^n ∧ (2:ℝ)^n < 2*A := by
  have h : ∃ n : ℕ, A ≤ (2:ℝ)^n := by
    obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt A (by norm_num : (1:ℝ) < 2)
    exact ⟨n,hn.le⟩
  refine ⟨Nat.find h,Nat.find_spec h,?_⟩
  cases he : Nat.find h with
  | zero => rw [pow_zero]; linarith
  | succ k =>
    have u : (2:ℝ)^k < A := lt_of_not_ge (Nat.find_min h (show k < Nat.find h by omega))
    rw [pow_succ]
    linarith

theorem sufficient {C ε noise : ℝ} (he : 0 < ε) (hc : ε ≤ 8*C)
    (hn : 0 ≤ noise) (budget : 1024*C^2*noise ≤ ε^3) :
    ∃ n : ℕ, 4*C/(2:ℝ)^n + 2*((2:ℝ)^n)^2*noise ≤ ε := by
  obtain ⟨n,lo,hi⟩ := bracket (show 1 ≤ 8*C/ε from (one_le_div he).mpr hc)
  refine ⟨n,?_⟩
  have a := (div_le_iff₀ he).mp lo
  have b : (2:ℝ)^n*ε < 16*C := by
    rw [← mul_div_assoc] at hi
    linarith [(lt_div_iff₀ he).mp hi]
  have u := pow_le_pow_left₀ (by positivity) b.le 2
  have v := mul_le_mul_of_nonneg_right u hn
  have first : 4*C/(2:ℝ)^n ≤ ε/2 := (div_le_iff₀ (by positivity)).mpr (by linarith)
  have second : 2*((2:ℝ)^n)^2*noise ≤ ε/2 := by
    apply le_of_mul_le_mul_right _ (show 0 < ε^2 by positivity)
    linarith
  linarith

end
end Comb

#print axioms Comb.perturbation
#print axioms Comb.recovery
#print axioms Comb.rate
#print axioms Comb.resolved
#print axioms Comb.doubling
#print axioms Comb.separation
#print axioms Comb.opposite
#print axioms Comb.bracket
#print axioms Comb.sufficient
