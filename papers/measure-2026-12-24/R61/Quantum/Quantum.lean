import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Scalar steps of the finite resonant converter. The path spectrum,
support of the pump and the quantum channel are analyzed in README.md.
-/
noncomputable section
namespace QuantumPump

theorem resonance (a gap n : ℝ) :
    a + n * gap = (a + gap) + (n - 1) * gap := by ring

theorem edge_loss (w x y : ℝ) :
    (x ^ 2 + y ^ 2) / 2 - w * x * y =
      (1 - w) * ((x ^ 2 + y ^ 2) / 2) + w * (x - y) ^ 2 / 2 := by ring

theorem adjacent_average (n r : ℝ) :
    ((n - r) ^ 2 + (n + 1 - r) ^ 2) / 2 =
      (n + 1 / 2 - r) ^ 2 + 1 / 4 := by ring

theorem bare_floor {C N V : ℝ} (hN : 0 < N) (hC : C ≤ 1)
    (phase : C ^ 2 ≤ 8 * V * (1 - C))
    (spread : V ≤ 8 * N ^ 2 * (1 - C)) :
    1 / (16 * N + 2) ≤ (1 - C) / 2 := by
  have he := mul_le_mul_of_nonneg_right spread (sub_nonneg.mpr hC)
  have hu : C ^ 2 ≤ (8 * N * (1 - C)) ^ 2 := by
    nlinarith only [he, phase]
  have hc : C ≤ 8 * N * (1 - C) := by
    by_contra! h
    have hp : 0 ≤ 8 * N * (1 - C) :=
      mul_nonneg (by positivity) (sub_nonneg.mpr hC)
    exact (not_lt_of_ge hu) (pow_lt_pow_left₀ h hp (by decide : (2 : ℕ) ≠ 0))
  field_simp
  linarith

theorem compressed (x y w s : ℝ) (hs : s ^ 2 = 1) :
    (x ^ 2 + y ^ 2 + 2 * s * x * (s * w * y)) / 4 =
      (x ^ 2 + y ^ 2 + 2 * x * w * y) / 4 := by
  have h : 2 * s * x * (s * w * y) = 2 * x * w * y := by
    calc
      _ = (s ^ 2) * (2 * x * w * y) := by ring
      _ = _ := by rw [hs, one_mul]
  rw [h]

theorem reuse_loss {p : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) (k : ℕ) :
    1 - p ^ k ≤ k * (1 - p) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, Nat.cast_succ]
    have hk : p ^ k ≤ 1 := pow_le_one₀ hp hp'
    nlinarith [mul_le_mul_of_nonneg_left hk (show 0 ≤ 1 - p by linarith)]

#print axioms resonance
#print axioms edge_loss
#print axioms adjacent_average
#print axioms bare_floor
#print axioms compressed
#print axioms reuse_loss
end QuantumPump
