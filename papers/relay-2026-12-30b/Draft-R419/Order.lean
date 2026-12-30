import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Order419

noncomputable def c₂ (s : ℂ) := s*(s-1)/2
noncomputable def c₃ (s : ℂ) := s*(s-1)*(s-2)/6
noncomputable def c₄ (s : ℂ) := s*(s-1)*(s-2)*(s-3)/24
noncomputable def c₅ (s : ℂ) := s*(s-1)*(s-2)*(s-3)*(s-4)/120

theorem second (A g c u v h : ℂ)
    (hh : (A+2)*h = 2*A+5*A*(A+1)*(A+2)/6) :
    2*g*A*c*u^2-(A+2)*u*(c*(A*(A+1)/2*v+h*g*u))+
    c₂ (A+2)*A*c*u*(v+2*g*u)-c₃ (A+2)*g*c*u^2=0 := by
  unfold c₂ c₃
  linear_combination -c*g*u^2 * hh

noncomputable def factorK (A h : ℂ) :=
  3*A-(A+4)*(2*h+2*A-1)+4*A*c₂ (A+4)-h*c₃ (A+4)+
  3*A*c₄ (A+4)-c₅ (A+4)

theorem third (A g c u v h : ℂ) :
    let x := c*(A*(A+1)/2*v+h*g*u)
    let l := A+4
    3*g^2*A*c*u^3-l*u*(2*g*u*x+2*g*A*c*u*v+(2*A-1)*g^2*c*u^2)+
    c₂ l*(v+2*g*u)*(2*g*A*c*u^2)-c₃ l*(g*u^2)*x+
    c₄ l*(2*g*u*v+3*g^2*u^2)*(A*c*u)-c₅ l*(g^2*u^3)*c =
    c*g^2*u^3*factorK A h := by
  dsimp [factorK,c₂,c₃,c₄,c₅]
  ring

def poly {F : Type*} [CommRing F] (y : F) :=
  y^6 + 24*y^5 + 235*y^4 + 1140*y^3 + 2644*y^2 + 2436*y

theorem polynomial (A h : ℂ)
    (hh : (A+2)*h = 2*A+5*A*(A+1)*(A+2)/6) :
    -45*(A+2)*factorK A h = poly (A-2) := by
  unfold factorK poly c₂ c₃ c₄ c₅
  linear_combination 45*(2*(A+4)+(A+4)*(A+3)*(A+2)/6) * hh

theorem positive (y : ℝ) (hy : 0 < y) : 0 < poly y := by
  unfold poly
  positivity

theorem recover (A g u h c : ℂ) (hg : g ≠ 0) (hu : u ≠ 0)
    (hh : (A+2)*h = 2*A+5*A*(A+1)*(A+2)/6)
    (hy : poly (A-2) ≠ 0)
    (obs : c*g^2*u^3*factorK A h = 0) : c = 0 := by
  have hk : factorK A h ≠ 0 := by
    intro e
    apply hy
    rw [← polynomial A h hh, e, mul_zero]
  by_contra hc
  exact (mul_ne_zero (mul_ne_zero (mul_ne_zero hc (pow_ne_zero 2 hg))
    (pow_ne_zero 3 hu)) hk) obs

end Order419

#print axioms Order419.second
#print axioms Order419.third
#print axioms Order419.polynomial
#print axioms Order419.positive
#print axioms Order419.recover
