import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R400. Finite spectral calculation in nats, with unnormalized sums.
Here a is the square root of the relative density. k is a diagonal entry
of the pulled-back sign compressed against the sender. -/

namespace Cost400

open Real

noncomputable def divergence (x y : ℝ) : ℝ := x * (log x - log y) - x + y

theorem nonneg (x y : ℝ) (hx : 0 ≤ x) (hy : 0 < y) : 0 ≤ divergence x y := by
  unfold divergence
  rcases hx.eq_or_lt with e | h
  · subst x; simpa using hy.le
  have q := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos hy h)) h.le
  rw [log_div hy.ne' h.ne', sub_mul, sub_mul, div_mul_cancel₀ _ h.ne'] at q
  linarith

theorem square (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) :
    (a-b)^2 ≤ divergence (a^2) (b^2) := by
  have h := mul_nonneg ha (nonneg a b ha hb)
  unfold divergence at *
  rw [log_pow, log_pow]
  norm_num
  linarith

theorem side (a b p : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hp : 0 ≤ p)
    (hz : b = 0 → p * a^2 = 0) :
    p * (a-b)^2 ≤ p * divergence (a^2) (b^2) := by
  rcases hb.eq_or_lt with e | h
  · subst b
    unfold divergence
    rw [sub_zero, zero_pow (by decide : 2 ≠ 0), add_zero, mul_sub, ← mul_assoc, hz rfl]
    simp
  exact mul_le_mul_of_nonneg_left (square a b ha h) hp

def penalty (a k u v : ℝ) := (a-u-v*k)^2 + v^2 * (1-k^2)

theorem row (a k u v : ℝ) (ha : 0 ≤ a) (hk : -1 ≤ k ∧ k ≤ 1)
    (bp : 0 < u+v) (bm : 0 ≤ u-v) (hz : u-v = 0 → (1-k)*a^2 = 0) :
    penalty a k u v ≤
      a^2 * log (a^2) - (1+k)*a^2 * (log ((u+v)^2)/2)
        - (1-k)*a^2 * (log ((u-v)^2)/2)
        - a^2 + (1+k)*((u+v)^2/2) + (1-k)*((u-v)^2/2) := by
  have hp := side a (u+v) (1+k) ha bp.le (by linarith [hk.1]) (fun he => absurd he bp.ne')
  have hm := side a (u-v) (1-k) ha bm (by linarith [hk.2]) hz
  unfold penalty
  unfold divergence at hp hm
  linarith

variable {ι : Type*} [Fintype ι]

theorem entropy (a k : ι → ℝ) (u v n : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hk : ∀ i, -1 ≤ k i ∧ k i ≤ 1)
    (bp : 0 < u+v) (bm : 0 ≤ u-v)
    (hz : ∀ i, u-v = 0 → (1-k i)*(a i)^2 = 0)
    (mass : ∑ i, (a i)^2 = n)
    (pos : ∑ i, (1+k i) = n) (neg : ∑ i, (1-k i) = n)
    (outp : ∑ i, (1+k i)*(a i)^2 = n*(u+v)^2)
    (outm : ∑ i, (1-k i)*(a i)^2 = n*(u-v)^2)
    (unit : u^2 + v^2 = 1) :
    (∑ i, penalty (a i) (k i) u v) ≤
      (∑ i, (a i)^2 * log ((a i)^2)) -
      n*((u+v)^2 * log ((u+v)^2) + (u-v)^2 * log ((u-v)^2))/2 := by
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => row (a i) (k i) u v (ha i) (hk i) bp bm (hz i))
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib,
      Finset.sum_sub_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib,
      ← Finset.sum_mul, ← Finset.sum_mul, ← Finset.sum_mul, ← Finset.sum_mul,
      mass, pos, neg, outp, outm] at h
  linarith [congrArg (n * ·) unit]

theorem rigid (a k u v : ℝ) (hk : -1 ≤ k ∧ k ≤ 1) (hv : 0 < v)
    (h : penalty a k u v ≤ 0) :
    (k = 1 ∨ k = -1) ∧ a = u + v*k := by
  have w : 0 ≤ 1-k^2 := by nlinarith [hk.1, hk.2]
  have ht := mul_nonneg (sq_nonneg v) w
  unfold penalty at h
  have hs : 1-k^2 = 0 := by
    by_contra hne
    linarith [mul_pos (pow_pos hv 2) (lt_of_le_of_ne w (Ne.symm hne)), sq_nonneg (a-u-v*k)]
  have he : (k-1)*(k+1) = 0 := by linarith
  have hd : a-u-v*k = 0 := by nlinarith
  constructor
  · rcases mul_eq_zero.mp he with e | e
    · left; linarith
    · right; linarith
  · linarith

end Cost400

#print axioms Cost400.nonneg
#print axioms Cost400.square
#print axioms Cost400.side
#print axioms Cost400.row
#print axioms Cost400.entropy
#print axioms Cost400.rigid
