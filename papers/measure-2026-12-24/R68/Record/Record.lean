import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace LocalRecord

theorem positiveSpeed (b g : ℝ) (h : b^2*g < 1) : 0 < 1-b^2*g := by linarith

theorem sameEnergy (Q : ℝ) (j : ℝ) (hj : j = -1 ∨ j = 0 ∨ j = 1) :
    (j*Q)^2+((1-j^2)*Q)^2=Q^2 := by
  rcases hj with h|h|h <;> rw [h] <;> ring

theorem relativePhase (j Q a J : ℝ) :
    j*Q*a*J+(-j*Q)*(-a)*J = j*(2*Q*a*J) := by ring

theorem unresolvedLoss (p q w : ℝ) (hp : 0≤p) (hq : 0≤q)
    (hq1 : q≤1) (hw : 0≤w) :
    1-(1-p)*(1-q)*(1-w) ≤ p+q+w := by
  have h : (1-p)*(1-q) ≤ 1 := by
    nlinarith [mul_nonneg hp (sub_nonneg.mpr hq1)]
  nlinarith [mul_nonneg hp hq, mul_nonneg (sub_nonneg.mpr h) hw]

theorem twirl (x d : ℝ) :
    (3*x^2+2*(x+d)^2+2*(x-d)^2+(x+2*d)^2+(x-2*d)^2)/9 =
    x^2+4*d^2/3 := by ring

theorem addedMass (J h l e a : ℝ) (hJ : 0<J) (hh : 0<h)
    (ha : a ≤ l^2*e^2) :
    (4*a/3)/(2*J*h^2) ≤ 2*l^2*e^2/(3*J*h^2) := by
  field_simp
  nlinarith

theorem firstShell (E m n : ℝ) (he : 0<E) :
    ((E^2+m^2-n^2)/(2*E))^2-m^2 =
    ((E^2-(m+n)^2)*(E^2-(m-n)^2))/(4*E^2) := by
  field_simp
  ring

theorem energyClosed (E m n : ℝ) (he : 0<E) :
    (E^2+m^2-n^2)/(2*E)+(E^2+n^2-m^2)/(2*E) = E := by
  field_simp
  ring

theorem canSeparate (E m n : ℝ) (hm : 0<m) (hn : 0<n) (he : m+n<E) :
    0 < ((E^2-(m+n)^2)*(E^2-(m-n)^2))/(4*E^2) := by
  have h : 0<E := by linarith
  have h1 : 0<E^2-(m+n)^2 := by nlinarith
  have h2 : 0<E^2-(m-n)^2 := by nlinarith [mul_pos hm hn]
  exact div_pos (mul_pos h1 h2) (mul_pos (by norm_num) (pow_pos h 2))

end LocalRecord

#print axioms LocalRecord.positiveSpeed
#print axioms LocalRecord.sameEnergy
#print axioms LocalRecord.relativePhase
#print axioms LocalRecord.unresolvedLoss
#print axioms LocalRecord.twirl
#print axioms LocalRecord.addedMass
#print axioms LocalRecord.firstShell
#print axioms LocalRecord.energyClosed
#print axioms LocalRecord.canSeparate
