import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.Normed.Operator.LinearIsometry
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Gate
open Finset
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

-- On an edge, U.symm is the inverse of the surjective complex isometry.
def edge (U : E ≃ₗᵢ[ℂ] E) (x y : E) : ℝ := ‖y - U x‖^2

theorem positive (U : E ≃ₗᵢ[ℂ] E) (x y : E) : 0 ≤ edge U x y := sq_nonneg _

theorem untwist (U : E ≃ₗᵢ[ℂ] E) (x y : E) :
    ‖y-U x‖^2 = ‖U.symm y-x‖^2 := by
  rw [← U.symm.norm_map (y-U x),map_sub,U.symm_apply_apply]

theorem reverse (U : E ≃ₗᵢ[ℂ] E) (x y : E) : edge U x y = edge U.symm y x := by
  rw [edge,edge,untwist,norm_sub_rev]

theorem perfect (U : E ≃ₗᵢ[ℂ] E) (x y : E) :
    edge U x y = 0 ↔ y = U x := by
  simp [edge,sub_eq_zero]

theorem undo (U : E ≃ₗᵢ[ℂ] E) (x y : E) : y = U x ↔ U.symm y = x :=
  ⟨fun h => by rw [h,U.symm_apply_apply],fun h => by rw [← h,U.apply_symm_apply]⟩

theorem norm_one_side (U : E ≃ₗᵢ[ℂ] E) (x y : E) :
    ‖U x - U y‖ = ‖x-y‖ := by
  rw [← map_sub,U.norm_map]

theorem conjugate (U : E ≃ₗᵢ[ℂ] E) (H : E → E) (x : E) :
    U.symm (H (U x))-H x = U.symm (H (U x)-U (H x)) := by
  rw [map_sub,U.symm_apply_apply]

theorem commutator (U : E ≃ₗᵢ[ℂ] E) (H : E → E) (x : E) :
    ‖U.symm (H (U x))-H x‖ = ‖H (U x)-U (H x)‖ := by
  rw [conjugate,U.symm.norm_map]

theorem commutator_bound (U : E ≃ₗᵢ[ℂ] E) (H : E → E) {C : ℝ}
    (h : ∀ x, ‖H (U x)-U (H x)‖ ≤ C*‖x‖) (x : E) :
    ‖U.symm (H (U x))-H x‖ ≤ C*‖x‖ := by
  rw [commutator]; exact h x

theorem adjoint (U : E ≃ₗᵢ[ℂ] E) (x y : E) :
    inner ℂ (U x) y = inner ℂ x (U.symm y) := by
  simpa using U.inner_map_map x (U.symm y)

theorem expansion (U : E ≃ₗᵢ[ℂ] E) (x y : E) :
    edge U x y = ‖y‖^2 - 2*(inner ℂ y (U x)).re + ‖x‖^2 := by
  rw [edge,norm_sub_sq (𝕜 := ℂ),U.norm_map]
  rfl

-- A single crossing lies between integer sites -1 and 0.
def dress (U : E ≃ₗᵢ[ℂ] E) (ψ : ℤ → E) (j : ℤ) :=
  if j < 0 then ψ j else U (ψ j)

def energy (U : E ≃ₗᵢ[ℂ] E) (ψ : ℤ → E) (j : ℤ) :=
  if j = -1 then edge U (ψ j) (ψ (j+1)) else ‖ψ (j+1)-ψ j‖^2

theorem local_norm (U : E ≃ₗᵢ[ℂ] E) (ψ : ℤ → E) (j : ℤ) :
    ‖dress U ψ j‖ = ‖ψ j‖ := by
  unfold dress
  split <;> simp

theorem gauge (U : E ≃ₗᵢ[ℂ] E) (ψ : ℤ → E) (j : ℤ) :
    energy U (dress U ψ) j = ‖ψ (j+1)-ψ j‖^2 := by
  rcases lt_trichotomy j (-1) with lt | eq | gt
  · simp [energy,dress,lt.ne,show j < 0 by omega,show j+1 < 0 by omega]
  · subst j
    simp [energy,dress,edge,norm_one_side]
  · simp [energy,dress,gt.ne',show ¬ j < 0 by omega,show ¬ j+1 < 0 by omega,norm_one_side]

theorem finite_sum (U : E ≃ₗᵢ[ℂ] E) (ψ : ℤ → E) (s : Finset ℤ)
    {a : ℝ} (ha : 0 < a) :
    0 ≤ (∑ j ∈ s, energy U ψ j)/(2*a) ∧
      (∑ j ∈ s, energy U (dress U ψ) j)/(2*a) =
        (∑ j ∈ s, ‖ψ (j+1)-ψ j‖^2)/(2*a) := by
  constructor
  · refine div_nonneg (sum_nonneg ?_) (by positivity)
    intro j _
    unfold energy
    split
    · exact positive _ _ _
    · exact sq_nonneg _
  · simp_rw [gauge]

-- Full nearest-neighbor stencil, in units of 1/(2a).
def free (ψ : ℤ → E) (j : ℤ) := ψ j + ψ j - ψ (j-1) - ψ (j+1)
def link (U : E ≃ₗᵢ[ℂ] E) (ψ : ℤ → E) (j : ℤ) :=
  ψ j + ψ j - (if j = 0 then U (ψ (j-1)) else ψ (j-1)) -
    (if j = -1 then U.symm (ψ (j+1)) else ψ (j+1))

theorem stencil (U : E ≃ₗᵢ[ℂ] E) (ψ : ℤ → E) :
    link U (dress U ψ) = dress U (free ψ) := by
  funext j
  rcases lt_trichotomy j (-1) with lt | eq | gt
  · simp [link,free,dress,lt.ne,show j ≠ 0 by omega,show j < 0 by omega,
       show j-1 < 0 by omega,show j+1 < 0 by omega]
  · subst j
    simp [link,free,dress]
  · by_cases h : j = 0
    · subst j
      simp [link,free,dress]
    · simp [link,free,dress,gt.ne',h,show ¬ j < 0 by omega,
        show ¬ j-1 < 0 by omega,show ¬ j+1 < 0 by omega]

-- No continuity estimate for a product of generators is required.
-- The actual update is evaluated on the common joint space at each step.
theorem sequential {X : Type*} [NormedAddCommGroup X] (A : ℕ → X → X)
    (x y : ℕ → X) (ε : ℕ → ℝ) {δ : ℝ}
    (initial : ‖x 0 - y 0‖ ≤ δ)
    (contract : ∀ i u v, ‖A i u - A i v‖ ≤ ‖u-v‖)
    (actual : ∀ i, x (i+1) = A i (x i))
    (defect : ∀ i, ‖A i (y i) - y (i+1)‖ ≤ ε i) (n : ℕ) :
    ‖x n-y n‖ ≤ δ + ∑ i ∈ range n, ε i := by
  induction n with
  | zero => simpa using initial
  | succ n ih =>
    rw [actual,sum_range_succ, ← add_assoc]
    exact (norm_sub_le_norm_sub_add_norm_sub _ (A n (y n)) _).trans
      (add_le_add ((contract n _ _).trans ih) (defect n))

theorem unitary_chain (A : ℕ → E ≃ₗᵢ[ℂ] E) (x y : ℕ → E)
    (ε : ℕ → ℝ) {δ : ℝ} (initial : ‖x 0-y 0‖ ≤ δ)
    (actual : ∀ i, x (i+1) = A i (x i))
    (defect : ∀ i, ‖A i (y i)-y (i+1)‖ ≤ ε i) (n : ℕ) :
    ‖x n-y n‖ ≤ δ + ∑ i ∈ range n, ε i :=
  sequential (fun i => A i) x y ε initial
    (fun i u v => (norm_one_side (A i) u v).le) actual defect n

theorem leakage (U : E ≃ₗᵢ[ℂ] E) (x : E) : ‖U x - x‖ ≤ 2*‖x‖ := by
  apply (norm_sub_le _ _).trans
  rw [U.norm_map,two_mul]

theorem tail {ι : Type*} (U : E ≃ₗᵢ[ℂ] E) (ψ : ι → E) (s : Finset ι)
    {r : ℝ} (cap : ∑ j ∈ s, ‖ψ j‖^2 ≤ r^2) :
    ∑ j ∈ s, ‖U (ψ j)-ψ j‖^2 ≤ 4*r^2 := by
  apply le_trans _ (mul_le_mul_of_nonneg_left cap (by norm_num : (0:ℝ) ≤ 4))
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  exact (pow_le_pow_left₀ (norm_nonneg _) (leakage U (ψ i)) 2).trans_eq (by ring)

end
end Gate

#print axioms Gate.positive
#print axioms Gate.untwist
#print axioms Gate.reverse
#print axioms Gate.perfect
#print axioms Gate.undo
#print axioms Gate.norm_one_side
#print axioms Gate.conjugate
#print axioms Gate.commutator
#print axioms Gate.commutator_bound
#print axioms Gate.adjoint
#print axioms Gate.expansion
#print axioms Gate.local_norm
#print axioms Gate.gauge
#print axioms Gate.finite_sum
#print axioms Gate.stencil
#print axioms Gate.sequential
#print axioms Gate.unitary_chain
#print axioms Gate.leakage
#print axioms Gate.tail
