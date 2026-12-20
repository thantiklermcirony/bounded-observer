import Mathlib
/-! The two overlap models, fourth-order coefficients and the comparison
with two circuit settings. Differential geometry is in the paper. -/
noncomputable section
namespace PairedRecords

def nn (a b c : ℝ) := a^2+b^2+c^2

/-- Dot product in five real traceless coordinates of a direction.
The products of the sqrt(3) factors are already multiplied out. -/
def prod5 (a b c x y z : ℝ) :=
    (a^2+b^2-2*c^2)*(x^2+y^2-2*z^2)/4 +
    3*(a^2-b^2)*(x^2-y^2)/4 +
    3*(a*b*x*y+a*c*x*z+b*c*y*z)

theorem direction (a b c x y z : ℝ) :
    prod5 a b c x y z =
    (3*(a*x+b*y+c*z)^2-nn a b c*nn x y z)/2 := by
  unfold prod5 nn
  ring

theorem length_one {a b c : ℝ} (h : nn a b c=1) :
    prod5 a b c a b c=1 := by
  rw [direction,h,show a*a+b*b+c*c=1 by simpa [nn,pow_two] using h]
  norm_num

theorem orthogonal {a b c x y z : ℝ}
    (h : nn a b c=1) (g : nn x y z=1) (ort : a*x+b*y+c*z=0) :
    prod5 a b c x y z= -(1/2:ℝ) := by
  rw [direction,h,g,ort]
  norm_num

theorem radial {c s t : ℝ} (h : c^2+s^2=1) :
    c*c + s*s = 1 ∧ c*1+s*0*t = c := by
  constructor
  · simpa [pow_two] using h
  · ring

theorem drop {c s : ℝ} (h : c^2+s^2=1) :
    1-(c*c+s*s*(-(1/2:ℝ)))^2=3*s^2-9*s^4/4 := by
  rw [← pow_two,show c^2=1-s^2 by linarith]
  ring

theorem cross_identity {a m p j : ℝ} (old : j = 54*m-30*a)
    (pair : p=2*(a-m)) : j = 24*a-27*p := by
  linarith

theorem sharp_pair {a : ℝ} :
    24*(a^2/8)-27*0=3*a^2 ∧
    24*(a^2/8)-27*(a^2/4)= -15*a^2/4 := by
  constructor <;> ring

/-- Four diagonal values of a quadratic form and one pooled comparison. -/
theorem plane (a b d : ℝ) :
    24*((a+b)^2/32)-4*(a^2/8+b^2/8+
      ((a+b+2*d)/2)^2/8+((a+b-2*d)/2)^2/8)=a*b-d^2 := by
  ring

theorem error {a b x y ea eb : ℝ}
    (ha : |a-x| ≤ ea) (hb : |b-y| ≤ eb) :
    |(24*a-27*b)-(24*x-27*y)| ≤ 24*ea+27*eb := by
  obtain ⟨p,q⟩ := abs_le.mp ha
  obtain ⟨m,n⟩ := abs_le.mp hb
  exact abs_le.mpr (by constructor <;> linarith)

#print axioms direction
#print axioms length_one
#print axioms orthogonal
#print axioms radial
#print axioms drop
#print axioms cross_identity
#print axioms sharp_pair
#print axioms plane
#print axioms error
end PairedRecords
