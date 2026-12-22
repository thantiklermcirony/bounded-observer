import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Quantum

theorem energy (H b x y z : ℝ) :
    2*(b*z-H*x)+(-6*H*y-2*b*z) = -2*H*(x+3*y) := by ring

theorem rate (H b x y z : ℝ) :
    (3*(-6*H*y-2*b*z)-2*(b*z-H*x))/2 - (3*(-6*H*y)-2*(-H*x))/2 = -4*b*z := by ring

theorem curvatureVelocity (g b z : ℝ) :
    -g/2 * (2*b*z+3*(-2*b*z))=2*g*b*z := by ring

theorem determinant (H b x y z : ℝ) :
    (2*(b*z-H*x))*y+x*(-6*H*y-2*b*z)-2*z*(b*(y-x)-4*H*z)
       = -8*H*(x*y-z^2) := by ring

theorem constraint (H b x y z d g : ℝ) :
    2*H*(-g/2*(x+3*y+d))-g*((2*(b*z-H*x)+(-6*H*y-2*b*z))/2-H*d)=0 := by ring

theorem sumDet (x y z u v w : ℝ) :
    (x+u)*(y+v)-(z+w)^2 =
    2*(x*y-z^2)+2*(u*v-w^2)-((x-u)*(y-v)-(z-w)^2) := by ring

theorem covarianceScaling (a x y z : ℝ) :
    (a^2*x)*(a^6*y)-(a^4*z)^2=a^8*(x*y-z^2) := by ring

theorem productState (r z : ℝ) (h : r^2=1+z^2) :
    r*r-z*z=1 := by nlinarith

theorem clockFailures (p q u : ℝ) (hp : p ≥ 9394/10000)
    (hq : q ≥ 9077/10000) (hu : u ≤ 8631/10000) :
    p-u ≥ 763/10000 ∧ q-u ≥ 446/10000 := by constructor <;> linarith

theorem correction (D J e f : ℝ) (tr : J ≤ e + D + f) (d : D ≤ 72608/100000)
    (j : J ≥ 99431/100000) : 13411/100000 ≤ max e f := by
  linarith [le_max_left e f,le_max_right e f]

theorem mixing (s t p : ℝ) (h : 2*p*s=s-t) :
    (1-p)*s+p*(-s)=t := by linarith

theorem bernoulli (p : ℝ) : p*(1-p) ≤ 1/4 := by nlinarith [sq_nonneg (2*p-1)]

theorem excess (n v c f : ℝ) (h : v ≤ 1/4 + (n-1)*c)
    (h2 : f ≤ v) : f-1/4 ≤ (n-1)*c := by linarith

theorem variance600 (v c : ℝ) (hu : v ≤ 1/4 + 599*c)
    (hl : 4672785/10000000 ≤ v) : 3627/10000000 < c := by linarith

theorem variance100 (v c : ℝ) (hu : v ≤ 1/4 + 99*c)
    (hl : 3899664/10000000 ≤ v) : 14138/10000000 < c := by linarith

theorem varianceFloor (n g s w : ℝ) (hn : 0 < n)
    (h : g^2*n^2*s ≤ 4*n*w*(1-s)) (hs : s < 1) :
    n*g^2*s/(4*(1-s)) ≤ w := by
  rw [div_le_iff₀ (by linarith : 0 < 4*(1-s))]
  apply le_of_mul_le_mul_left _ hn
  linarith

theorem coordinateNoise (a b c d v w t : ℝ) (hw : 0 < w)
    (ht : t=3*d) (hv : v = a^2*w+b^2/(4*w)+c^2/12+3*d^2) :
    t^2/3 ≤ v := by
  rw [ht,hv]
  have h : 0 ≤ b^2/(4*w) := div_nonneg (sq_nonneg _) (by linarith)
  nlinarith [mul_nonneg (sq_nonneg a) hw.le,sq_nonneg c]

theorem angularNoise (q f v t : ℝ) (h : 2*f^2 ≤ q)
    (hv : t^2/3 ≤ v) : 2*f^2*t^2 ≤ q-2*f^2+6*f^2*v := by
  nlinarith [mul_nonneg (sq_nonneg f) (sub_nonneg.mpr hv)]

theorem radialVelocity (a r j w : ℝ) (ha : a ≠ 0) (hr : r ≠ 0)
    (h : w=j^2/9+1/r^2) :
    2*(r/a)*(j/(3*a^4))=2*(r*j/3/a^4)/a ∧
    (r^2/a^2)*(w/a^6)-(r*j/3/a^4)^2=1/a^8 := by
  rw [h]
  constructor <;> field_simp
  ring

theorem oscillatorZero (m : ℝ) (hm : m ≠ 0) :
    (6*m-1)*(6*m-3)/(24*m^2)=3/2-1/m+1/(8*m^2) := by
  field_simp
  ring


theorem pairDet (a b c d x y z : ℝ) :
    (a^2*x+2*a*b*y+b^2*z)*(c^2*x+2*c*d*y+d^2*z) -
    (a*c*x+(a*d+b*c)*y+b*d*z)^2 = (a*d-b*c)^2*(x*z-y^2) := by ring

theorem twoTimes (u v cov area det : ℝ) (h : u*v-cov^2=area^2*det)
    (hd : 1/4 ≤ det) (ha : area ≤ -75990420/100000000) :
    (37995210/100000000)^2 ≤ u*v := by
  have hl : (75990420/100000000 : ℝ)^2 ≤ area^2 := by nlinarith
  nlinarith [mul_nonneg (sq_nonneg area) (sub_nonneg.mpr hd),sq_nonneg cov]

theorem clockWidth (x : ℝ) (h : 0 < x) :
    1 ≤ x+1/(4*x) := by
  rw [← sub_le_iff_le_add', le_div_iff₀ (by linarith : 0 < 4*x)]
  nlinarith [sq_nonneg (2*x-1)]


theorem pureChange (m g x y a b : ℝ)
    (h : g^2=m^2-x^2-y^2+(x+a)^2+(y+b)^2) :
    (g+(x+a))*(g-(x+a))-(y+b)^2=(m+x)*(m-x)-y^2 := by
  linarith

theorem opticalControl (A B C r : ℝ) (h : r^2=2) :
    A*((B+2*C+A)/2) - ((C+A)/r)^2 = (A*B-C^2)/2 := by
  rw [div_pow,h]
  ring

theorem leadingHarmonic (c s x y : ℝ) :
    c*(x*c+y*s)+s*(y*c-x*s) = x*(c^2-s^2) + y*(2*c*s) := by ring

theorem residual (e de H : ℝ) (hc : de/2+H*(e/2+e/2)=0) :
    de+2*H*e=0 := by linarith

theorem orthogonalShift (c s b : ℝ) (h : c^2+s^2=1) :
    (c-b*s)^2+(s+b*c)^2=1+b^2 := by
  linear_combination (1+b^2)*h

end Quantum

#print axioms Quantum.energy
#print axioms Quantum.rate
#print axioms Quantum.curvatureVelocity
#print axioms Quantum.determinant
#print axioms Quantum.constraint
#print axioms Quantum.sumDet
#print axioms Quantum.covarianceScaling
#print axioms Quantum.productState
#print axioms Quantum.clockFailures
#print axioms Quantum.correction
#print axioms Quantum.mixing
#print axioms Quantum.bernoulli
#print axioms Quantum.excess
#print axioms Quantum.variance600
#print axioms Quantum.variance100
#print axioms Quantum.varianceFloor
#print axioms Quantum.coordinateNoise
#print axioms Quantum.angularNoise
#print axioms Quantum.radialVelocity
#print axioms Quantum.oscillatorZero
#print axioms Quantum.pairDet
#print axioms Quantum.twoTimes
#print axioms Quantum.clockWidth
#print axioms Quantum.pureChange
#print axioms Quantum.opticalControl
#print axioms Quantum.leadingHarmonic
#print axioms Quantum.residual
#print axioms Quantum.orthogonalShift
