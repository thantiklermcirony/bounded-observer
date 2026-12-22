import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace Budget

theorem carried (w u dw r rho gamma : ℝ) (rad : u = w+r*dw)
    (balance : 6*gamma*w^2+4*gamma*r*w*dw=rho) :
    gamma*(4*u*w+2*w^2)=rho := by
  rw [rad]
  linarith

theorem sphere (r w H G M dm rho : ℝ)
    (eq : r^3*(w^2-H^2)=2*G*M)
    (d : ℝ) (var : 3*r^2*(w^2-H^2)+2*r^3*w*d=2*G*dm)
    (dens : dm = 4*Real.pi*r^2*rho) :
    (w+r*d)*w*r^3 = H^2*r^3-G*M+4*Real.pi*G*r^3*rho := by
  rw [dens] at var
  linear_combination (r/2)*var - eq/2

theorem credit (t volume dq cost available : ℝ) (hv : 0 < volume)
    (energy : cost + t*dq + dq^2/(2*volume) ≤ available) :
    cost ≤ available + volume*t^2/2 := by
  have h : -(volume*t^2/2) ≤ t*dq + dq^2/(2*volume) := by
    field_simp
    nlinarith [sq_nonneg (volume*t+dq)]
  linarith

theorem amp (x y cost available c : ℝ) (hc : 0 < c)
    (bound : x^2+y^2 ≤ c*cost) (credit : cost ≤ available) :
    x^2+y^2 ≤ c*available :=
  bound.trans (mul_le_mul_of_nonneg_left credit hc.le)

theorem calibration (s e x y level : ℝ) (hs : e ≤ s)
    (ex : |x-s| ≤ e) (ey : |y-s| ≤ e) (bound : x^2+y^2 ≤ level) :
    2*(s-e)^2 ≤ level := by
  have hx : s-e ≤ x := by linarith [(abs_le.mp ex).1]
  have hy : s-e ≤ y := by linarith [(abs_le.mp ey).1]
  have hx' : (s-e)^2 ≤ x^2 := by gcongr
  have hy' : (s-e)^2 ≤ y^2 := by gcongr
  linarith

theorem work (Q T R E G : ℝ)
    (probe : E = -Q*T-R*G) (Q₁ G₁ : ℝ) (time : Q₁=Q*T)
    (space : G₁=R*G) : E+Q₁+G₁=0 := by linarith

theorem turn (Q F v s : ℝ) (hv : 0 < v)
    (decline : Q ≤ 1-s*F/v) (spent : v ≤ s*F) : Q ≤ 0 := by
  have : 1 ≤ s*F/v := (one_le_div hv).mpr spent
  linarith

#print axioms carried
#print axioms sphere
#print axioms credit
#print axioms amp
#print axioms calibration
#print axioms work
#print axioms turn

end Budget
