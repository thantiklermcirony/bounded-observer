import Mathlib.Topology.MetricSpace.Isometry
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Speed449

variable {X : Type*} [PseudoMetricSpace X]

-- F is one whole tick, J is just the pulse. No commutation of J and F assumed.
omit [PseudoMetricSpace X] in
theorem moved (F : X → X) (n : ℕ) (x : X) :
    F (F^[n] x) = F^[n] (F x) := by
  exact (Function.iterate_succ_apply' F n x).symm.trans (Function.iterate_succ_apply F n x)

theorem preserve (F : X → X) (hF : Isometry F) (n : ℕ) (x y : X) :
    dist (F^[n] x) (F^[n] y) = dist x y := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply' F n x, Function.iterate_succ_apply' F n y,
      hF.dist_eq, ih]

theorem pulseDistance (F J : X → X) (hF : Isometry F) (δ : ℝ)
    (close : ∀ x, dist (J x) (F x) ≤ δ) (x : X) (start : J x = x) (n : ℕ) :
    dist (J (F^[n] x)) (F^[n] x) ≤ 2*δ := by
  have h := dist_triangle (J (F^[n] x)) (F (F^[n] x)) (F^[n] x)
  have h₁ := close (F^[n] x)
  have h₂ := close x
  rw [start, dist_comm] at h₂
  have e : dist (F (F^[n] x)) (F^[n] x) = dist (F x) x := by
    rw [moved F n x]
    exact preserve F hF n (F x) x
  linarith

theorem badProbability (F J : X → X) (hF : Isometry F) (δ : ℝ)
    (close : ∀ x, dist (J x) (F x) ≤ δ) (x : X) (start : J x = x) (n : ℕ) :
    (dist (J (F^[n] x)) (F^[n] x) / 2)^2 ≤ δ^2 := by
  have h := pulseDistance F J hF δ close x start n
  have d : 0 ≤ dist (J (F^[n] x)) (F^[n] x) := dist_nonneg
  exact pow_le_pow_left₀ (by linarith) (by linarith) 2

theorem severalBlocks (K n B : ℝ) (hn : 0 < n) (hb : 0 < B) :
    B * (K / (B * n))^2 = K^2 / (B * n^2) := by
  field_simp

theorem necessarySpeed (K n B target ε actual : ℝ)
    (hn : 0 < n) (hb : 0 < B)
    (upper : actual ≤ K^2 / (B * n^2)) (fit : target - actual ≤ ε) :
    (target - ε) * (B * n^2) ≤ K^2 := by
  have h : 0 < B * n^2 := mul_pos hb (pow_pos hn 2)
  exact (le_div_iff₀ h).mp (le_trans (by linarith : target - ε ≤ actual) upper)

end Speed449

#print axioms Speed449.moved
#print axioms Speed449.preserve
#print axioms Speed449.pulseDistance
#print axioms Speed449.badProbability
#print axioms Speed449.severalBlocks
#print axioms Speed449.necessarySpeed
