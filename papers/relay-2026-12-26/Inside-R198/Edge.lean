import Common
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace Edge
open Filter Topology

-- Z = 1/G. Both directions of the limiting edge equation.
theorem residual {Z : ℕ → ℂ} {D : ℂ}
    (edge : Tendsto Z atTop (𝓝 0)) (schur : Tendsto Z atTop (𝓝 D)) :
    D = 0 := tendsto_nhds_unique schur edge

theorem low {f : ℂ → ℂ} {z : ℂ} (data : ∃ᶠ w in 𝓝[≠] z, ∃ Z : ℕ → ℂ,
      Tendsto Z atTop (𝓝 0) ∧ Tendsto Z atTop (𝓝 (f w))) :
    ∃ᶠ w in 𝓝[≠] z, f w = 0 := by
  refine data.mono ?_
  rintro w ⟨Z,a,b⟩
  exact residual a b

theorem cannot {U : Set ℂ} {f : ℂ → ℂ} {z : ℂ} (hol : AnalyticOnNhd ℂ f U)
    (conn : IsPreconnected U) (inside : z ∈ U)
    (data : ∃ᶠ w in 𝓝[≠] z, ∃ Z : ℕ → ℂ,
      Tendsto Z atTop (𝓝 0) ∧ Tendsto Z atTop (𝓝 (f w)))
    (path : ℕ → ℂ) (L : ℂ) (track : ∀ n, path n ∈ U)
    (limit : Tendsto (fun n => f (path n)) atTop (𝓝 L)) (loss : L.im < 0) : False := by
  have eq := Continuation.boundary hol conn inside (low data) track limit
  rw [eq,Complex.zero_im] at loss
  exact lt_irrefl _ loss

theorem noAtom {x y : ℕ → ℝ} (positive : ∀ n, 0 ≤ x n)
    (diverges : Tendsto x atTop atTop) :
    Tendsto (fun n => (1+x n)/((y n)^2+(1+x n)^2)) atTop (𝓝 0) := by
  have g : Tendsto (fun n => 1+x n) atTop atTop :=
    tendsto_atTop_mono (fun n => by linarith : ∀ n, x n ≤ 1+x n) diverges
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
    g.inv_tendsto_atTop
  · intro n
    have h := positive n
    dsimp
    positivity
  · intro n
    have h : 0 < 1+x n := by linarith [positive n]
    change (1+x n)/((y n)^2+(1+x n)^2) ≤ (1+x n)⁻¹
    rw [inv_eq_one_div, div_le_div_iff₀ (add_pos_of_nonneg_of_pos (sq_nonneg _) (pow_pos h 2)) h]
    nlinarith [sq_nonneg (y n)]

end Edge

#print axioms Edge.residual
#print axioms Edge.low
#print axioms Edge.cannot
#print axioms Edge.noAtom
