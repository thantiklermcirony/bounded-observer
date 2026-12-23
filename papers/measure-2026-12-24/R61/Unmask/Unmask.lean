import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R61. The dust closure, normal-derivative algebra and one-dimensional
detection criteria. The field equations and estimates on the pulse and
metric are written hypotheses, not formalized Einstein evolution.
-/
noncomputable section
namespace Unmask
open Set

/-- One component of the traced third moment. F is signed energy flux,
r the inverse Lorentz factor. A stationary stream has zero F. -/
theorem flux_closure {ι : Type*} [Fintype ι] (F r : ι → ℝ)
    (shell : ∀ i, F i = 0 ∨ r i = 4 / 5 ∨ r i = 7 / 25)
    (counts : ∑ i, r i * F i = 0) :
    ∑ i, (1 - r i ^ 2) * F i = (153 / 125) * ∑ i, F i := by
  calc
    _ = ∑ i, ((153 / 125) * F i - (27 / 25) * (r i * F i)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rcases shell i with h | h | h <;> rw [h] <;> ring
    _ = _ := by rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, counts]
                ring

/-- Difference of normal stress-trace derivatives for a scalar and
the signed dust. B2 is the gradient norm squared, T its expansion
contraction, W the signed fourth moment contracted with expansion.
L and P are a div b and b · grad a. -/
theorem stress_jet (a B2 theta T W L P : ℝ) :
    (3 * L - 3 * theta * a ^ 2 - P + T)
      - (153 / 125 * (L + P) - theta * ((3 * a ^ 2 - B2) / 2)
        - 2 * (T + theta * ((a ^ 2 - B2) / 2)) + W)
      = (3 - 153 / 125) * L - (1 + 153 / 125) * P
        + 3 * T - theta * (a ^ 2 + 3 * B2) / 2 - W := by
  ring

/-- Outgoing collar. Strip off the common factor λ ψ⁻¹⁰.
U is the first spatial derivative, V its derivative, l = ψ'/ψ. -/
theorem collar (U V l : ℝ) :
    (3 - 153 / 125) * (-U * V - 2 * l * U ^ 2)
      - (1 + 153 / 125) * (-U * V + 6 * l * U ^ 2)
    = 28 / 125 * (2 * U * V - (528 / 7) * l * U ^ 2) := by
  ring

/-- The integrating factor absorbs the unknown lower-order term E.
F, D are the weighted square and its derivative. -/
theorem absorb {F D E a : ℝ} (h : E ≤ 28 / 125 * a * F) :
    -(28 / 125) * (D + a * F) ≤ -(28 / 125) * D - E := by
  linarith

/-- G is the exponentially weighted square, Y the weighted curvature
derivative. Only data on one short face segment enter. -/
theorem edge_detection (G G' Y : ℝ → ℝ)
    (hend : G (1 / 4) = 0)
    (hc : ContinuousOn G (Icc 0 (1 / 4)))
    (hd : ∀ x ∈ Ioo 0 (1 / 4), HasDerivAt G (G' x) x)
    (hy : ∀ x ∈ Ioo 0 (1 / 4), -(28 / 125) * G' x ≤ Y x) :
    ∃ x ∈ Ioo 0 (1 / 4), 4 * (28 / 125) * G 0 ≤ Y x := by
  obtain ⟨x, hx, hs⟩ := exists_hasDerivAt_eq_slope G G' (by norm_num) hc hd
  refine ⟨x, hx, ?_⟩
  rw [hend] at hs
  apply le_trans _ (hy x hx)
  rw [hs]
  exact le_of_eq (by ring)

/-- At the symmetric midpoint U = -u', V = v', P = ψ⁻¹⁰.
E is the signed stress derivative remainder divided by λ. -/
theorem midpoint {U V P E : ℝ}
    (hu : 237 / 100 ≤ U) (hv : 1967 / 100 ≤ V)
    (hp : 1 / (51 / 50 : ℝ) ^ 10 ≤ P) (he : -(118 * 16 / 1000) ≤ E) :
    83 < (1 + 153 / 125) * P * U * V + E := by
  have p : 0 < P := by linarith
  have u : 0 < U := by linarith
  have h₁ := mul_le_mul_of_nonneg_left hv (mul_pos p u).le
  have h₂ := mul_le_mul_of_nonneg_left hu p.le
  linarith

#print axioms flux_closure
#print axioms stress_jet
#print axioms collar
#print axioms absorb
#print axioms edge_detection
#print axioms midpoint

end Unmask
