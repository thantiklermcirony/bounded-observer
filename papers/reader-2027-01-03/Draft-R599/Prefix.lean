import Mathlib
open Finset
namespace LongWaves

def running (w : ℕ → ℤ) (i : ℕ) : ℤ := ∑ k ∈ range i, w k

noncomputable def pos (w : ℕ → ℤ) (n : ℤ) (N : ℕ) (q : ℝ) (i : ℕ) :=
  (running w i : ℝ) - (i:ℝ)*(n:ℝ)/N - q

theorem step (w : ℕ → ℤ) (n : ℤ) (N : ℕ) (q : ℝ) (i : ℕ) :
    pos w n N q (i+1) - pos w n N q i = (w i:ℝ)-(n:ℝ)/N := by
  simp only [pos, running, sum_range_succ, Int.cast_add, Nat.cast_add, Nat.cast_one]
  ring

theorem periodic (w : ℕ → ℤ) (n : ℤ) {N : ℕ} (q : ℝ)
    (hn : 0 < N) (net : running w N = n) :
    pos w n N q N = pos w n N q 0 := by
  have hz : (N:ℝ) ≠ 0 := by positivity
  unfold pos
  rw [net,show running w 0 = 0 by simp [running]]
  push_cast
  field_simp
  ring

theorem mod_one (w : ℕ → ℤ) (n : ℤ) (N : ℕ) (q : ℝ) (i : ℕ) :
    (∃ a : ℤ, pos w n N q i + (i:ℝ)*(n:ℝ)/N + q = (a:ℝ)) := by
  use running w i
  unfold pos
  ring

theorem sum_mode {N : ℕ} (z : ℂ) (h : z^N=1) (h' : z ≠ 1) :
    (∑ i ∈ range N, z^i) = 0 := by
  have e := geom_sum_mul z N
  rw [h,sub_self] at e
  exact (mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr h')

theorem observed (a u v : ℂ) (h : 2*‖u-a‖ < ‖a‖) (b : 2*‖v‖ < ‖a‖) :
    ‖v‖ < ‖u‖ := by
  have k : ‖a‖ ≤ ‖u‖ + ‖u-a‖ := by
    rw [norm_sub_rev]
    exact (by linarith [norm_sub_norm_le a u])
  linarith

theorem remnant (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (he : p^2 ≤ q) (h : 2 * Real.sqrt q < 1) :
    0 < 1 - 2*p := by
  nlinarith [Real.sqrt_nonneg q,Real.sq_sqrt hq]

theorem budget (x y k : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : k^2 ≤ x*y) :
    2*k ≤ x+y := by
  nlinarith [sq_nonneg (x-y)]

end LongWaves
#print axioms LongWaves.step
#print axioms LongWaves.periodic
#print axioms LongWaves.mod_one
#print axioms LongWaves.sum_mode
#print axioms LongWaves.observed
#print axioms LongWaves.remnant
#print axioms LongWaves.budget
