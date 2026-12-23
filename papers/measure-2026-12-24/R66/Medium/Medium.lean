import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace LocalMaterial

theorem volumeCorrection (V n v : ℝ) (h : V*n=1) : (V*v)*n=v := by
  linear_combination v*h

theorem signal (e b k f g G : ℝ) (h : f*g = -k*G) :
    -(e^2*b*f*g) = k*e^2*b*G := by
  linear_combination -e^2*b*h

theorem eventMargin (r t m : ℝ) (hr : 0 < r) (ht : 14/100 ≤ t)
    (hm : (99/100)^2*r*t^2/2 ≤ m) : 9/1000*r < m := by
  have h : (14/100:ℝ)^2 ≤ t^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h hr.le]

theorem distinguish (r m w : ℝ) (h : 9/1000*r < m)
    (e : |m-w| < 45/10000*r) : 45/10000*r < w := by
  linarith [(abs_lt.mp e).2]

theorem ricci (R p q J b c v w : ℝ)
    (hr : R=v-w+p-q) (hp : p-q= -J-b) :
    R+J-(c-w)=v-c-b := by linarith

theorem rejectBias (X d e : ℝ)
    (hx : 51/1000*e < X) (hd : |d| ≤ 3/1000*e) :
    48/1000*e < X+d := by linarith [(abs_le.mp hd).1]

theorem compensatingTerm (P e g : ℝ) :
    P*(P+g)-(((P+g)-g)^2/2+e*g)=P^2/2+g*(P-e) := by ring

theorem referenceEnergy (e g : ℝ) : e^2/2+g*(e-e)=e^2/2 := by ring

theorem cancellation (R w v a c : ℝ) (h : 0 < R) (hw : w=R*v) :
    (a*c*w)/R - a*c*v = 0 := by
  rw [hw]
  field_simp
  ring

theorem nullMoment (r s c : ℝ) (h : r ≠ 0) (hc : c=s/r) :
    8*(s-c*r)=0 := by rw [hc, div_mul_cancel₀ _ h]; ring

theorem shiftedSquare (u c z a : ℝ) :
    (u+a*c*z)^2-u^2=2*u*a*c*z+a^2*c^2*z^2 := by ring

theorem phase (k j e a Z h p : ℝ) (hh : h ≠ 0)
    (cal : 3*e^2*a^2*Z=4*p*h) :
    k*j*e^2*a^2*Z/(2*h) = 2*p*k*j/3 := by
  field_simp
  linear_combination k*j*cal

theorem powers (t : ℝ) (h : t ≠ 0) :
    (t*t^6+(t^2)^2*t^3)/(t^6)=2*t ∧
    ((t^2)^8)/(t^6)=t^10 := by
  constructor <;> field_simp
  ring

theorem windingVolume (p e : ℝ) (hp : p ≠ 0) (he : e ≠ 0) :
    (2*p/e)^3*(e/(2*p))^3=1 := by field_simp

end LocalMaterial
#print axioms LocalMaterial.volumeCorrection
#print axioms LocalMaterial.signal
#print axioms LocalMaterial.eventMargin
#print axioms LocalMaterial.distinguish
#print axioms LocalMaterial.ricci
#print axioms LocalMaterial.rejectBias
#print axioms LocalMaterial.compensatingTerm
#print axioms LocalMaterial.referenceEnergy
#print axioms LocalMaterial.cancellation
#print axioms LocalMaterial.nullMoment
#print axioms LocalMaterial.shiftedSquare
#print axioms LocalMaterial.phase
#print axioms LocalMaterial.powers
#print axioms LocalMaterial.windingVolume
