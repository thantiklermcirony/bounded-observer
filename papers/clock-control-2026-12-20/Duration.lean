import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Finite moment separation for an autonomous gate and arithmetic
   of the axial pulse bounds. See EchoClock.md and Window.md. -/
namespace Duration
open Finset Real

/-- If all the first card(s) moments of a signed distribution on
    the distinct comb levels vanish, each of its weights is zero. -/
theorem comb_moments (s : Finset ℕ) (w : ℕ → ℝ)
    (h : ∀ k < s.card, ∑ j ∈ s, w j * (j : ℝ)^k = 0) :
    ∀ j ∈ s, w j = 0 := by
  induction s using Finset.induction_on generalizing w with
  | empty => simp
  | @insert a s ha ih =>
    rw [card_insert_of_notMem ha] at h
    have hh : ∀ k < s.card, ∑ j ∈ s, (w j * ((j : ℝ)-a)) * (j : ℝ)^k = 0 := by
      intro k hk
      have e := h k (Nat.lt_succ_of_lt hk)
      have f := h (k+1) (Nat.succ_lt_succ hk)
      rw [sum_insert ha] at e f
      calc
        _ = (∑ j ∈ s, w j * (j : ℝ)^(k+1)) -
            (a : ℝ) * ∑ j ∈ s, w j * (j : ℝ)^k := by
          rw [mul_sum, ← sum_sub_distrib]
          apply sum_congr rfl
          intro i _
          rw [pow_succ]
          ring
        _ = 0 := by
          rw [pow_succ] at f
          linear_combination f - (a : ℝ) * e
    have rest : ∀ i ∈ s, w i = 0 := by
      intro i hi
      have hn : (i : ℝ) ≠ a := by
        exact_mod_cast (show i ≠ a from fun he => ha (he ▸ hi))
      exact (mul_eq_zero.mp (ih (fun j => w j * ((j : ℝ)-a)) hh i hi)).resolve_right
        (sub_ne_zero.mpr hn)
    intro j hj
    rcases mem_insert.mp hj with rfl | hjs
    · have e := h 0 (Nat.zero_lt_succ _)
      rw [sum_insert ha, sum_eq_zero (fun i hi => by rw [rest i hi, zero_mul])] at e
      simpa using e
    · exact rest j hjs

theorem width (s : Finset ℕ) (w : ℕ → ℝ) (m n : ℕ)
    (hs : ∀ j ∈ s, j ≤ m) (hw : ∃ i ∈ s, w i ≠ 0)
    (h : ∀ k < n, ∑ j ∈ s, w j * (j : ℝ)^k = 0) : n ≤ m := by
  by_contra! ht
  have sub : s ⊆ range (m+1) := by
    intro j hj
    exact mem_range.mpr (Nat.lt_succ_of_le (hs j hj))
  have hcard := card_le_card sub
  rw [card_range] at hcard
  obtain ⟨i,hi,hn⟩ := hw
  exact hn (comb_moments s w (fun k hk => h k (lt_of_lt_of_le hk (le_trans hcard ht))) i hi)

theorem energy_time (n m : ℕ) (t h w : ℝ) (h0 : 0 ≤ h)
    (hn : n ≤ m) (hc : w*t = (m : ℝ)*π*h) : (n : ℝ)*π*h ≤ w*t := by
  rw [hc]
  have l : (n : ℝ) ≤ m := by exact_mod_cast hn
  exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right l pi_nonneg) h0

theorem block_determinant (r s p q z : ℝ) (hp : p*q=r^2*s^2) :
    (1-p)*(1-q)-(r^2+s^2-2*r*s*z) =
      (1-r^2)*(1-s^2)-(p+q-2*r*s*z) := by
  linear_combination hp

theorem no_signal_test (s c a v w x l : ℝ)
    (hs : s ≤ 4*a^2) (hc : c + 4*(v*w-x^2) ≤ l)
    (ha : a^2+x^2 ≤ v*w) : s+c ≤ l := by linarith

theorem symmetric_polarization (x y p q b : ℝ)
    (he : 4*x = p-q) (hp : p ≤ b*y) (hq : -q ≤ b*(4-y)) :
    x ≤ b := by linarith

theorem combined_tail (x y : ℝ)
    (hx : x ≤ 0.9993) (hy : y ≤ 0.00066) : x+y < 1 := by
  linarith

theorem trial_ratio (x y z : ℝ) (hx : 0.94626 ≤ x) (hy : 0.32656 ≤ y)
    (hz : 0 ≤ z) (he : x^2+y^2 ≤ (z+0.00066)^2) :
    1.0003 < z := by
  nlinarith

theorem trial_margin (a b : ℝ) (h : 1.0003^2 < a^2+b^2) :
    (1:ℝ)-a^2-b^2 + 2*(1/500)^2 < 0 := by linarith

theorem finite_strength (x y t a b : ℝ) (ht : 0 < t)
    (hs : x ≤ t^2+t^4) (hc : (b*t)^2 ≤ y)
    (hh : 1-a^2-b^2+2*t^2 < 0) : x < y + ((a*t)^2-t^4) := by
  have g := mul_neg_of_pos_of_neg (pow_pos ht 2) hh
  linarith

theorem return_fidelity (v p : ℝ) (hu : v ≤ 0.35^2)
    (hp : 1-v ≤ p) : 2.13 < 2*√2*(2*p-1) := by
  have h : 1.414 ≤ √2 := by
    nlinarith [Real.sqrt_nonneg 2, Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)]
  nlinarith

theorem reading_limit (c p s : ℝ) (h1 : (2*p-1)^2+c^2 ≤ 1)
    (h2 : s = √2*(1+c)) (hc : 0 ≤ c) (hp : p = 1) :
    s = √2 := by
  have : c = 0 := by rw [hp] at h1; nlinarith
  rw [h2, this, add_zero, mul_one]

end Duration
