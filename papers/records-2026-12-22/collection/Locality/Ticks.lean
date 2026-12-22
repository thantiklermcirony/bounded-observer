import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Finite event clocks. The tick may return the very same state.
b = baseline law, e = event law, m = ordinary-time law, r = tick frequency.
This file proves the finite entropy projection given an already normalized
clipped candidate. The existence argument is on paper.
-/

namespace Ticks

open Finset Real

variable {X : Type*}
variable {m e b a : X → ℝ} {r c : ℝ}

theorem capacity (flux : ∀ i, m i * a i = r * e i)
    (hm : ∀ i, 0 ≤ m i) (ha : ∀ i, a i ≤ 1) (i : X) : r * e i ≤ m i := by
  rw [← flux i]
  exact mul_le_of_le_one_right (hm i) (ha i)

theorem ceiling (flux : ∀ i, m i * a i = r * e i)
    (hm : ∀ i, 0 ≤ m i) (ha : ∀ i, a i ≤ 1) (i : X) (he : 0 < e i) :
    r ≤ m i / e i := (le_div_iff₀ he).mpr (capacity flux hm ha i)

theorem realize (hm : ∀ i, 0 < m i) (hr : 0 ≤ r) (he : ∀ i, 0 ≤ e i)
    (h : ∀ i, r * e i ≤ m i) :
    ∃ q : X → ℝ, (∀ i, 0 ≤ q i ∧ q i ≤ 1) ∧ (∀ i, m i * q i = r * e i) := by
  refine ⟨fun i => r * e i / m i, ?_, ?_⟩
  · exact fun i => ⟨div_nonneg (mul_nonneg hr (he i)) (hm i).le,
        (div_le_one (hm i)).mpr (h i)⟩
  · intro i
    exact mul_div_cancel₀ _ (hm i).ne'

theorem lift_balance (P : X → X → ℝ)
    (flux : ∀ i, m i * a i = r * e i)
    (db : ∀ i j, e i * P i j = e j * P j i) (i j : X) :
    m i * (a i * P i j) = m j * (a j * P j i) := by
  rw [← mul_assoc, ← mul_assoc, flux, flux, mul_assoc, db, ← mul_assoc]

theorem ratio (flux : ∀ i, m i * a i = r * e i) (i j : X) :
    m i * a i * e j = m j * a j * e i := by
  rw [flux, flux]
  ring

theorem tangent {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    u * log v - v * log v + u - v ≤ u * log u - v * log v := by
  have h := log_le_sub_one_of_pos (div_pos hv hu)
  rw [log_div hv.ne' hu.ne'] at h
  have k := mul_le_mul_of_nonneg_left h hu.le
  rw [mul_sub u (v / u), mul_div_cancel₀ _ hu.ne'] at k
  linarith

theorem clip_sign {u v w z : ℝ} (hu : z ≤ u) (hw : 0 < w) (hc : 0 < c)
    (h : v = max z (c*w)) :
    0 ≤ (u-v) * (log v - log w - log c) := by
  have hcw := mul_pos hc hw
  rcases le_total z (c*w) with hle | hle
  · rw [h, max_eq_right hle, log_mul hc.ne' hw.ne']
    simp
  · rw [h, max_eq_left hle]
    have hh := log_le_log hcw hle
    rw [log_mul hc.ne' hw.ne'] at hh
    exact mul_nonneg (sub_nonneg.mpr hu) (by linarith)

theorem clip_step {u v w z : ℝ} (hu : 0 < u) (hw : 0 < w) (hc : 0 < c)
    (hz : z ≤ u) (h : v = max z (c*w)) :
    v * (log v - log w) + (log c + 1)*(u-v) ≤ u * (log u - log w) := by
  have hv : 0 < v := by rw [h]; exact lt_of_lt_of_le (mul_pos hc hw) (le_max_right ..)
  linarith only [clip_sign hz hw hc h, tangent hu hv]

variable [Fintype X]

noncomputable def rel (x base : X → ℝ) : ℝ :=
  ∑ i, x i * (log (x i) - log (base i))

theorem least_cost {v : X → ℝ} (hm : ∀ i, 0 < m i) (hb : ∀ i, 0 < b i)
    (hc : 0 < c) (h : ∀ i, v i = max (r * e i) (c * b i))
    (hz : ∀ i, r * e i ≤ m i) (mn : ∑ i, m i = 1) (vn : ∑ i, v i = 1) :
    rel v b ≤ rel m b := by
  have hh := sum_le_sum (s := univ) (fun i _ => clip_step (hm i) (hb i) hc (hz i) (h i))
  rw [sum_add_distrib, ← mul_sum, sum_sub_distrib, mn, vn, sub_self, mul_zero, add_zero] at hh
  exact hh

/-- An invariant flux cannot have strictly negative net drift below a cut. -/
theorem support_line (x y t : ℝ) :
    min y t - min x t ≤ if x < t then y-x else 0 := by
  split
  · rename_i h
    rw [min_eq_left h.le]
    linarith only [min_le_left y t]
  · rename_i h
    rw [min_eq_right (le_of_not_gt h)]
    exact sub_nonpos.mpr (min_le_right y t)

theorem stationary_cut (Q : X → X → ℝ) (x : X → ℝ) (t : ℝ)
    (hp : ∀ i j, 0 ≤ Q i j)
    (h : ∀ i, ∑ j, Q i j = ∑ j, Q j i) :
    0 ≤ ∑ i, ∑ j, Q i j * (if x i < t then x j-x i else 0) := by
  have hh : (∑ i, ∑ j, Q i j * (min (x j) t - min (x i) t)) = 0 := by
    simp only [mul_sub, sum_sub_distrib]
    rw [sum_comm (f := fun i j => Q i j * min (x j) t)]
    simp only [← sum_mul, h]
    exact sub_self _
  apply le_trans hh.ge
  exact sum_le_sum fun i _ => sum_le_sum fun j _ =>
    mul_le_mul_of_nonneg_left (support_line _ _ _) (hp i j)

theorem jump_floor (d v : ℝ) (h : v = 0 ∨ d ≤ |v|) : d * |v| ≤ v^2 := by
  rcases h with rfl | h
  · simp
  · calc
      _ ≤ |v| * |v| := mul_le_mul_of_nonneg_right h (abs_nonneg _)
      _ = _ := by rw [← sq, sq_abs]

theorem activity (d : ℝ) (hd : 0 ≤ d) (w v : X → ℝ) (hw : ∀ i, 0 ≤ w i)
    (grid : ∀ i, v i = 0 ∨ d ≤ |v i|) :
    d * |∑ i, w i * v i| ≤ ∑ i, w i * (v i)^2 := by
  apply le_trans (mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) hd)
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  rw [abs_mul, abs_of_nonneg (hw i), mul_left_comm]
  exact mul_le_mul_of_nonneg_left (jump_floor _ _ (grid i)) (hw i)

end Ticks

#print axioms Ticks.capacity
#print axioms Ticks.ceiling
#print axioms Ticks.realize
#print axioms Ticks.lift_balance
#print axioms Ticks.ratio
#print axioms Ticks.tangent
#print axioms Ticks.clip_sign
#print axioms Ticks.clip_step
#print axioms Ticks.least_cost
#print axioms Ticks.support_line
#print axioms Ticks.stationary_cut
#print axioms Ticks.jump_floor
#print axioms Ticks.activity
