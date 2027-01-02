import Mathlib

/-! Scalar part of the finite audit price theorem and stopped effort estimates. -/
namespace Audit
open Finset

theorem clipped_telescope (R : ℕ → ℝ) (v : ℕ → ℝ)
    (h0 : R 0 = 1) (h : ∀ j, R j - R (j+1) ≤ v j * (1-R 1))
    (n : ℕ) : 1-R n ≤ (∑ j ∈ range n, v j)*(1-R 1) := by
  have g := sum_le_sum (s := range n) (fun j _ => h j)
  rwa [sum_range_sub', h0, ← Finset.sum_mul] at g

theorem weighted_cap (k p a d z K : ℝ) (ha : 0 < a)
    (hK : a*K=a-1) (h : 1-z ≤ a*(1-(k+p/d))) :
    k+p/d ≤ K+z/a := by
  apply le_of_mul_le_mul_left _ ha
  rw [mul_add a K, mul_div_cancel₀ z ha.ne']
  linarith

theorem split_loss (k p v g y l o d z H K c : ℝ) (hd : 0 < d) :
    g - (y*k-o+l*p) + H*z =
    (g+o-K*v) + k*(v-y) + v*(K+c*z-k-p/d) + (v/d-l)*p + (H-v*c)*z := by
  field_simp
  ring

theorem tail_fee (H J s loss gap : ℝ) (h : J < H)
    (hu : loss ≤ J*s) (hg : gap = H*s-loss) :
    s ≤ gap / (H-J) := by
  rw [le_div_iff₀ (sub_pos.mpr h)]
  nlinarith

theorem drift (b e p k : ℝ) (hp : 0 ≤ p) (hk : p ≤ k) :
    (b-e)*p ≤ max (b-e) 0 * k := by
  exact mul_le_mul (le_max_left _ _) hk hp (le_max_right _ _)

theorem effort (m n k s u b e : ℝ) (hn : 0 < n)
    (hb : s ≤ m+(b-e)*u) (hu : 0 ≤ u) (hu' : u ≤ n*k) :
    s / n ≤ m/n + max (b-e) 0*k := by
  have t := drift b e u (n*k) hu hu'
  rw [← sub_le_iff_le_add', ← sub_div, div_le_iff₀ hn]
  nlinarith

theorem average {ι : Type*} (s : Finset ι) (w d r : ι → ℝ)
    (h : ∀ i, 0 ≤ w i) (h' : ∀ i, (d i)^2 ≤ r i) :
    (∑ i ∈ s, w i*d i)^2 ≤ (∑ i ∈ s, w i)*(∑ i ∈ s, w i*r i) := by
  have g : 0 ≤ ∑ i ∈ s, ∑ j ∈ s, w i * w j *
      (r i + r j - 2*d i*d j) := by
    refine sum_nonneg fun i _ => sum_nonneg fun j _ => mul_nonneg
      (mul_nonneg (h i) (h j)) ?_
    nlinarith [h' i, h' j, sq_nonneg (d i-d j)]
  have eq (i j : ι) : w i*w j*(r i+r j-2*d i*d j) =
      (w i*r i)*w j + w i*(w j*r j) - 2*(w i*d i)*(w j*d j) := by ring
  simp_rw [eq, sum_sub_distrib, sum_add_distrib, ← Finset.mul_sum,
    ← Finset.sum_mul] at g
  rw [← Finset.mul_sum] at g
  nlinarith

theorem comparison (m n z u t L b : ℝ) (hL : 0 ≤ L) (ht : 0 ≤ t)
    (hn : 0 < n) 
    (hd : z^2 ≤ n*(L*(1+t))^2*u) (hr : u/n ≤ m/n+b) :
    z/n ≤ L*(1+t)*Real.sqrt (m/n+b) := by
  by_cases hl : L*(1+t)=0
  · rw [hl] at hd ⊢
    have hz : z = 0 := by nlinarith [sq_nonneg z]
    simp [hz]
  have hp : 0 < L*(1+t) := lt_of_le_of_ne (by positivity) (Ne.symm hl)
  have hu : 0 ≤ u := by
    by_contra! neg
    have g : n*(L*(1+t))^2*u < 0 := mul_neg_of_pos_of_neg (by positivity) neg
    nlinarith [sq_nonneg z]
  have hq : 0 ≤ m/n+b := le_trans (by positivity) hr
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow, Real.sq_sqrt hq, div_pow, div_le_iff₀ (by positivity : 0 < n^2)]
  have hh := mul_le_mul_of_nonneg_left ((div_le_iff₀ hn).mp hr) (show 0 ≤ n*(L*(1+t))^2 by positivity)
  linarith

end Audit
#print axioms Audit.clipped_telescope
#print axioms Audit.weighted_cap
#print axioms Audit.split_loss
#print axioms Audit.tail_fee
#print axioms Audit.drift
#print axioms Audit.effort
#print axioms Audit.average
#print axioms Audit.comparison
