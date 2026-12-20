import Mathlib

/-!
A local finite model. An open link has two internal states and zero energy.
An occupied link has one internal state and costs gap g. The physical
identification of the gate, its energy cost and the calibration are inputs.
-/
namespace Latch
variable {ι : Type} [Fintype ι]
noncomputable def capacity (b : ℕ) : ℝ := Real.log ((2:ℝ)^b)

theorem room (b : ℕ) : capacity b = b * Real.log 2 := by
  exact Real.log_pow _ _

theorem response (L : ℕ) (b k : ι → ℕ) (v : ι → ℝ)
    (fixed : ∀ i, b i + k i = L) (hv : ∑ i, v i = 0)
    (g β : ℝ) (cal : β * g = Real.log 2) :
    (∑ i, v i * capacity (b i)) = Real.log 2 * (∑ i, v i * (b i : ℝ)) ∧
    (∑ i, v i * capacity (b i)) = -β * (∑ i, v i * (g * k i)) := by
  constructor
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [room]
    ring
  · have step : (∑ i, v i * capacity (b i)) =
        ∑ i, (v i * (L * Real.log 2) + -β * (v i * (g * k i))) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [room, ← fixed i, Nat.cast_add, ← cal]
      ring
    rw [step, Finset.sum_add_distrib, ← Finset.sum_mul, hv, zero_mul, zero_add,
      Finset.mul_sum]

theorem no_swap {L b c k j : ℕ} (x : b + k = L) (y : c + j = L)
    (g β : ℝ) (hb : 0 < β) (cal : β * g = Real.log 2) (N m : ℝ) :
    0 ≤ (N * (g * k - g * j) - m * g) *
        (N * (capacity c - capacity b) - m * (β * g)) := by
  have h : (c:ℝ) - b = (k:ℝ) - j := by
    have e : (b:ℝ) + k = (c:ℝ) + j := by exact_mod_cast x.trans y.symm
    linarith
  have p : capacity c - capacity b = β * (g * k - g * j) := by
    rw [room, room, ← sub_mul, h, ← cal]
    ring
  rw [p]
  convert mul_nonneg hb.le (sq_nonneg (N * (g * k - g * j) - m * g)) using 1
  ring

#print axioms room
#print axioms response
#print axioms no_swap
end Latch
