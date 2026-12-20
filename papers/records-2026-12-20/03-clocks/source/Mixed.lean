import Mathlib
/-!
The work residual W = ∂t M + A p ∂t R, with x the material label.
Here e=ρ+p, u=U, v=∂t R, x=R', z=∂t Γ / Γ, l=N'/N,
s=D_t B/B, m=G_tx and w=∂x W. The formula for the Einstein tensor
and the derivatives of the particle and mass constraints are inputs.
-/
noncomputable section
namespace MixedResidual

theorem identity {A R N x e u ux l px s z m w : ℝ}
    (clock : e*l = -px)
    (scale : x*z = N*(l*u + ux - x*s))
    (work : w = A*x*e*z + A*px*N*u)
    (mixed : R*m = 2*N*(x*s - ux)) :
    w = -(A*R*e/2)*m := by
  linear_combination work + A*e*scale + A*N*u*clock + A*e/2*mixed

theorem iff_zero {A R e m w : ℝ} (hA : 0 < A) (hR : 0 < R) (he : 0 < e)
    (eq : w = -(A*R*e/2)*m) : w = 0 ↔ m = 0 := by
  rw [eq, mul_eq_zero, or_iff_right (neg_ne_zero.mpr (by positivity))]

#print axioms identity
#print axioms iff_zero
end MixedResidual
