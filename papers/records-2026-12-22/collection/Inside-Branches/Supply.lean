import Fork
noncomputable section
open Contact Fork
namespace Supply

def triple (v : ℝ) := a v ^ 3 + b v ^ 3
def accept (v : ℝ) := speed v * triple v
def ratio (v : ℝ) := 1/(1+3*v^2)
def high (v : ℝ) := (3*v+v^3)/(1+3*v^2)

theorem weights (v : ℝ) :
    triple v = (1+3*v^2)/4 ∧ (a v^3 - b v^3) = triple v * high v ∧
    predict v 1 1 1 = high v ∧ predict v 1 1 (-1) = v := by
  unfold triple high a b predict Fork.linear cubic
  refine ⟨?_,?_,?_,?_⟩ <;> field_simp <;> ring

theorem bridge (v : ℝ) :
    4*accept v * ratio v = speed v ∧
    cubic v = 2*v*(ratio v-1)/3 ∧
    Fork.linear v = v*(1+2*ratio v)/3 ∧
    rho v = (4*ratio v-1)/3 := by
  rw [accept,(weights v).1]
  unfold ratio Fork.linear cubic rho
  refine ⟨?_,?_,?_,?_⟩ <;> field_simp <;> ring

theorem common (v : ℝ) :
    (a v^2+b v^2)*(a v^3+b v^3) = accept v ∧
    (a v^3+b v^3)*(a v^2-b v^2) = accept v * Repair.align v ∧
    (a v^2+b v^2)*(a v^3-b v^3) = accept v * high v ∧
    accept v*(a v-b v) = accept v*v := by
  have k := scales v
  refine ⟨by rw [accept,k.2.2.1,triple],?_,?_,by rw [k.2.1]⟩
  · rw [accept,mul_comm (speed v),mul_assoc,k.2.2.2.2.2.2.2,triple]
    unfold a b
    ring
  · rw [k.2.2.1,(weights v).2.1,accept,mul_assoc]

/-- Signs of the two extreme mixed-sector coefficients in the degree-six
Bernstein expansion pin down the remaining affine factor. -/
theorem forced (u w : ℝ) (f : 0 ≤ w-u) (g : 0 ≤ u-w) : u = w := by linarith

theorem polynomial (a b u w : ℝ) :
    b*(a^2+b^2)*(a^2-a*b+b^2)*(u*a+w*b) =
    u*a^5*b + (w-u)*a^4*b^2 + (2*u-w)*a^3*b^3 +
      (2*w-u)*a^2*b^4 + (u-w)*a*b^5 + w*b^6 := by ring

end Supply

#print axioms Supply.weights
#print axioms Supply.bridge
#print axioms Supply.common
#print axioms Supply.forced
#print axioms Supply.polynomial
