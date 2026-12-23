import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Local algebra for the conformally flat initial constraints in three
space dimensions. The torus test integral and spectral projection are
analytic inputs. No convergence of quantum stresses is assumed in Lean.
-/
noncomputable section
namespace ReadConstraint

/-- For normal scalar velocity p/ψ⁶ and Euclidean gradient magnitude v.
The coordinate momentum density is p. -/
theorem scalar_weights {ψ p v : ℝ} (hp : 0 < ψ) :
    ψ^5 * ((p/ψ^6)^2+(v/ψ^2)^2) = p^2/ψ^7 + ψ*v^2 := by
  field_simp

/-- Each derivative of the weighted Hamiltonian constraint has this
remainder upon testing by f²/ψ. -/
theorem square_remainder {ψ f df dψ : ℝ} (hp : 0 < ψ) :
    8*df^2 - 8*dψ*(2*f*df/ψ - f^2*dψ/ψ^2) = 8*(df-f*dψ/ψ)^2 := by
  field_simp
  ring

/-- m is a lower bound on the integrated scalar-gradient contribution.
A longitudinal tent with radius 64t/m has core value at least 7/8.
X bounds the absolute trace multiplied by the squared conformal factor. -/
theorem tent_forces_trace {t m X : ℝ} (ht : 0 < t) (hm : 0 < m) (hx : 0 ≤ X)
    (ineq : (7/8 : ℝ)^2*m ≤ 16*t/(64*t/m) + (4/9)*X^2*t*(64*t/m)) :
    m/(8*t) < X := by
  by_contra! hc
  have hh : 8*t*X ≤ m := by
    rw [mul_comm]
    exact (le_div_iff₀ (by positivity)).mp hc
  have hs := pow_le_pow_left₀ (by positivity : 0 ≤ 8*t*X) hh 2
  field_simp at ineq
  nlinarith only [ineq, hs, sq_pos_of_pos hm]

/-- Constant mean curvature then requires a global source of at least
order m² times the aspect ratio. Here V = a*t, c ≤ ψ ≤ C. -/
theorem global_source {a t m X c C B : ℝ} (ha : 0 < a) (ht : 0 < t) (hm : 0 < m)
    (hc : 0 < c) (hC : 0 < C) (hx : m/(8*t) < X*C^2)
    (hB : 2/3*X^2*c^5*(a*t) ≤ B) :
    c^5*m^2*a/(96*C^4*t) < B := by
  have hp := (div_lt_iff₀ (by positivity)).mp hx
  have hs := pow_lt_pow_left₀ hp hm.le (by decide : (2:ℕ) ≠ 0)
  apply lt_of_lt_of_le _ hB
  field_simp
  nlinarith only [hs]

/-- Projection onto the positive Newton eigenfunction. An eigenvalue
times the coefficient reaching one is already impossible. -/
theorem spectral_limit {A Λ I J : ℝ} (hi : 0 < I) (hj : 0 < J)
    (h : J + A*Λ*I ≤ I) : A*Λ < 1 ∧ J/(1-A*Λ) ≤ I := by
  have hu : A*Λ < 1 := by
    by_contra! hh
    linarith [mul_le_mul_of_nonneg_right hh hi.le]
  refine ⟨hu, (div_le_iff₀ (by linarith)).mpr ?_⟩
  linarith

#print axioms scalar_weights
#print axioms square_remainder
#print axioms tent_forces_trace
#print axioms global_source
#print axioms spectral_limit
end ReadConstraint
