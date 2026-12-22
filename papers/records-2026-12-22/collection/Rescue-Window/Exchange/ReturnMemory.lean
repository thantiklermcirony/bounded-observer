import Mathlib

namespace ReturnMemory
noncomputable section

/-- Signs matter even when both times have identical present correlations. -/
theorem residual (r s : ℝ) :
    (1-r^2)^2 - (s-r^2)^2 = 1 - 2*r^2 + 2*r^2*s - s^2 := by ring

/-- Cost of any predictor, using residual variance V and covariance C. -/
theorem least {V : ℝ} (C a : ℝ) (hv : 0 < V) :
    V - C^2/V ≤ V - 2*a*C + a^2*V := by
  have q := sq_nonneg (a*V-C)
  field_simp
  nlinarith

theorem gain {V C : ℝ} (h : 0 < V) :
    (V - (V-C^2/V))/V = (C/V)^2 := by
  field_simp
  ring

theorem oneBit {C V L : ℝ} (h : 0 < V) (signMoment : L^2*V = 2*C^2/Real.pi) :
    L^2/V = (2/Real.pi)*(C/V)^2 := by
  have hp := Real.pi_pos
  field_simp at signMoment ⊢
  nlinarith

theorem identity (r : ℝ) :
    4*((1+r)/2)*((1-r)/2) = 1-r^2 := by ring

theorem oneMode (k a : ℝ) :
    (k*a)*(k*a^3) - (k*a^2)^2 = 0 := by ring

theorem twoModes (u v a b : ℝ) :
    (u*a+v*b)*(u*a^3+v*b^3) - (u*a^2+v*b^2)^2 = u*v*a*b*(a-b)^2 := by ring

theorem noise (u a : ℝ) :
    u*a^2 - (u*a)^2 = u*(1-u)*a^2 := by ring

#print axioms residual
#print axioms least
#print axioms gain
#print axioms oneBit
#print axioms identity
#print axioms oneMode
#print axioms twoModes
#print axioms noise
end
end ReturnMemory
