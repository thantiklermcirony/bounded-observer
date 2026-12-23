import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace AutonomousSource

theorem homogeneousPower (a b c p q : ℝ)
    (x : p=a*b*c^2) (y : b*q= -2*a*c) :
    2*p + 2*a*b*c^2 + 2*b^2*c*q = 0 := by
  linear_combination 2*x + 2*b*c*y

theorem transferShares (w p : ℝ) (h : w^2*(1-p^2)=1) (hw : 0<w) :
    p^2+1/w^2=1 := by
  field_simp
  nlinarith

theorem fractionalLaw (x y : ℝ) (h : 1+x*y≠0) :
    1-((x+y)/(1+x*y))^2=(1-x^2)*(1-y^2)/(1+x*y)^2 := by
  field_simp
  ring

theorem warpedCurvature (a q u c w : ℝ)
    (h : w^2=1+a^2*u^2) (g : c^2+q*u^2=1) :
    (a*c)^2+q*w^2=a^2+q := by
  linear_combination q*h+a^2*g

theorem radialLength (a u w : ℝ) (hw : 0<w) (h : w^2=1+a^2*u^2) :
    (a*u/w)^2 + w^2*(1/w^2)^2=1 := by
  field_simp
  linarith

theorem angularForces (a u c w : ℝ) (hw : 0<w) :
    a*u/w*(u*c)=w*(a*c)*(u/w)^2 ∧ (1/w^2)*(u*c)=u/w*(c/w) := by
  constructor <;> field_simp

theorem radialEnergy (p v acc u c : ℝ) (h : acc= -p*u*c) :
    2*v*acc+2*p*u^2+2*p*u*c*v=2*p*u^2 := by
  rw [h]
  ring

theorem geodesicConservation (x y dx dy : ℝ) (h : x*dx+y*dy=0) :
    2*x*dx+2*y*dy=0 := by linarith

theorem twoTimes (z s D E : ℝ) :
    (z*s+D)-4*(z*(s/4)+E)=D-4*E := by ring

theorem kernelDifference (s t : ℝ) :
    (s-t)-4*(s/4-t)=3*t := by ring

theorem powerIdentification (v k w j : ℝ) (hv : 0<v)
    (slope : v^2/2=w^2/2)
    (quartic : k^2*v^2/12=j^2*w^2/12) :
    k^2=j^2 := by
  have he : v^2=w^2 := by linarith
  rw [← he] at quartic
  apply mul_right_cancel₀ (pow_ne_zero 2 hv.ne')
  linarith

theorem curvatureIdentification (v k q r : ℝ) (hv : 0<v) (hk : k≠0)
    (sixth : k^2*v^2*(6-k^2-q*v^2)/90=k^2*v^2*(6-k^2-r*v^2)/90) :
    q=r := by
  apply mul_right_cancel₀ (mul_ne_zero (pow_ne_zero 2 hk) (pow_ne_zero 4 hv.ne'))
  linarith

theorem counterfeit (flat active gradient : ℝ) (h : flat<gradient) :
    let u := (active-flat)/(gradient-flat)
    (1-u)*flat+u*gradient=active := by
  dsimp
  have hh : 0<gradient-flat := sub_pos.mpr h
  field_simp
  ring

theorem withinBudget (flat active gradient : ℝ) (h : flat<active) (k : active<gradient) :
    0 < (active-flat)/(gradient-flat) ∧ (active-flat)/(gradient-flat)<1 := by
  have hz : 0<gradient-flat := by linarith
  exact ⟨div_pos (by linarith) hz,(div_lt_one hz).mpr (by linarith)⟩

theorem projectedHistory (z p s r : ℝ) :
    let A := r^2+2*r+3
    (z*s+p*(r^4-1))-A*(z*(s/2)+p*(r^2-1))+
      (2*A-4)*(z*(s/4)+p*(r-1))=0 := by
  dsimp
  ring

theorem errorPair (a b e : ℝ) (ha : |a|≤e) (hb : |b|≤e) :
    |a-4*b|≤5*e := by
  rw [abs_le] at ha hb ⊢
  constructor <;> linarith

theorem errorTriple (a b c e A : ℝ) (ha : |a|≤e) (hb : |b|≤e) (hc : |c|≤e)
    (h : 2≤A) (g : 1+A+(2*A-4)≤17) :
    |a-A*b+(2*A-4)*c|≤17*e := by
  have he : 0≤e := le_trans (abs_nonneg a) ha
  rw [abs_le] at ha hb hc ⊢
  have hp : 0≤A := by linarith
  have hq : 0≤2*A-4 := by linarith
  constructor <;> linarith [mul_le_mul_of_nonneg_left hb.1 hp,mul_le_mul_of_nonneg_left hb.2 hp,
    mul_le_mul_of_nonneg_left hc.1 hq,mul_le_mul_of_nonneg_left hc.2 hq,
    mul_le_mul_of_nonneg_right g he]

theorem separate (a b x y e : ℝ) (h : a+2*e<b)
    (hx : |x-a|≤e) (hy : |y-b|≤e) : x<y := by
  rw [abs_le] at hx hy
  linarith

end AutonomousSource

#print axioms AutonomousSource.homogeneousPower
#print axioms AutonomousSource.transferShares
#print axioms AutonomousSource.fractionalLaw
#print axioms AutonomousSource.warpedCurvature
#print axioms AutonomousSource.radialLength
#print axioms AutonomousSource.angularForces
#print axioms AutonomousSource.radialEnergy
#print axioms AutonomousSource.geodesicConservation
#print axioms AutonomousSource.twoTimes
#print axioms AutonomousSource.kernelDifference
#print axioms AutonomousSource.powerIdentification
#print axioms AutonomousSource.curvatureIdentification
#print axioms AutonomousSource.counterfeit
#print axioms AutonomousSource.withinBudget
#print axioms AutonomousSource.projectedHistory
#print axioms AutonomousSource.errorPair
#print axioms AutonomousSource.errorTriple
#print axioms AutonomousSource.separate
