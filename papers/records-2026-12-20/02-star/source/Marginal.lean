import Mathlib

/-!
# Response of the boundary mass in a finite symmetric model

Use the Dirichlet operator on deviations from unit boundary values.
Any cell-volume weights are absorbed into the source and stiffness matrix.
The main result takes a differentiable equilibrium branch and a solution
of the adjoint equation as inputs. It derives the measured mass derivative.
It neither presumes nor proves a physical clock interpretation.
-/
noncomputable section
open Filter Topology
namespace Marginal

/-- Local rescaling covariance forces the inverse source coupling. -/
theorem coupling (f : ℝ → ℝ) (norm : f 1 = 1)
    (scale : ∀ a z : ℝ, 0 < a → 0 < z → a^5 * f z = a^6 * f (a*z))
    {z : ℝ} (hz : 0 < z) : f z = 1/z := by
  have h := scale z 1 hz one_pos
  rw [norm, mul_one, mul_one, pow_succ z 5, mul_assoc] at h
  have e := mul_left_cancel₀ (pow_ne_zero 5 hz.ne')
    (show z^5 * 1 = z^5 * (z * f z) by simpa only [mul_one] using h)
  exact (eq_div_iff hz.ne').mpr ((mul_comm _ _).trans e.symm)

/-- The continuum identification is algebraic given the conformal scalar
curvature formula, the equilibrium equation, and the proper volume rule. -/
theorem curvature {z μ κ L : ℝ} (hz : 0 < z) (eq : L = κ * (μ / z)) :
    8 * L / z^5 = 8 * κ * (μ / z^6) := by
  rw [eq]
  field_simp

variable {ι : Type} [Fintype ι]
def op (L : ι → ι → ℝ) (z : ι → ℝ) (i : ι) : ℝ := ∑ j, L i j * z j

theorem reciprocity {L : ι → ι → ℝ} (sym : ∀ i j, L i j = L j i)
    (a b : ι → ℝ) : (∑ i, a i * op L b i) = ∑ i, b i * op L a i := by
  simp only [op, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [sym j i]
  ring

theorem marginal {L : ι → ι → ℝ} (sym : ∀ i j, L i j = L j i)
    {κ : ℝ} (hk : 0 < κ) (μ ψ dμ dψ χ : ι → ℝ) (pos : ∀ i, 0 < ψ i)
    (tangent : ∀ i, op L dψ i = κ * ((dμ i * ψ i - μ i * dψ i) / ψ i ^ 2))
    (adj : ∀ i, op L (fun j => 1 - χ j) i = κ * μ i * χ i / ψ i ^ 2) :
    (∑ i, (dμ i * ψ i - μ i * dψ i) / ψ i ^ 2) = ∑ i, (χ i / ψ i) * dμ i := by
  have pt : ∀ i, κ * ((dμ i * ψ i - μ i * dψ i) / ψ i ^ 2) -
      κ * ((χ i / ψ i) * dμ i) =
      (1 - χ i) * op L dψ i - dψ i * op L (fun j => 1 - χ j) i := by
    intro i
    rw [tangent, adj]
    have hi := pos i
    field_simp
    ring
  apply mul_left_cancel₀ hk.ne'
  rw [Finset.mul_sum, Finset.mul_sum, ← sub_eq_zero, ← Finset.sum_sub_distrib]
  simp_rw [pt]
  rw [Finset.sum_sub_distrib, reciprocity sym (fun i => 1 - χ i) dψ, sub_self]

/-- Differentiate the nonlinear equilibrium itself. The clock multiplier
χ/ψ is obtained without differentiating the solution of the adjoint equation. -/
theorem mass_derivative {L : ι → ι → ℝ} (sym : ∀ i j, L i j = L j i)
    {κ t : ℝ} (hk : 0 < κ) (μ ψ : ℝ → ι → ℝ) (dμ dψ χ : ι → ℝ)
    (hm : ∀ i, HasDerivAt (fun s => μ s i) (dμ i) t)
    (hp : ∀ i, HasDerivAt (fun s => ψ s i) (dψ i) t)
    (pos : ∀ i, 0 < ψ t i)
    (equilibrium : ∀ᶠ s in 𝓝 t, ∀ i, op L (fun j => ψ s j - 1) i = κ * (μ s i / ψ s i))
    (adj : ∀ i, op L (fun j => 1 - χ j) i = κ * μ t i * χ i / ψ t i ^ 2) :
    HasDerivAt (fun s => ∑ i, μ s i / ψ s i) (∑ i, (χ i / ψ t i) * dμ i) t := by
  have q (i : ι) : HasDerivAt (fun s => μ s i / ψ s i)
      ((dμ i * ψ t i - μ t i * dψ i) / ψ t i ^ 2) t :=
    (hm i).fun_div (hp i) (pos i).ne'
  have tang (i : ι) : op L dψ i =
      κ * ((dμ i * ψ t i - μ t i * dψ i) / ψ t i ^ 2) := by
    have h : HasDerivAt (fun s => op L (fun j => ψ s j - 1) i) (op L dψ i) t := by
      unfold op
      exact HasDerivAt.fun_sum (fun j _ => ((hp j).sub_const 1).const_mul (L i j))
    exact h.unique (((q i).const_mul κ).congr_of_eventuallyEq
      (equilibrium.mono (fun _ he => he i)))
  rw [← marginal sym hk (μ t) (ψ t) dμ dψ χ pos tang adj]
  exact HasDerivAt.fun_sum (fun i _ => q i)

#print axioms coupling
#print axioms curvature
#print axioms reciprocity
#print axioms marginal
#print axioms mass_derivative
end Marginal
