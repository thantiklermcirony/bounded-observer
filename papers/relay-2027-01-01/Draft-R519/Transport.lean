import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group

namespace Inside519.Transport

variable {V W U : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [NormedAddCommGroup W] [NormedSpace ℝ W] [NormedAddCommGroup U] [NormedSpace ℝ U]
    (T : V →ₗ[ℝ] W) (E : V →ₗ[ℝ] V) (F : W →ₗ[ℝ] W)

/-- The unit-input test bounds the defect at every scale. -/
theorem defect (ε : ℝ) (test : ∀ u, ‖u‖ = 1 → ‖T (E u) - F (T u)‖ ≤ ε) (x : V) :
    ‖T (E x) - F (T x)‖ ≤ ε * ‖x‖ := by
  by_cases zero : x = 0
  · simp [zero]
  have pos := norm_pos_iff.mpr zero
  have h := test (‖x‖⁻¹ • x) (norm_smul_inv_norm (𝕜 := ℝ) zero)
  rw [map_smul, map_smul, map_smul, map_smul, ← smul_sub, norm_smul,
    Real.norm_eq_abs, abs_of_pos (inv_pos.mpr pos)] at h
  rw [mul_comm]
  exact (inv_mul_le_iff₀ pos).mp h

/-- A gain bound on the selected input alone suffices for a relative
error bound on its transported record. No orthogonality is assumed. -/
theorem relative (ε g : ℝ) (hg : 0 < g)
    (test : ∀ u, ‖u‖ = 1 → ‖T (E u) - F (T u)‖ ≤ ε)
    (x : V) (gain : g * ‖x‖ ≤ ‖T x‖) :
    ‖T (E x) - F (T x)‖ ≤ ε / g * ‖T x‖ := by
  by_cases zero : x = 0
  · simp [zero]
  have he : 0 ≤ ε := (norm_nonneg _).trans (test _ (norm_smul_inv_norm (𝕜 := ℝ) zero))
  apply (defect T E F ε test x).trans
  have h := mul_le_mul_of_nonneg_left gain (div_nonneg he hg.le)
  rwa [← mul_assoc, div_mul_cancel₀ _ hg.ne'] at h

theorem fixed (ε g : ℝ) (hg : 0 < g)
    (test : ∀ u, ‖u‖ = 1 → ‖T (E u) - F (T u)‖ ≤ ε)
    (gain : ∀ v, g * ‖v‖ ≤ ‖T v‖) (x : V) (hx : E x = x) :
    ‖T x - F (T x)‖ ≤ ε / g * ‖T x‖ := by
  simpa only [hx] using relative T E F ε g hg test x (gain x)

/-- A surjective exact transport takes the whole first range onto the
second range. Neither endomorphism needs to be a projection. -/
theorem image (onto : Function.Surjective T) (square : ∀ x, T (E x) = F (T x)) :
    (LinearMap.range E).map T = LinearMap.range F := by
  ext y
  constructor
  · rintro ⟨z, ⟨x, rfl⟩, rfl⟩
    exact ⟨T x, (square x).symm⟩
  · rintro ⟨z, rfl⟩
    obtain ⟨x, rfl⟩ := onto z
    exact ⟨E x, ⟨x, rfl⟩, square x⟩

variable (S : W →ₗ[ℝ] U) (G : U →ₗ[ℝ] U)

/-- The defect of a composite is the transported first defect plus the
second defect evaluated on the transported input. -/
theorem chain (x : V) :
    (S.comp T) (E x) - G ((S.comp T) x) =
      S (T (E x) - F (T x)) + (S (F (T x)) - G (S (T x))) := by
  rw [LinearMap.comp_apply, LinearMap.comp_apply, map_sub, sub_add_sub_cancel]

theorem compose (first : ∀ x, T (E x) = F (T x)) (second : ∀ y, S (F y) = G (S y))
    (x : V) : (S.comp T) (E x) = G ((S.comp T) x) := by
  rw [LinearMap.comp_apply, LinearMap.comp_apply, first, second]

/-- Error propagation through a second chart, including its amplification
of the first chart's discrepancy. -/
theorem twoSteps (ε η L : ℝ) (hl : 0 ≤ L) (upper : ∀ y, ‖S y‖ ≤ L * ‖y‖)
    (first : ∀ u, ‖u‖ = 1 → ‖T (E u) - F (T u)‖ ≤ ε)
    (second : ∀ u, ‖u‖ = 1 → ‖S (F u) - G (S u)‖ ≤ η) (x : V) :
    ‖(S.comp T) (E x) - G ((S.comp T) x)‖ ≤ L * (ε * ‖x‖) + η * ‖T x‖ := by
  rw [chain T E F S G]
  exact (norm_add_le _ _).trans (add_le_add
    ((upper _).trans (mul_le_mul_of_nonneg_left (defect T E F ε first x) hl))
    (defect S F G η second (T x)))


/-- In four levels the two rank-four projections and the overlap
determine the sign mean. The moment contractions are inputs here. -/
theorem alignment (s inner d : ℝ) (mean : 20*s = 4+inner)
    (dist : d = 4+4-2*inner) : 2/5-s = d/40 := by
  linarith

theorem loss (s k t : ℝ) (moment : 20*s = k+t) (hk : 0 ≤ k) (ht : 0 ≤ t) :
    t ≤ 20*s ∧ (s = 0 ↔ k = 0 ∧ t = 0) := by
  refine ⟨by linarith, ?_⟩
  constructor
  · intro h
    constructor <;> linarith
  · rintro ⟨h,j⟩
    linarith

end Inside519.Transport

#print axioms Inside519.Transport.defect
#print axioms Inside519.Transport.relative
#print axioms Inside519.Transport.fixed
#print axioms Inside519.Transport.image
#print axioms Inside519.Transport.chain
#print axioms Inside519.Transport.compose
#print axioms Inside519.Transport.twoSteps
#print axioms Inside519.Transport.alignment
#print axioms Inside519.Transport.loss
