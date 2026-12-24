import Mathlib
/-! Fluctuations in a common rest frame, M=1 and m=1/4 for the example. -/
namespace BO94.Stress
noncomputable section

theorem area {x y t : ℝ} :
    (x*y)^2 - (x*y-t)^2 = t*(2*x*y-t) := by ring

theorem stress {x y z a b c r s t A : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (hr : a*b-r^2=A) (hs : b*c-s^2=A) (ht : c*a-t^2=A) :
    (a/x)^2 + (b/y)^2 + (c/z)^2 + 2*(r^2/(x*y)+s^2/(y*z)+t^2/(z*x))
      - (a/x+b/y+c/z)^2/3 =
    2/3*(a/x+b/y+c/z)^2 - 2*A*(x+y+z)/(x*y*z) := by
  rw [show r^2=a*b-A by linarith,show s^2=b*c-A by linarith,show t^2=c*a-A by linarith]
  field_simp
  ring

def v (x y : ℚ) :=
  let z := 1-x-y
  let t := x+y-15/32
  2/3*(1-1/(16*z))^2-2*t*(2*x*y-t)/(x*y*z)
def lawA := (v (6/25) (8/25) + v (7/25) (8/25) + v (7/25) (9/25))/3
def lawB := (v (7/25) (7/25) + v (6/25) (9/25) + v (8/25) (8/25))/3
theorem distinguish :
    lawA = 188094847/1264564224 ∧ lawB = 21080379739/141631193088 ∧
      (97:ℚ)/1000000 < lawB - lawA ∧ lawB - lawA < (98:ℚ)/1000000 := by
  norm_num [lawA,lawB,v]

#print axioms area
#print axioms stress
#print axioms distinguish
end
end BO94.Stress
