import Mathlib

namespace Current
-- Invert the characteristic and clear denominators. All scalar variables are real.
theorem link (k a₃ b₁ b₂ c₁ c₂ c₃ : ℝ) :
    a₃ * (k^3*b₂ + 3*k*b₁) + 3*(k*c₂)*(c₁+k^2*c₃) =
    3*k*(a₃*b₁+c₂*c₁)+k^3*(a₃*b₂+3*c₂*c₃) := by ring

theorem curl (x y di dj : ℝ) :
    x*(y*di+y^3*dj)-y*(x*di+x^3*dj) = x*y*(y^2-x^2)*dj := by ring

theorem inverseJets (F G u : ℝ) :
    let d := F-u
    let E := G+3*u
    let B := d^2+4*u*d+u*E
    (B = F^2+(2*F+G)*u) ∧
      (2*d^2+2*u*d+B = 3*F^2+G*u) ∧ (2*d+E = 2*F+G+u) := by
  dsimp
  constructor
  · ring
  constructor <;> ring

def P (F G u : ℝ) :=
  (3*F^2+G*u)*(G+3*u)+3*(F^2+(2*F+G)*u)*(2*F+G+u)
def A (F G : ℝ) := 6*(F+G)
def B (F G : ℝ) := 4*(6*F^2+3*F*G+G^2)
def R (F G u : ℝ) :=
  (F-u)*(2*A F G*u+B F G)+6*P F G u

theorem quadratic (F G u : ℝ) :
    P F G u = A F G*(u^2+F^2)+B F G*u := by
  unfold P A B
  ring

theorem diagnostic (F G u : ℝ) :
    HasDerivAt (fun x => P F G x) (2*A F G*u+B F G) u := by
  simp_rw [quadratic]
  convert (((((hasDerivAt_id' u).pow 2).add_const (F^2)).const_mul
    (A F G)).add ((hasDerivAt_id' u).const_mul (B F G))) using 1
  ring

theorem derivative (F G u : ℝ) (ne : F-u ≠ 0) :
    HasDerivAt (fun x => P F G x/(F-x)^6) (R F G u/(F-u)^7) u := by
  convert (diagnostic F G u).div (((hasDerivAt_id' u).const_sub F).pow 6)
    (pow_ne_zero 6 ne) using 1
  simp only [Pi.pow_apply]
  unfold R
  field_simp
  ring

theorem diagCoeffs (F G u : ℝ) :
    R F G u = 4*A F G*u^2 + (2*F*A F G+5*B F G)*u +
      (F*B F G+6*F^2*A F G) := by
  unfold R
  rw [quadratic]
  ring

theorem threeZeros (a b c x y z : ℝ) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (e : a*x^2+b*x+c=0) (f : a*y^2+b*y+c=0) (g : a*z^2+b*z+c=0) :
    a = 0 ∧ b = 0 := by
  have s := (mul_eq_zero.mp (show (x-y)*(a*(x+y)+b)=0 by
    linear_combination e - f)).resolve_left (sub_ne_zero.mpr xy)
  have t := (mul_eq_zero.mp (show (x-z)*(a*(x+z)+b)=0 by
    linear_combination e - g)).resolve_left (sub_ne_zero.mpr xz)
  have ha := (mul_eq_zero.mp (show a*(y-z)=0 by
    linear_combination s - t)).resolve_right (sub_ne_zero.mpr yz)
  exact ⟨ha, by simpa [ha] using s⟩

theorem rigidity (F G x y z : ℝ) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (e : R F G x=0) (f : R F G y=0) (g : R F G z=0) :
    F = 0 ∧ G = 0 := by
  rw [diagCoeffs] at e f g
  obtain ⟨s,t⟩ := threeZeros _ _ _ _ _ _ xy xz yz e f g
  have ha : A F G = 0 := by linarith
  rw [ha] at t
  unfold B at t
  unfold A at ha
  have hg : G = -F := by linarith
  rw [hg] at t
  have hf : F = 0 := by nlinarith
  exact ⟨hf, by linarith⟩

theorem squareRoot (u : ℝ) (ne : 1+u ≠ 0) :
    -2*R (-1) 3 u/(-1-u)^7=96/(1+u)^5 := by
  rw [show -1-u = -(1+u) by ring]
  unfold R P A B
  field_simp
  ring

#print axioms link
#print axioms curl
#print axioms inverseJets
#print axioms quadratic
#print axioms diagnostic
#print axioms derivative
#print axioms diagCoeffs
#print axioms threeZeros
#print axioms rigidity
#print axioms squareRoot
end Current
