import Mathlib

namespace Inside92.Potential

theorem noSpatial (κ A B X H : ℝ) (hk : 0 < κ) (hp : 0 < A+B)
    (jet : H + (1-κ*(A+B)/2)*X = 0) (curv : H = -X) : X = 0 := by
  have he : κ*(A+B)*X = 0 := by linarith
  exact (mul_eq_zero.mp he).resolve_left (mul_pos hk hp).ne'

theorem balance (q u w D κ A B Λ V : ℝ)
    (defD : D = 1-κ*(A+B)/2)
    (time : 3*(w*q-u^2) = -(Λ+κ*V)+κ*A*q^2)
    (space : 2*q^2-w*q+3*u^2 = Λ+κ*V+κ*B*q^2) :
    w*q + D*q^2 = 0 ∧ Λ+κ*V = 3*(u^2+D*q^2)+κ*A*q^2 := by
  constructor <;> rw [defD] <;> linarith

theorem conserved {q D : ℝ → ℝ} {x u w a : ℝ}
    (hq : HasDerivAt q u x) (hD : HasDerivAt D w x)
    (h : w = -a*q x) (hv : D x = u) :
    HasDerivAt (fun t => D t ^ 2 + a * (q t)^2) 0 x := by
  have r := (hD.pow 2).add ((hq.pow 2).const_mul a)
  convert r using 1
  simp [h,hv]
  ring

theorem periodicObstruction (D κ A B k : ℝ) (hk : 0 < κ) (hp : 0 < A+B)
    (defD : D = 1-κ*(A+B)/2) (freq : D = k^2) (nonzero : 1 ≤ |k|) : False := by
  nlinarith [mul_pos hk hp, sq_abs k]

end Inside92.Potential
open Inside92.Potential
#print axioms noSpatial
#print axioms balance
#print axioms conserved
#print axioms periodicObstruction
