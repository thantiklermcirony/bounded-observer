import RecordLaw
import Mathlib.Analysis.InnerProductSpace.Basic

noncomputable section
open Complex Finset RecordLaw
open scoped InnerProductSpace
namespace Arrival
set_option maxHeartbeats 1600000

variable {ι E : Type*} [Fintype ι] [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def state (x : ι → ℝ) (a : ι → E) (t : ℝ) : E :=
  ∑ i, cexp (-(2:ℂ)*t*x i*I) • a i

variable {x : ι → ℝ} {a : ι → E} {Q : E →ₗ[ℂ] E} {n : ℕ}

theorem finish :
    state x a (Real.pi/2) = ∑ i, cexp (-(x i : ℂ)*Real.pi*I) • a i := by
  unfold state
  apply sum_congr rfl
  intro i _
  rw [ofReal_div, ofReal_ofNat, show -(2:ℂ)*(Real.pi/2)*(x i)*I =
    -(x i:ℂ)*Real.pi*I by ring]

theorem pairing (orth : ∀ i j, i ≠ j → ⟪a i, a j⟫_ℂ = 0)
    (self : ∀ u w, ⟪u,Q w⟫_ℂ = ⟪Q u,w⟫_ℂ)
    (hit : Q (state x a (Real.pi/2)) = state x a (Real.pi/2)) (i : ι) :
    ⟪state x a (Real.pi/2), Q (a i)⟫_ℂ =
    ↑(‖a i‖^2 : ℝ) * cexp (↑(x i * Real.pi)*I) := by
  rw [self, hit, finish, sum_inner, sum_eq_single i]
  · rw [inner_smul_left, inner_self_eq_norm_sq_to_K, ← exp_conj, map_mul,
      map_mul, map_neg, conj_ofReal, conj_ofReal, conj_I, ofReal_pow, ofReal_mul,
      neg_mul, neg_mul_neg, mul_comm]
    rfl
  · intro j _ h
    rw [inner_smul_left, orth j i h, mul_zero]
  · simp

theorem record
    (ground : ∃ i, x i = 0) (low : ∀ i, 0 ≤ x i)
    (active : ∀ i, a i ≠ 0) (orth : ∀ i j, i ≠ j → ⟪a i, a j⟫_ℂ = 0)
    (self : ∀ u w, ⟪u,Q w⟫_ℂ = ⟪Q u,w⟫_ℂ)
    (dark : ∀ k ≤ n, Q (∑ i, (x i:ℂ)^k • a i) = 0)
    (unit : ‖state x a (Real.pi/2)‖ = 1)
    (hit : Q (state x a (Real.pi/2)) = state x a (Real.pi/2)) :
    (∃ i, (n:ℝ)+1 ≤ x i) ∧
    ((∀ i, x i ≤ n+1) →
      (∀ k : ℕ, k ≤ n+1 → ∃ i, x i = k) ∧
      (∀ t : ℝ, ‖Q (state x a t)‖^2 = Real.sin t ^ (2*(n+1)))) := by
  have e : Event n x (fun i => ‖a i‖^2) (fun i => Q (a i))
      (innerₛₗ ℂ (state x a (Real.pi/2))) := by
    refine ⟨ground, low, fun i => pow_pos (norm_pos_iff.mpr (active i)) 2, ?_,
      pairing orth self hit, ?_⟩
    · intro k hk
      simpa only [map_sum, map_smul] using dark k hk
    · have f := (congrArg norm hit).trans unit
      rw [finish] at f
      simpa only [map_sum, map_smul] using f
  simpa only [state, map_sum, map_smul] using optimum e

end Arrival
#print axioms Arrival.finish
#print axioms Arrival.pairing
#print axioms Arrival.record
