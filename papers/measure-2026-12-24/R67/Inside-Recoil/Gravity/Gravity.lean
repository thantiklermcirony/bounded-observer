import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace RecoilingGravity
open MeasureTheory
open scoped Interval

theorem symbol_conserved (t x y z : ℝ) :
    -t*(x^2-y^2)+x*(t*x)-y*(t*y)=0 ∧
    -t*(t*x)+x*(t^2-z^2)+z*(z*x)=0 ∧
    t*(t*y)-y*(t^2-z^2)-z*(z*y)=0 ∧
    x*(z*x)-y*(z*y)-z*(x^2-y^2)=0 := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem test_wave (t x y z a b c d e f : ℝ)
    (null : -t^2+x^2+y^2+z^2=0)
    (tr : a+b+c=0) (p : a*x+d*y+e*z=0) (q : d*x+b*y+f*z=0) :
    (a-b)*(t^2-z^2)-c*(x^2-y^2)+2*e*z*x-2*f*z*y = 0 := by
  linear_combination -(a-b)*null - (x^2-y^2)*tr + 2*x*p - 2*y*q

theorem quartic (e u F p k : ℝ)
    (curv : k^2=1) (law : F=1-k*u^2) (energy : p^2=e^2*(2-F)) :
    F*p^2=e^2*(1-u^4) := by
  rw [energy,law]
  linear_combination -e^2*u^4*curv

theorem matter_energy (p s θ Q₁ Q₂ Q₃ h₁ h₂ h₃ J R : ℝ) :
    p*(-θ*p-J)+s*(-θ*s-R)+p*J+s*R-h₁*Q₁-h₂*Q₂-h₃*Q₃ =
      -θ*(p^2+s^2)-h₁*Q₁-h₂*Q₂-h₃*Q₃ := by ring

theorem constraint (u v w p s a b c δ : ℝ) :
    (v+w)*(-(u+v+w)*u+δ*(1+a))+
    (u+w)*(-(u+v+w)*v+δ*(1+b))+
    (u+v)*(-(u+v+w)*w+δ*(1+c))-
    δ*(-(u+v+w)*(p^2+s^2)-u*a-v*b-w*c) =
    -2*(u+v+w)*(u*v+v*w+u*w-δ*(1+(p^2+s^2+a+b+c)/2)) := by ring

theorem shear (u v θ a b r e F : ℝ) :
    (-θ*u+1+a*(1+r+e^2*F))-(-θ*v+1+b*(1-r+e^2)) =
    -θ*(u-v)+(a-b)+r*(a+b)+e^2*(a*F-b) := by ring

theorem reciprocity {A P G W D H : ℝ → ℝ} {a b : ℝ}
    (ha : ∀ x ∈ [[a,b]], HasDerivAt A (P x) x)
    (hp : ∀ x ∈ [[a,b]], HasDerivAt P (G x) x)
    (hw : ∀ x ∈ [[a,b]], HasDerivAt W (D x) x)
    (hd : ∀ x ∈ [[a,b]], HasDerivAt D (H x) x)
    (ip : IntervalIntegrable P volume a b) (ig : IntervalIntegrable G volume a b)
    (id : IntervalIntegrable D volume a b) (ih : IntervalIntegrable H volume a b)
    (wa : W a = 0) (wb : W b = 0) (da : D a = 0) (db : D b = 0) :
    (∫ x in a..b, A x*H x) = (∫ x in a..b, G x*W x) := by
  rw [intervalIntegral.integral_mul_deriv_eq_deriv_mul ha hd ip ih,
      intervalIntegral.integral_mul_deriv_eq_deriv_mul hp hw ig id, wa,wb,da,db]
  ring

theorem transfer (q r e F : ℝ) :
    q*(r+e^2*F)=q*((r+e^2*(F-1))+e^2) := by ring

theorem charge_identifies (a b p q F : ℝ)
    (ha : a*F=p) (hb : b=p) (hn : p ≠ 0) (eq : a=b) :
    F=1 ∧ q*(F-1)=0 := by
  have h : F=1 := by
    apply mul_left_cancel₀ hn
    rw [eq,hb] at ha
    rw [ha,mul_one]
  rw [h]
  simp

theorem charge_difference (e F r : ℝ) :
    (r+e^2*F)*(r+e^2*(F-1)) - (r+e^2*(F-1)+e^2)*(F*r) =
      -(F-1)*(r-e^2)*(r+e^2*F) := by ring

theorem adapted_det (A B C D : ℝ) (h : A*C=D+B^2) :
    A*C-B^2=D := by linarith

theorem velocity_fixes_mixing (e A B b : ℝ) (he : e ≠ 0)
    (hv : A-e*B=A-e*b) : B=b := by
  apply mul_left_cancel₀ he
  linarith

theorem error_budget {θ δ α d : ℝ}
    (ha : 0 ≤ α) (hd : α ≤ (1:ℝ)/2^40)
    (len : δ ≤ 3600)
    (budget : |θ-d| ≤ (5/4)*(δ/2)*(960*(40+16)+2*26880*13)*α) :
    |θ-d| < 2/1000 := by
  apply lt_of_le_of_lt budget
  have b := mul_le_mul_of_nonneg_right len ha
  linarith

end RecoilingGravity
#print axioms RecoilingGravity.symbol_conserved
#print axioms RecoilingGravity.test_wave
#print axioms RecoilingGravity.quartic
#print axioms RecoilingGravity.matter_energy
#print axioms RecoilingGravity.constraint
#print axioms RecoilingGravity.shear
#print axioms RecoilingGravity.reciprocity
#print axioms RecoilingGravity.transfer
#print axioms RecoilingGravity.charge_identifies
#print axioms RecoilingGravity.charge_difference
#print axioms RecoilingGravity.adapted_det
#print axioms RecoilingGravity.velocity_fixes_mixing
#print axioms RecoilingGravity.error_budget
