import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- The three-axis interpolation and response algebra. The physical
   identification of directional loading with a Hessian is external. -/
namespace Load
noncomputable def blend (x a b : ℝ) := ((1+x)*a+(1-x)*b)/2

theorem cube (f : ℝ → ℝ → ℝ → ℝ)
    (hx : ∀ x y z, f x y z = blend x (f 1 y z) (f (-1) y z))
    (hy : ∀ x y z, f x y z = blend y (f x 1 z) (f x (-1) z))
    (hz : ∀ x y z, f x y z = blend z (f x y 1) (f x y (-1)))
    (rot : ∀ x y z, f x y z = f y z x)
    (rev : ∀ x y z, f (-x) (-y) (-z) = f x y z)
    (x y z : ℝ) :
    f x y z = (f 1 1 1 + 3 * f 1 1 (-1))/4 +
      (f 1 1 1 - f 1 1 (-1))/4 * (x*y + x*z + y*z) := by
  have p : f (-1) (-1) 1 = f 1 1 (-1) := by simpa using rev 1 1 (-1)
  have q : f 1 (-1) 1 = f 1 1 (-1) := (rot 1 1 (-1)).symm
  have t : f (-1) 1 1 = f 1 1 (-1) := rot (-1) 1 1
  rw [hx x y z, hy 1 y z, hy (-1) y z, hz 1 1 z, hz 1 (-1) z,
    hz (-1) 1 z, hz (-1) (-1) z, rev 1 1 1,
    rot 1 (-1) (-1), ← rot (-1) (-1) 1, p, q, t]
  unfold blend
  ring

theorem compensated (x y z : ℝ) :
    ((x-(x+y+z)) + (y-(x+y+z)) + (z-(x+y+z)))/2 - (x-(x+y+z)) = -x := by
  ring

theorem area (a b c d e f : ℝ) :
    (a^2+b^2+c^2)*(d^2+e^2+f^2) - (a*d+b*e+c*f)^2 =
    (a*e-b*d)^2+(a*f-c*d)^2+(b*f-c*e)^2 := by
  ring

theorem shear_kills_cubic (k b x y z : ℝ)
    (h : k+b*x=z) (g : k+b*y=z) (s : x≠y) : b=0 := by
  have e : b*(x-y)=0 := by linarith
  exact (mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr s)

theorem lapse (h i j a k x y z : ℝ)
    (e : k*x = -(h+a/2)) (f : k*y = -(i+a/2)) (g : k*z = -(j+a/2)) :
    k*(a*(x+y+z)+k*(x*y+y*z+z*x)) =
    h*i+i*j+j*h-3*a^2/4 := by
  calc
    _ = a*(k*x+k*y+k*z)+(k*x)*(k*y)+(k*y)*(k*z)+(k*z)*(k*x) := by ring
    _ = _ := by rw [e,f,g]; ring

#print axioms cube
#print axioms compensated
#print axioms area
#print axioms shear_kills_cubic
#print axioms lapse
end Load
