import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace ThermalReference

-- The spectator is fixed. Both levels move by s relative to it.
theorem shiftedLine (x s l z : ℂ) :
    (z*(x+s+1/2)+(x+s-1/2)*z -
       Complex.I*l*(z*(x+s+1/2)-(x+s-1/2)*z))/2 =
       z*(x+s-Complex.I*(l/2)) := by ring

-- Coordinate identities suffice. Sum over orthogonal output coordinates.
theorem oppositeNull (r v : ℝ) :
    ((r+v)^2+(r-v)^2)/2-r^2=v^2 ∧
    ((r+v)^2-(r-v)^2)/4=r*v := by
  constructor <;> ring

noncomputable def power (a b c d u y : ℝ) := (a*u-d*y)^2+(b*u+c*y)^2

theorem routeInterference (a b c d u y : ℝ) :
    power a b c d u y=(a^2+b^2)*u^2+(c^2+d^2)*y^2+2*(b*c-a*d)*u*y := by
  unfold power
  ring

theorem swappedPower (a b c d u y : ℝ) :
    power a b c d u y+power c d a b u y =
      (a^2+b^2+c^2+d^2)*(u^2+y^2) := by
  unfold power
  ring

theorem directionDifference (a b c d u y : ℝ) :
    power a b c d u y-power c d a b u y =
      (a^2+b^2-(c^2+d^2))*(u^2-y^2)+4*(b*c-a*d)*u*y := by
  unfold power
  ring

theorem signWithoutLeak (a b c d u y : ℝ) :
    power a b (-c) (-d) u (-y)=power a b c d u y ∧
    power (-c) (-d) a b u (-y)=power c d a b u y := by
  unfold power
  constructor <;> ring

noncomputable def traceLine (k x y s : ℝ) := k*((x+s)^2+y^2)
noncomputable def curvature (m o p : ℝ) := (m+p-2*o)/2
noncomputable def tilt (m p : ℝ) := (p-m)/4

theorem parabola (k x y : ℝ) :
    curvature (traceLine k x y (-1)) (traceLine k x y 0) (traceLine k x y 1)=k ∧
    tilt (traceLine k x y (-1)) (traceLine k x y 1)=k*x := by
  unfold tilt curvature traceLine
  constructor <;> ring

theorem recoverOffset (k x t : ℝ) (positive : 0<k) (known : t=k*x) : t/k=x := by
  rw [known]
  field_simp

theorem squaredGain (k x l t o : ℝ) (positive : 0<k)
    (known : t=k*x) (zero : o=traceLine k x (l/2) 0) :
    4*(k*o-t^2)/k^2=l^2 := by
  rw [known,zero]
  unfold traceLine
  field_simp
  ring

theorem unitTest (k x l t o : ℝ) (positive : 0<k)
    (known : t=k*x) (zero : o=traceLine k x (l/2) 0) :
    4*(k*o-t^2)=k^2 ↔ l=1 ∨ l= -1 := by
  have eq := squaredGain k x l t o positive known zero
  rw [div_eq_iff (pow_ne_zero 2 (ne_of_gt positive))] at eq
  rw [eq]
  constructor
  · intro h
    have h1 : (l-1)*(l+1)*k^2=0 := by linear_combination h
    have h2 := (mul_eq_zero.mp h1).resolve_right (pow_ne_zero 2 (ne_of_gt positive))
    rcases mul_eq_zero.mp h2 with he|he
    · left; linarith
    · right; linarith
  · rintro (rfl|rfl) <;> ring

theorem fourthShift (k x y : ℝ) :
    traceLine k x y 2=3*traceLine k x y 1-3*traceLine k x y 0+traceLine k x y (-1) := by
  unfold traceLine
  ring

-- A constant background error is indistinguishable in the parabola alone.
theorem nullBias (k x y z s : ℝ) :
    traceLine k x y s+k*(z^2-y^2)=traceLine k x z s := by
  unfold traceLine
  ring

-- Complex coefficients k,h collect the two unknown real projections each.
theorem firstHarmonic (a b c d u y : ℂ) :
    a*u-d*y-Complex.I*(b*u+c*y) =
      (a-Complex.I*b)*u-Complex.I*(c-Complex.I*d)*y := by
  linear_combination -d*y*Complex.I_sq

noncomputable def tone (k h x y s : ℂ) := k*(x+s)-Complex.I*h*y

theorem twoTones (k h x y s : ℂ) :
    tone k h x y s + tone h k x y s = (k+h)*(x+s-Complex.I*y) ∧
    tone k h x y s - tone h k x y s = (k-h)*(x+s+Complex.I*y) := by
  unfold tone
  constructor <;> ring

theorem ratio (k z : ℂ) (seen : k≠0) : k*z/(k*(z+1)-k*z)=z := by
  rw [show k*(z+1)-k*z=k by ring]
  field_simp

theorem bothDark (k h : ℂ) (plus : k+h=0) (minus : k-h=0) : k=0 ∧ h=0 := by
  constructor
  · linear_combination plus/2+minus/2
  · linear_combination plus/2-minus/2

theorem imaginaryPart (x l : ℝ) :
    -2*((x:ℂ)-Complex.I*((l:ℂ)/2)).im=l ∧
     2*((x:ℂ)+Complex.I*((l:ℂ)/2)).im=l := by
  simp
  ring

-- The swap may have a reciprocal pair of phases p and q.
theorem reciprocalPhases (k h x y s p q : ℂ) (inverse : p*q=1) :
    tone k h x y s + tone (q*h) (p*k) x y s = (k+q*h)*(x+s-Complex.I*p*y) ∧
    tone k h x y s - tone (q*h) (p*k) x y s = (k-q*h)*(x+s+Complex.I*p*y) := by
  unfold tone
  constructor <;> linear_combination Complex.I*h*y*inverse

theorem phaseMagnitude (x y p : ℂ) (unit : ‖p‖=1) :
    ‖(x+Complex.I*p*y)-(x-Complex.I*p*y)‖=2*‖y‖ := by
  rw [show (x+Complex.I*p*y)-(x-Complex.I*p*y)=2*Complex.I*p*y by ring]
  simp [unit]

-- Unknown constant sensitivity on each whole route cancels in a route ratio.
theorem routeRatio (u k h x y : ℂ) (live : u≠0) (seen : k≠0) :
    u*tone k h x y 0 / (u*tone k h x y 1-u*tone k h x y 0) =
      x-Complex.I*y*h/k := by
  unfold tone
  rw [show u*(k*(x+1)-Complex.I*h*y)-u*(k*(x+0)-Complex.I*h*y)=u*k by ring]
  field_simp
  ring

theorem productTest (x y k h : ℂ) (seen : k≠0) (seen' : h≠0) :
    ((x-Complex.I*y*h/k)-x)*((x-Complex.I*y*k/h)-x)= -y^2 := by
  rw [show ((x-Complex.I*y*h/k)-x)*((x-Complex.I*y*k/h)-x)=Complex.I^2*y^2 by
        field_simp
        ring, Complex.I_sq]
  ring

theorem productCentre (x a b c d : ℝ) (realprod : (a-x)*d+(c-x)*b=0)
    (nonzero : b+d≠0) : (a*d+c*b)/(b+d)=x := by
  apply (div_eq_iff nonzero).mpr
  linear_combination realprod

-- A multiplier on the signal before the switch defeats all such readouts.
theorem upstreamGain (h l r : ℝ) (active : r≠0) : (h/r)*(r*l)=h*l := by
  field_simp

theorem upstreamEquality (h l h' l' : ℝ) (same : h*l=h'*l')
    {X : Type} (instrument : ℝ → X) : instrument (h*l)=instrument (h'*l') := by
  rw [same]

theorem signConvention (k h x y s : ℂ) :
    tone k (-h) x (-y) s=tone k h x y s ∧
    -tone (-h) k x (-y) s=tone h k x y s := by
  unfold tone
  constructor <;> ring

-- Two doublets, independent sensitivities and one unknown changing origin.
theorem changingCentreRatio (k x x' y : ℂ) (seen : k≠0) :
    k*(x-Complex.I*y)/(k*(x'-Complex.I*y)-k*(x-Complex.I*y)) =
     (x-Complex.I*y)/(x'-x) := by
  rw [show k*(x'-Complex.I*y)-k*(x-Complex.I*y)=k*(x'-x) by ring]
  exact mul_div_mul_left _ _ seen

theorem ratioComponents (x y t : ℝ) :
    (((x:ℂ)-Complex.I*(y:ℂ))/(t:ℂ)).re=x/t ∧
    (((x:ℂ)-Complex.I*(y:ℂ))/(t:ℂ)).im= -y/t := by
  rw [div_eq_mul_inv, ← Complex.ofReal_inv]
  rw [Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im]
  simp [div_eq_mul_inv]

theorem removeChange (x y t : ℝ) (seen : y≠0) (changed : t≠0) :
    -(x/t)/(-y/t)=x/y := by
  field_simp

theorem removeCentre (a b d y : ℝ) :
    (b+d)/y-(a+d)/y=(b-a)/y := by ring

theorem recoverTwoLines (a b l : ℝ) (different : b≠a) (active : l≠0) :
    2*(b-a)/((b-a)/(l/2))=l := by
  have ha := sub_ne_zero.mpr different
  field_simp

theorem heldSpectrum (a b a' b' y : ℝ) :
    (b'-a')*((b-a)/y)=(b-a)*((b'-a')/y) := by ring

theorem badShift (x s l m : ℂ) (scaled : m≠0) :
    x+m*s-Complex.I*l/2=m*(x/m+s-Complex.I*(l/m)/2) := by
  field_simp

#print axioms shiftedLine
#print axioms oppositeNull
#print axioms routeInterference
#print axioms swappedPower
#print axioms directionDifference
#print axioms signWithoutLeak
#print axioms parabola
#print axioms recoverOffset
#print axioms squaredGain
#print axioms unitTest
#print axioms fourthShift
#print axioms nullBias
#print axioms firstHarmonic
#print axioms twoTones
#print axioms ratio
#print axioms bothDark
#print axioms imaginaryPart
#print axioms reciprocalPhases
#print axioms phaseMagnitude
#print axioms routeRatio
#print axioms productTest
#print axioms productCentre
#print axioms upstreamGain
#print axioms upstreamEquality
#print axioms signConvention
#print axioms changingCentreRatio
#print axioms ratioComponents
#print axioms removeChange
#print axioms removeCentre
#print axioms recoverTwoLines
#print axioms heldSpectrum
#print axioms badShift

end ThermalReference
