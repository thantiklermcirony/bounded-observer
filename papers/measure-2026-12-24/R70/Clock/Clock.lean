import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace RingEnergy

theorem sideways (t u v ut ux vx : ℝ) (h : t*ut+u=t*vx) :
    t*(u*ux+v*vx)=u*v+t*(ut*v+u*ux) := by
  linear_combination -v * h

theorem timeLaw (t u v ut ux vx : ℝ) (h : t*ut+u=t*vx) :
    (u^2+v^2)/2+t*(u*ut+v*ux)-t*(ux*v+u*vx)=(v^2-u^2)/2 := by
  linear_combination u * h

theorem nullPairs (t u v : ℝ) :
    t*(u^2+v^2)/2+t*u*v=t*(u+v)^2/2 ∧
    t*(u^2+v^2)/2-t*u*v=t*(u-v)^2/2 := by constructor <;> ring

theorem sourceBounds (u v : ℝ) :
    -(u^2+v^2)/2 ≤ (v^2-u^2)/2 ∧ (v^2-u^2)/2 ≤ (u^2+v^2)/2 := by
  constructor <;> nlinarith [sq_nonneg u,sq_nonneg v]

theorem diamond (F L U l₁ l₂ u₁ u₂ : ℝ)
    (a : F=l₁+u₁) (b : F=l₂+u₂) (hL : L=l₁+l₂) (hU : U=u₁+u₂) :
    2*F=L+U := by linarith

theorem bounds (F L U J lowL lowU hiL hiU : ℝ)
    (h : 2*F=L+U) (l : lowL*J≤L) (u : lowU*J≤U)
    (l' : L≤hiL*J) (u' : U≤hiU*J) :
    (lowL+lowU)/2*J≤F ∧ F≤(hiL+hiU)/2*J := by
  constructor <;> linarith

theorem uniqueJets (F J c : ℝ) (hc : 0<c) (h : c*J≤F) (hF : F=0) (hj : 0≤J) :
    J=0 := by nlinarith

theorem residual (t r u v : ℝ) :
    r^2*t*(u^2+v^2)/2-r^2*t*u^2/2=r^2*t*v^2/2 := by ring

theorem pilot (r t u v M : ℝ) (ht : 0<t) :
    r^2*t*(u+M/t)*v=r^2*(t*u+M)*v := by
  field_simp

theorem signRecovery (D y x z : ℝ) (h : D=y*x) (k : D=y*z) (hy : y≠0) :
    x=z := mul_left_cancel₀ hy (h.symm.trans k)

theorem noPhase (r t u v : ℝ) :
    r^2*t*((-u)^2+(-v)^2)=r^2*t*(u^2+v^2) ∧
    r^2*t*(-u)*(-v)=r^2*t*u*v := by constructor <;> ring

theorem contrast (x y : ℝ) (hx : 0<x) (hy : 0<y) :
    ((x-1)/(x+1)+(y-1)/(y+1))=
    (x*y-1)/(x*y+1)*(1+(x-1)/(x+1)*((y-1)/(y+1))) := by
  field_simp
  ring

end RingEnergy

#print axioms RingEnergy.sideways
#print axioms RingEnergy.timeLaw
#print axioms RingEnergy.nullPairs
#print axioms RingEnergy.sourceBounds
#print axioms RingEnergy.diamond
#print axioms RingEnergy.bounds
#print axioms RingEnergy.uniqueJets
#print axioms RingEnergy.residual
#print axioms RingEnergy.pilot
#print axioms RingEnergy.signRecovery
#print axioms RingEnergy.noPhase
#print axioms RingEnergy.contrast
