import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebraic consistency of three readings. The phase law, channel formulas
and implicit derivative equation are inputs.
-/

namespace Link

/-- The phase derivative difference fixes the complement of the retention rate. -/
theorem phase_contrast {θ r d₁ d₀ : ℝ}
    (hr : r = θ ^ 2 / (θ ^ 2 + Real.pi ^ 2))
    (hd : d₁ - d₀ = -2 * Real.pi / (θ ^ 2 + Real.pi ^ 2)) :
    -Real.pi * (d₁ - d₀) / 2 = 1 - r := by
  have h : 0 < θ ^ 2 + Real.pi ^ 2 :=
    add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_pos Real.pi_pos)
  rw [hr, hd]
  field_simp
  ring

/-- Eliminating the shared parameter gives simultaneous constraints on the readings. -/
theorem eliminate {r R mem D k S : ℝ} (contrast : R = 1 - r) (memory : mem = r ^ 2)
    (direction : D = 2 * r - 1) (mix : k ^ 2 = r * (1 - r))
    (score : S = 2 * Real.sqrt (1 + k ^ 2)) :
    mem = (1 - R) ^ 2 ∧ D = 1 - 2 * R ∧ S ^ 2 + D ^ 2 = 5 ∧
    (0 < r → r < 1 → 2 < S) := by
  have h := Real.sq_sqrt (show 0 ≤ 1 + k ^ 2 from add_nonneg zero_le_one (sq_nonneg k))
  refine ⟨by rw [memory, contrast]; ring, by rw [direction, contrast]; ring, ?_, ?_⟩
  · rw [score, mul_pow, h, mix, direction]
    ring
  · intro lo hi
    rw [score]
    nlinarith [Real.sqrt_nonneg (1 + k ^ 2), mul_pos lo (sub_pos.mpr hi)]

/-- Joint test at nonzero rapidity, with no free r in the conclusion. -/
theorem joint_test {θ d₁ d₀ r R mem D k S : ℝ} (ht : θ ≠ 0)
    (hr : r = θ ^ 2 / (θ ^ 2 + Real.pi ^ 2))
    (hd : d₁ - d₀ = -2 * Real.pi / (θ ^ 2 + Real.pi ^ 2))
    (contrast : R = -Real.pi * (d₁ - d₀) / 2) (memory : mem = r ^ 2)
    (direction : D = 2 * r - 1) (mix : k ^ 2 = r * (1 - r))
    (score : S = 2 * Real.sqrt (1 + k ^ 2)) :
    mem = (1 - R) ^ 2 ∧ D = 1 - 2 * R ∧ S ^ 2 + D ^ 2 = 5 ∧ 2 < S := by
  have hp := sq_pos_of_pos Real.pi_pos
  have hq := sq_pos_of_ne_zero ht
  have lo : 0 < r := hr.symm ▸ div_pos hq (add_pos hq hp)
  have hi : r < 1 := by rw [hr, div_lt_one (add_pos hq hp)]; linarith
  obtain ⟨a, b, c, f⟩ :=
    eliminate (contrast.trans (phase_contrast hr hd)) memory direction mix score
  exact ⟨a, b, c, f lo hi⟩

/-- Finite-length pressure correction, retaining the phase slope in the denominator. -/
theorem stress_shift {e m p L d dp : ℝ} (he : 0 < e) (mass : e ^ 2 = m ^ 2 + p ^ 2)
    (hd : L + 2 * d / e ≠ 0) (implicitEq : (L + 2 * d / e) * dp + p = 0) :
    dp = -p / (L + 2 * d / e) ∧
    (2 * e + 2 * L * (p / e) * dp) - 2 * m ^ 2 / e =
      4 * (p / e) ^ 2 * d / (L + 2 * d / e) := by
  have hp : dp = -p / (L + 2 * d / e) := (eq_div_iff hd).mpr (by linarith)
  refine ⟨hp, ?_⟩
  rw [hp, show m ^ 2 = e ^ 2 - p ^ 2 by linarith]
  generalize hz : L + 2 * d / e = z at hd ⊢
  field_simp
  have hz' : e * z = e * L + 2 * d := by rw [← hz]; field_simp
  linarith only [congrArg (fun u => 2 * p ^ 2 * u) hz']

end Link

#print axioms Link.phase_contrast
#print axioms Link.eliminate
#print axioms Link.joint_test
#print axioms Link.stress_shift
