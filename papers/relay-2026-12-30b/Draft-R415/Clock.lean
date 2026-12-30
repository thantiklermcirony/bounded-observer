import Mathlib.Analysis.InnerProductSpace.Basic

/-! An algebraic clock. J is any finite scalar matrix and G is the family
of cumulative invertible gates. The polynomial identity does not require
unitarity. The application takes J Hermitian and G unitary. -/
namespace Clock415

variable {ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℂ V]

def step (J : ι → ι → ℂ) (a : ι → ℂ) (i : ι) := ∑ j, J i j * a j
def history (G : ι → V ≃ₗ[ℂ] V) (x : V) (a : ι → ℂ) (i : ι) := a i • G i x
def hop (J : ι → ι → ℂ) (G : ι → V ≃ₗ[ℂ] V) (v : ι → V) (i : ι) :=
  ∑ j, J i j • G i ((G j).symm (v j))

theorem transport (J : ι → ι → ℂ) (G : ι → V ≃ₗ[ℂ] V) (x : V) (a : ι → ℂ) :
    hop J G (history G x a) = history G x (step J a) := by
  funext i
  simp only [hop, history, step, Finset.sum_smul, map_smul,
    LinearEquiv.symm_apply_apply, mul_smul]

theorem powers (J : ι → ι → ℂ) (G : ι → V ≃ₗ[ℂ] V) (x : V) (a : ι → ℂ) (n : ℕ) :
    (hop J G)^[n] (history G x a) = history G x ((step J)^[n] a) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, transport]

theorem stationary (J : ι → ι → ℂ) (G : ι → V ≃ₗ[ℂ] V) (x : V) (a : ι → ℂ)
    (e : ℂ) (he : step J a = e • a) :
    hop J G (history G x a) = e • history G x a := by
  rw [transport, he]
  funext i
  simp [history, mul_smul]

omit [Fintype ι] in
theorem conditional (p : ι → ℝ) (r : Finset ι) (y : ι → ℝ) (v : ℝ)
    (same : ∀ i ∈ r, y i = v)
    (weight : 0 < ∑ i ∈ r, p i) :
    (∑ i ∈ r, p i*y i) / (∑ i ∈ r, p i) = v := by
  rw [div_eq_iff weight.ne', mul_comm, Finset.sum_mul]
  exact Finset.sum_congr rfl fun i hi => by rw [same i hi]

end Clock415

#print axioms Clock415.transport
#print axioms Clock415.powers
#print axioms Clock415.stationary
#print axioms Clock415.conditional
