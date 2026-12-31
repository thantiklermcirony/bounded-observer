import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Linarith

namespace Inside524.Input

variable {E M : Type*} [AddCommMonoid M] [Module ℝ M]
variable (F : E → M →ₗ[ℝ] M) (π : M) (c : ℝ)

/-- The list is in reverse chronological order. -/
def branch : List E → M →ₗ[ℝ] M
  | [] => LinearMap.id
  | e :: tail => (F e).comp (branch tail)

theorem uniform (ref : ∀ e, F e π = c • π) (w : List E) :
    branch F w π = c ^ w.length • π := by
  induction w with
  | nil => simp [branch]
  | cons e w ih =>
    simp only [branch,LinearMap.comp_apply,ih,map_smul,ref,List.length_cons,
      pow_succ,mul_smul]

variable [PartialOrder M]

theorem order (positive : ∀ e, Monotone (F e)) (w : List E) :
    Monotone (branch F w) := by
  induction w with
  | nil => exact monotone_id
  | cons e w ih =>
    intro x y le
    exact positive e (ih le)

theorem probability (ref : ∀ e, F e π = c • π) (positive : ∀ e, Monotone (F e))
    (tr : M →ₗ[ℝ] ℝ) (good : Monotone tr) (norm : tr π = 1)
    (w : List E) (ρ : M) (d : ℝ) (start : ρ ≤ d • π) :
    tr (branch F w ρ) ≤ d * c ^ w.length := by
  have h := good (order F positive w start)
  simpa only [map_smul,uniform F π c ref,norm,smul_eq_mul,mul_one] using h

theorem exhausted (ref : ∀ e, F e π = c • π) (positive : ∀ e, Monotone (F e))
    (tr : M →ₗ[ℝ] ℝ) (faithful : ∀ x, x ≤ π → tr x = 1 → x = π)
    (w : List E) (ρ : M) (d : ℝ) (start : ρ ≤ d • π)
    (limit : d * c ^ w.length = 1) (perfect : tr (branch F w ρ) = 1)
    (next : List E) :
    branch F next (branch F w ρ) = c ^ next.length • π := by
  have h := order F positive w start
  rw [map_smul,uniform F π c ref,← mul_smul,limit,one_smul] at h
  rw [faithful _ h perfect,uniform F π c ref]

theorem reflection {G : Type*} [AddCommGroup G] (a y : G) :
    a - (a - y) = y ∧ (a - y) + y = a := by
  exact ⟨sub_sub_cancel _ _, sub_add_cancel _ _⟩

end Inside524.Input

#print axioms Inside524.Input.uniform
#print axioms Inside524.Input.order
#print axioms Inside524.Input.probability
#print axioms Inside524.Input.exhausted
#print axioms Inside524.Input.reflection
