import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside526.Menu

theorem ladder (x y z w v t : ℝ) :
    20*x + 20*y - 3*t =
      10*(2*x-y) + 15*(2*y-z) + 6*(2*z-w) + 3*(2*w-v) + 3*(v+z-t) := by
  ring

theorem cancellation (x y z w v a b c d e h loss : ℝ) :
    loss + 20*(x+a) + 30*(y+b) + 15*(z+c) + 6*(w+d) + 3*(v+e) + 3*h
      - (loss + 20*a + 20*b) - 10*(2*x+b) - 15*(2*y+c) -
        6*(2*z+d) - 3*(2*w+e) - 3*(v+z+h) = 0 := by
  ring

theorem counts (k b₁ b₂ b₄ b₈ b₁₆ b₂₀ t₂ t₄ t₈ t₁₆ t₂₀ : ℕ)
    (n₁ : b₁ = 4*k) (n₂ : b₂ = 4*k + t₂)
    (n₄ : b₄ = t₄) (n₈ : b₈ = t₈) (n₁₆ : b₁₆ = t₁₆) (n₂₀ : b₂₀ = t₂₀)
    (r₁ : b₁ = 2*t₂) (r₂ : b₂ = 2*t₄) (r₄ : b₄ = 2*t₈ + t₂₀)
    (r₈ : b₈ = 2*t₁₆) (r₁₆ : b₁₆ = t₂₀) (hk : 0 < k) :
    5 ∣ k ∧ 174 ≤ 12*k + b₁ + b₂ + b₄ + b₈ + b₁₆ + b₂₀ +
      t₂ + t₄ + t₈ + t₁₆ + t₂₀ := by
  omega

theorem baseline (q : ℝ) :
    (40:ℝ)/174 - 77/174 + 37/174 + 3*q/174 = (20*q/174)*(3/20) := by
  ring

theorem error (l r C a : ℝ) (pos : 0 < a) (bd : |l - r| ≤ C) :
    |(1 - l/a) - 17/20| ≤ (C + |r - a*(3/20)|)/a := by
  have hi := (abs_sub_le l r (a*(3/20))).trans (add_le_add_left bd _)
  rw [show (1 - l/a) - 17/20 = -(l - a*(3/20))/a by field_simp; ring,
      abs_div, abs_neg, abs_of_pos pos]
  exact div_le_div_of_nonneg_right hi pos.le

theorem barrier (q l C : ℝ) (bd : |l - 3*q/174| ≤ C)
    (quarter : 20*q/174 * (1/4) ≤ l) : q ≤ 87*C := by
  have := (abs_le.mp bd).2
  linarith

end Inside526.Menu

#print axioms Inside526.Menu.ladder
#print axioms Inside526.Menu.cancellation
#print axioms Inside526.Menu.counts
#print axioms Inside526.Menu.baseline
#print axioms Inside526.Menu.error
#print axioms Inside526.Menu.barrier
