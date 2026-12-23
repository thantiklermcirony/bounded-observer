import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace TwinCheck

noncomputable def response (z r u k : ℝ) : ℝ := z+r*(k*u+k^2/2)

theorem matchEnergy (r l u v : ℝ) :
    (r-2*l^2)*(u^2+v^2)/2+((l*u)^2+(l*v)^2)=r*(u^2+v^2)/2 := by ring

theorem matchMomentum (r l u v : ℝ) :
    (r-2*l^2)*u*v+2*(l*u)*(l*v)=r*u*v := by ring

theorem curvature (z r u k : ℝ) :
    response z r u k+response z r u (-k)-2*response z r u 0=r*k^2 := by
  unfold response
  ring

theorem slope (z r u k : ℝ) :
    response z r u k-response z r u (-k)=2*r*k*u := by
  unfold response
  ring

theorem localPhase (z r u k : ℝ) (hr : 0<r) (hk : 0<k) :
    (response z r u k-response z r u (-k))/(2*r*k)=u := by
  rw [slope]
  field_simp

theorem localGradient (z r v k : ℝ) (hr : 0<r) (hk : 0<k) :
    ((z+r*k*v)-(z-r*k*v))/(2*r*k)=v := by
  field_simp
  ring

theorem hiddenCost (t x y : ℝ) (ht : 0<t) :
    0≤t*(x^2+y^2) := mul_nonneg ht.le (by nlinarith)

theorem bound (a b c e : ℝ) (ha : |a|≤e) (hb : |b|≤e) (hc : |c|≤e) :
    |a+b-2*c|≤4*e := by
  rw [abs_le] at ha hb hc ⊢
  constructor <;> linarith

theorem separated (x y p q e : ℝ) (d : 8*e<x-y)
    (a : |p-x|≤4*e) (b : |q-y|≤4*e) : q<p := by
  rw [abs_le] at a b
  linarith

theorem lostControl (r l u k : ℝ) :
    (r-2*l^2)*(u+k)^2+2*(l*(u+k))^2=r*(u+k)^2 := by ring

end TwinCheck

#print axioms TwinCheck.matchEnergy
#print axioms TwinCheck.matchMomentum
#print axioms TwinCheck.curvature
#print axioms TwinCheck.slope
#print axioms TwinCheck.localPhase
#print axioms TwinCheck.localGradient
#print axioms TwinCheck.hiddenCost
#print axioms TwinCheck.bound
#print axioms TwinCheck.separated
#print axioms TwinCheck.lostControl
