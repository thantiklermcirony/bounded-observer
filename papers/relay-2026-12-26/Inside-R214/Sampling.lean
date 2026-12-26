import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Sampling214
noncomputable section
open Finset

variable {N L w a K R : ℝ}

-- At a projected pole the derivative has the sign of the frequency.
theorem pole_sign (hn : 0 < N) (hl : 0 < L) (hw : N*w^2 - a*w - L = 0) :
    0 < w*(2*N*w - a) := by
  calc
    0 < N*w^2 + L := add_pos_of_nonneg_of_pos (mul_nonneg hn.le (sq_nonneg w)) hl
    _ = w*(2*N*w - a) := by linarith

theorem positive_residue_weight (hn : 0 < N) (hl : 0 < L) (hw : N*w^2 - a*w - L = 0)
    (hk : 0 < K) (hr : R = K/(2*N*w - a)) : 0 < R*w := by
  have h := pole_sign hn hl hw
  have hd := right_ne_zero_of_mul h.ne'
  rw [hr]
  calc
    0 < K*(w*(2*N*w - a))/(2*N*w - a)^2 :=
      div_pos (mul_pos hk h) (sq_pos_of_ne_zero hd)
    _ = _ := by field_simp

variable {I : Type*} [Fintype I] {W p : I → ℝ}

-- p can be a real residual or the modulus of a complex residual.
theorem weighted_nonneg (hw : ∀ i, 0 ≤ W i) :
    0 ≤ ∑ i, W i * p i ^ 2 :=
  sum_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg _))

theorem zero_on_support (hw : ∀ i, 0 ≤ W i) :
    (∑ i, W i * p i ^ 2) = 0 ↔ ∀ i, 0 < W i → p i = 0 := by
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg _))]
  constructor
  · intro h i hi
    exact sq_eq_zero_iff.mp ((mul_eq_zero.mp (h i (mem_univ i))).resolve_left hi.ne')
  · intro h i _
    rcases (hw i).eq_or_lt with he | hi
    · rw [← he, zero_mul]
    · rw [h i hi, zero_pow (by decide : 2 ≠ 0), mul_zero]

theorem zero_everywhere (hw : ∀ i, 0 < W i) :
    (∑ i, W i * p i ^ 2) = 0 ↔ ∀ i, p i = 0 := by
  rw [zero_on_support (fun i => (hw i).le)]
  exact ⟨fun h i => h i (hw i), fun h i _ => h i⟩

theorem weight_bound (hw : ∀ i, 0 ≤ W i) {δ ε : ℝ} (hd : 0 < δ)
    (he : (∑ i, W i * p i ^ 2) ≤ ε) (s : Finset I) (hs : ∀ i ∈ s, δ ≤ |p i|) :
    (∑ i ∈ s, W i) ≤ ε/δ^2 := by
  apply (le_div_iff₀ (sq_pos_of_ne_zero hd.ne')).mpr
  rw [sum_mul]
  calc
    _ ≤ ∑ i ∈ s, W i * p i ^ 2 := by
      apply sum_le_sum
      intro i hi
      have h := pow_le_pow_left₀ hd.le (hs i hi) 2
      rw [sq_abs] at h
      exact mul_le_mul_of_nonneg_left h (hw i)
    _ ≤ ∑ i, W i * p i ^ 2 := sum_le_sum_of_subset_of_nonneg (subset_univ s)
      (fun i _ _ => mul_nonneg (hw i) (sq_nonneg _))
    _ ≤ ε := he

theorem tail_bound (hw : ∀ i, 0 ≤ W i) {δ ε : ℝ} (hd : 0 < δ)
    (he : (∑ i, W i * p i ^ 2) ≤ ε) :
    (∑ i with δ ≤ |p i|, W i) ≤ ε/δ^2 :=
  weight_bound hw hd he _ (fun _ hi => (mem_filter.mp hi).2)

def extrapolate (x y z : ℝ) : ℝ := x/24 - 16/15*y + 81/40*z

theorem three_scale {T : ℝ → ℝ} {b c : ℝ} (ht : ∀ s, T s = a + b*s + c*s^2) :
    extrapolate (T 1) (T (1/4)) (T (1/9)) = T 0 := by
  unfold extrapolate
  rw [ht, ht, ht, ht]
  ring

theorem extrapolation_error {x y z u v t ε : ℝ}
    (hx : |x-u| ≤ ε) (hy : |y-v| ≤ ε) (hz : |z-t| ≤ ε) :
    |extrapolate x y z - extrapolate u v t| ≤ 47/15*ε := by
  unfold extrapolate
  rw [abs_le] at hx hy hz ⊢
  constructor <;> linarith

end
end Sampling214

#print axioms Sampling214.pole_sign
#print axioms Sampling214.positive_residue_weight
#print axioms Sampling214.weighted_nonneg
#print axioms Sampling214.zero_on_support
#print axioms Sampling214.zero_everywhere
#print axioms Sampling214.weight_bound
#print axioms Sampling214.tail_bound
#print axioms Sampling214.three_scale
#print axioms Sampling214.extrapolation_error
