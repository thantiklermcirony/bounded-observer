import Mathlib

/-! Scalar consequences of the finite-shell Cauchy bound.
The ensemble, pitch scaling, volume budget and response law are premises. -/
namespace LightBound363

theorem mass_sq (m k r l v : ℝ) (hm : 8 * m = k * r)
    (hcov : r ^ 2 ≤ l * v) : 64 * m ^ 2 ≤ k ^ 2 * l * v := by
  calc
    _ = (8 * m) ^ 2 := by ring
    _ = k ^ 2 * r ^ 2 := by rw [hm, mul_pow]
    _ ≤ k ^ 2 * (l * v) := mul_le_mul_of_nonneg_left hcov (sq_nonneg k)
    _ = _ := by ring

theorem sixth (m k r l v b c p : ℝ)
    (hb : 0 ≤ b) (hl : 0 ≤ l) (hc : 0 ≤ c) (hk : 0 ≤ k)
    (hm : 8 * m = k * r) (hcov : r ^ 2 ≤ l * v)
    (hv : v ≤ c * b) (hp : k ^ 3 * b ^ 2 ≤ p) :
    (8 * m) ^ 6 * b ≤ p ^ 2 * (l * c) ^ 3 := by
  have hr : r ^ 2 ≤ l * (c * b) := hcov.trans (mul_le_mul_of_nonneg_left hv hl)
  calc
    _ = k ^ 6 * (r ^ 2) ^ 3 * b := by rw [hm]; ring
    _ ≤ k ^ 6 * (l * (c * b)) ^ 3 * b := by gcongr
    _ = (k ^ 3 * b ^ 2) ^ 2 * (l * c) ^ 3 := by ring
    _ ≤ _ := by gcongr

#print axioms mass_sq
#print axioms sixth
end LightBound363
