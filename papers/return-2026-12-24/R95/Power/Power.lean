import Mathlib
namespace BO95.Power
noncomputable section

/-- The per-pair massless-limit kernel L(g) after removing logarithms of masses.
    Z absorbs terms from the massive-only pairs. -/
def kernel (U X Y : ℝ) (L Z : ℝ → ℝ) (x y : ℝ) :=
  let t := x+y-U
  Z (x+y) + 2*((L t - t*(X+Y)) + (L (U-y) - (U-y)*X)
    + (L (U-x) - (U-x)*Y) - (L x - x*X) - (L y - y*Y))

theorem cancel (U X Y : ℝ) (L Z : ℝ → ℝ) (x y : ℝ) :
    kernel U X Y L Z x y =
    (2*(L (U-x)-L x)) + (2*(L (U-y)-L y)) + (Z (x+y)+2*L (x+y-U)) := by
  unfold kernel
  ring

theorem indistinguishable (U : ℝ) (L Z : ℝ → ℝ) (b h : ℝ) :
    let k := kernel U 0 0 L Z
    k b (b+2*h)+k (b+h) (b+2*h)+k (b+h) (b+3*h) =
    k (b+h) (b+h)+k b (b+3*h)+k (b+2*h) (b+2*h) := by
  dsimp only
  simp_rw [cancel]
  ring_nf

/-- Trace subtraction on the transverse two-plane. -/
theorem transverse (x y z : ℝ) :
    (x-(x+y)/2)^2+(y-(x+y)/2)^2+2*z^2 =
      (x+y)^2/2-2*(x*y-z^2) := by ring

/-- An azimuthal denominator identity, g=u+v. -/
theorem split {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    (u+v)^2/(u^2*v^2) = 1/u^2 + 1/v^2 + 2/(u+v)*(1/u+1/v) := by
  field_simp
  ring

/-- Directional determinant identity before azimuthal integration. -/
theorem det {d e f : ℝ} (hd : 0 < d) (he : 0 < e) (hf : 0 < f)
    (h : d+e+f=1) (x y z w : ℝ) :
    (x^2/d+z^2/e+(x+z)^2/f)*(y^2/d+w^2/e+(y+w)^2/f) -
    (x*y/d+z*w/e+(x+z)*(y+w)/f)^2 = (x*w-y*z)^2/(d*e*f) := by
  have hr : (x*w-y*z)^2/(d*e*f) = (x*w-y*z)^2*(d+e+f)/(d*e*f) := by rw [h,mul_one]
  rw [hr]
  field_simp
  ring

#print axioms cancel
#print axioms indistinguishable
#print axioms transverse
#print axioms split
#print axioms det
end
end BO95.Power
