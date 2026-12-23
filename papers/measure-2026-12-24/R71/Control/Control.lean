import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace Longitudinal

theorem sourceDifference (t u v dtt dtx dxx : ℝ)
    (wave : t*dtt+u=t*dxx) :
    (u^2+v^2)/2 + t*(u*dtt+v*dtx) - t*(dtx*v+u*dxx) =
      (v^2-u^2)/2 := by
  linear_combination u*wave

theorem tidalSign (tt xx lapse tau : ℝ)
    (h : lapse*tau= -(xx-tt)) : lapse*tau=tt-xx := by linarith

theorem recoverGram (a b c p q r : ℝ)
    (ht : a+c=p) (hx : b=q) (hd : c-a=r) :
    a=(p-r)/2 ∧ b=q ∧ c=(p+r)/2 := by
  constructor
  · linarith
  · constructor <;> linarith

theorem determinant (k u v b c : ℝ) :
    (k*u^2+2*b^2)*(k*v^2+2*c^2)-(k*u*v+2*b*c)^2 =
    2*k*(u*c-v*b)^2 := by ring

theorem denominator (k u v b c : ℝ) :
    (k*v^2+2*c^2)*u^2-2*(k*u*v+2*b*c)*u*v+(k*u^2+2*b^2)*v^2 =
    2*(u*c-v*b)^2 := by ring

theorem readout (k u v b c : ℝ) (hne : u*c-v*b≠0) :
    ((k*u^2+2*b^2)*(k*v^2+2*c^2)-(k*u*v+2*b*c)^2) /
      ((k*v^2+2*c^2)*u^2-2*(k*u*v+2*b*c)*u*v+(k*u^2+2*b^2)*v^2)=k := by
  rw [determinant,denominator]
  field_simp

theorem oneControlTwin (r b p q : ℝ) (hb : q=b*p) :
    (r-2*b^2)*p^2+2*q^2=r*p^2 := by rw [hb]; ring

theorem splitCost (p q r u : ℝ) :
    r*(p+q)^2+2*u^2 = r*p^2+r*q^2+2*r*p*q+2*u^2 := by ring

theorem extractCross (p q b c k : ℝ) :
    ((k*(p+q)^2+2*(b+c)^2) - (k*p^2+2*b^2) - (k*q^2+2*c^2))/2 =
      k*p*q+2*b*c := by ring

theorem secondDifference (a b d : ℝ) :
    (d+b+a/2)+(d-b+a/2)-2*d=a := by ring

theorem matrixRatio (a b c u v k : ℝ)
    (h : (a-k*u^2)*(c-k*v^2)-(b-k*u*v)^2=0)
    (pos : 0<c*u^2-2*b*u*v+a*v^2) :
    (a*c-b^2)/(c*u^2-2*b*u*v+a*v^2)=k := by
  apply (div_eq_iff (ne_of_gt pos)).mpr
  linear_combination h

theorem calibratedSplit (r u v m l : ℝ)
    (h : m=r*u^2+2*v^2) (hp : l=2*v^2) (hu : u≠0) :
    (m-l)/u^2=r := by rw [h,hp]; field_simp; ring

theorem leftRight (a b c d : ℝ) :
    (a-c)*(b+d)-(b-d)*(a+c)=2*(a*d-b*c) := by ring

theorem directionTransfer (a b c d : ℝ) (hne : a≠0) (h : a*d-b*c=0) :
    d=b/a*c := by
  field_simp
  linarith

theorem energySlope (E pos t : ℝ) (h : pos≤E) (ht : 0<t) :
    -E/(2*t^3) ≤ -pos/(2*t^3) := by
  field_simp
  linarith


theorem rankDrop (a b c d u v k : ℝ)
    (h : (a-k*u^2)*(c-k*v^2)-(b-k*u*v)^2=d) :
    (a*c-b^2)-k*(c*u^2-2*b*u*v+a*v^2)=d := by
  linear_combination h

theorem transport (t u v ut vx scale : ℝ)
    (wave : t*ut+u=t*vx) :
    scale*(u+v)/2+t*scale*(ut-vx)= -scale*(u-v)/2 := by
  linear_combination scale*wave

theorem momentum (a b c d : ℝ) :
    ((a+b)^2+(c+d)^2)-((a-b)^2+(c-d)^2)=4*(a*b+c*d) := by ring

theorem persistentLine (h loss s : ℝ)
    (h0 : 0<h) (hl : loss<1) (h1 : h≤s+loss*h) :
    0<(1-loss)*h ∧ (1-loss)*h≤s := by
  constructor
  · exact mul_pos (by linarith) h0
  · linarith

theorem crossAll (p q C : ℝ) (hp : 0≤p) (hq : 0≤q)
    (hp' : p≤C) (hq' : q≤C) :
    (∃ d, 0≤d ∧ d≤C/2 ∧ p-2*d=q) ∨
    (∃ d, 0≤d ∧ d≤C/2 ∧ p-2*d=q-C) := by
  by_cases h : q≤p
  · left
    exact ⟨(p-q)/2, by linarith, by linarith, by linarith⟩
  · right
    exact ⟨(p-q+C)/2, by linarith, by linarith, by linarith⟩

theorem contraction (z L : ℝ) (hz : 0≤z) (hl : L<1)
    (h : z≤L*z) : z=0 := by nlinarith

theorem stability (z L a : ℝ) (hl : L<1) (h : z≤a+L*z) :
    z≤a/(1-L) := by
  apply (le_div_iff₀ (by linarith : 0<1-L)).mpr
  linarith

theorem shortSlab (w C : ℝ) (h : w<C/2) :
    ∃ ε, 0<ε ∧ 2*(ε+w/2)<C/2 := by
  exact ⟨(C/2-w)/4,by linarith,by linarith⟩

theorem equalWeights (k l c q : ℝ) (h : k+2*l^2=c+2*q^2) (m : ℝ) :
    k*m^2+2*(l*m)^2=c*m^2+2*(q*m)^2 := by
  linear_combination m^2*h

end Longitudinal

#print axioms Longitudinal.sourceDifference
#print axioms Longitudinal.tidalSign
#print axioms Longitudinal.recoverGram
#print axioms Longitudinal.determinant
#print axioms Longitudinal.denominator
#print axioms Longitudinal.readout
#print axioms Longitudinal.oneControlTwin
#print axioms Longitudinal.splitCost
#print axioms Longitudinal.extractCross
#print axioms Longitudinal.secondDifference
#print axioms Longitudinal.matrixRatio
#print axioms Longitudinal.calibratedSplit
#print axioms Longitudinal.leftRight
#print axioms Longitudinal.directionTransfer
#print axioms Longitudinal.energySlope
#print axioms Longitudinal.rankDrop
#print axioms Longitudinal.transport
#print axioms Longitudinal.momentum
#print axioms Longitudinal.persistentLine
#print axioms Longitudinal.crossAll
#print axioms Longitudinal.contraction
#print axioms Longitudinal.stability
#print axioms Longitudinal.shortSlab
#print axioms Longitudinal.equalWeights
