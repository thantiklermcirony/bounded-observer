import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Budget210
noncomputable section
open Finset

-- x is the initial reservoir tail, y the tail conditional on success.
-- The spectral event inclusions and the local estimate enter as hypotheses.
-- No independence of the returned reservoir from the detector is required.
structure Budget (x y : ℝ → ℝ) (m d p q b ε : ℝ) : Prop where
  mass : 0 < m
  extra : 0 ≤ d
  success : p ≤ 1
  odd : 0 ≤ q
  part : q ≤ p
  localBound : p - q ≤ b
  nonneg : ∀ t, 0 ≤ t → 0 ≤ x t
  mono : ∀ {s t}, 0 ≤ s → s ≤ t → x t ≤ x s
  tolerance : 0 ≤ ε
  close : ∀ t, 0 ≤ t → |y t - x t| ≤ ε
  draw : ∀ t, 0 ≤ t → p * y t ≤ x (t + m)
  base : p ≤ x m
  charged : q ≤ x (m + d)

variable {x y : ℝ → ℝ} {m d p q b ε : ℝ}

-- The projected tail error at n additional draws is ε times this sum.
def loss (p : ℝ) (n : ℕ) := ∑ j ∈ range n, p^(j+1)

theorem loss_succ (p : ℝ) (n : ℕ) : loss p (n+1) = p * loss p n + p := by
  unfold loss
  rw [sum_range_succ', mul_sum, zero_add, pow_one]
  congr 1
  apply sum_congr rfl
  intro j _
  rw [pow_succ']

theorem loss_le (hp : 0 ≤ p) (hp1 : p ≤ 1) (n : ℕ) : loss p n ≤ n := by
  calc
    _ ≤ ∑ _j ∈ range n, (1 : ℝ) :=
      sum_le_sum fun _ _ => pow_le_one₀ hp hp1
    _ = n := by simp

theorem step (h : Budget x y m d p q b ε) {t : ℝ} (ht : 0 ≤ t) :
    p * (x t - ε) ≤ x (t + m) := by
  apply le_trans _ (h.draw t ht)
  apply mul_le_mul_of_nonneg_left _ (h.odd.trans h.part)
  linarith [(abs_le.mp (h.close t ht)).1]

-- Iteration concerns the same pair of tails, not a sequence of independent trials.
theorem iterate (h : Budget x y m d p q b ε) {t a : ℝ} (ht : 0 ≤ t) (ha : a ≤ x t)
    (n : ℕ) : p^n * a - ε * loss p n ≤ x (t + n*m) := by
  induction n with
  | zero => simpa [loss] using ha
  | succ n ih =>
    have hp := h.odd.trans h.part
    have hm := h.mass
    have ht' : 0 ≤ t + n*m := by positivity
    rw [loss_succ, Nat.cast_succ, show t + ((n : ℝ) + 1)*m = t + n*m + m by ring]
    apply le_trans _ (step h ht')
    rw [pow_succ']
    linarith only [mul_le_mul_of_nonneg_left ih hp]

theorem ordinary_tail (h : Budget x y m d p q b ε) (n : ℕ) :
    p^(n+1) - ε * loss p n ≤ x (((n : ℝ)+1)*m) := by
  rw [pow_succ, show ((n : ℝ)+1)*m = m + n*m by ring]
  exact iterate h h.mass.le h.base n

theorem charged_tail (h : Budget x y m d p q b ε) (n : ℕ) :
    p^n * (p-b) - ε * loss p n ≤ x (d + ((n : ℝ)+1)*m) := by
  have hm := h.mass
  have hd := h.extra
  have hq : p-b ≤ x (m+d) := by linarith [h.charged, h.localBound]
  rw [show d + ((n : ℝ)+1)*m = (m+d) + n*m by ring]
  exact iterate h (by positivity) hq n

-- If d covers k ordinary increments, the charged contribution also bounds
-- the ordinary threshold at step k+n+1. Both estimates hold simultaneously.
theorem joint_tail (h : Budget x y m d p q b ε) (k n : ℕ) (hd : k*m ≤ d) :
    max (p^(k+n+1) - ε * loss p (k+n)) (p^n * (p-b) - ε * loss p n) ≤
      x ((((k+n : ℕ) : ℝ)+1)*m) := by
  apply max_le (ordinary_tail h (k+n))
  apply (charged_tail h n).trans
  have hm := h.mass
  apply h.mono (by positivity)
  rw [Nat.cast_add]
  linarith only [hd]

-- A vanishing tail at U models a hard ceiling strictly below U.
theorem charged_ceiling (h : Budget x y m d p q b ε) {U : ℝ} (hu : 0 ≤ U) (hz : x U = 0)
    (n : ℕ) (hs : U ≤ d + ((n : ℝ)+1)*m) :
    p^(n+1) ≤ p^n*b + ε * loss p n := by
  have hle := (charged_tail h n).trans (h.mono hu hs)
  rw [hz] at hle
  rw [pow_succ]
  linarith only [hle]

theorem finite_tradeoff (h : Budget x y m d p q b ε) {U : ℝ} (hu : 0 ≤ U) (hz : x U = 0)
    (n : ℕ) (hs : U ≤ d + ((n : ℝ)+1)*m) :
    p^(n+1) ≤ b + n*ε := by
  have hp := h.odd.trans h.part
  have hb : 0 ≤ b := (sub_nonneg.mpr h.part).trans h.localBound
  apply (charged_ceiling h hu hz n hs).trans
  apply add_le_add
  · exact mul_le_of_le_one_left hb (pow_le_one₀ hp h.success)
  · rw [mul_comm ε]
    exact mul_le_mul_of_nonneg_right (loss_le hp h.success n) h.tolerance

theorem ordinary_ceiling (h : Budget x y m d p q b ε) {U : ℝ} (hu : 0 ≤ U) (hz : x U = 0)
    (n : ℕ) (hs : U ≤ ((n : ℝ)+1)*m) :
    p^(n+1) ≤ ε * loss p n := by
  have hle := (ordinary_tail h n).trans (h.mono hu hs)
  rw [hz] at hle
  exact sub_nonpos.mp hle

theorem exact_return_zero (h : Budget x y m d p q b 0)
    {U : ℝ} (hu : 0 ≤ U) (hz : x U = 0) : p = 0 := by
  obtain ⟨n, hn⟩ := exists_nat_gt (U / m)
  have hU := (div_lt_iff₀ h.mass).mp hn
  have hs : U ≤ ((n : ℝ)+1)*m := by linarith [h.mass]
  have hle := ordinary_ceiling h hu hz n hs
  rw [zero_mul] at hle
  rcases (h.odd.trans h.part).eq_or_lt with he | hp
  · exact he.symm
  · exact ((pow_pos hp (n+1)).not_ge hle).elim

end
end Budget210

#print axioms Budget210.loss_succ
#print axioms Budget210.loss_le
#print axioms Budget210.step
#print axioms Budget210.iterate
#print axioms Budget210.ordinary_tail
#print axioms Budget210.charged_tail
#print axioms Budget210.joint_tail
#print axioms Budget210.charged_ceiling
#print axioms Budget210.finite_tradeoff
#print axioms Budget210.ordinary_ceiling
#print axioms Budget210.exact_return_zero
