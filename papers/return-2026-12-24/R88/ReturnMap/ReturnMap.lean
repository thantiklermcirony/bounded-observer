import BoundedObserver.Einstein
open BoundedObserver
noncomputable section
namespace ReturnMap
def norm2 (x y : ℝ) := x^2 + y^2
def tr (a b c d : ℝ) := a^2+b^2+c^2+d^2
def det (a b c d : ℝ) := a*d-b*c
def residual (a b c d x y : ℝ) :=
  let u := a*x+b*y
  let w := c*x+d*y
  norm2 (a*u+b*w) (c*u+d*w) - tr a b c d * norm2 u w + det a b c d ^ 2 * norm2 x y
def normal (a b c d : ℝ) := c^2=b^2 ∧ (a-d)*(b-c)=0

theorem identity (a b c d x y : ℝ) :
    residual a b c d x y =
    ((a*x+b*y)^2-(c*x+d*y)^2)*(c^2-b^2) + 2*(a*x+b*y)*(c*x+d*y)*((a-d)*(b-c)) := by
  unfold residual norm2 tr det
  ring

theorem criterion (a b c d : ℝ) (hi : det a b c d ≠ 0) :
    (∀ x y, residual a b c d x y = 0) ↔ normal a b c d := by
  constructor
  · intro h
    have aux (x y : ℝ) :
        (x^2-y^2)*(c^2-b^2) + 2*x*y*((a-d)*(b-c)) = 0 := by
      apply mul_left_cancel₀ (pow_ne_zero 2 hi)
      have e := h (d*x-b*y) (a*y-c*x)
      rw [identity] at e
      unfold det
      linear_combination e
    have e := aux 1 0
    have f := aux 1 1
    exact ⟨by linarith,by linarith⟩
  · rintro ⟨h,h'⟩ x y
    rw [identity,h,sub_self,h']
    ring

def read (s r x y : ℝ) := (2*y-s*x)/(r*x)
theorem bridge (s r g x y z : ℝ) (hs : 0<s) (hr : 0<r)
    (hx : 0<x) (hy : 0<y) (gap : r^2=s^2-4*g) :
    read s r y z = eadd (read s r x y) (r/s) ↔ z-s*y+g*x=0 := by
  have e : 1 + read s r x y * (r/s) = 2*y/(s*x) := by
    unfold read
    field_simp
    ring
  have d : read s r y z * (2*y/(s*x)) - (read s r x y + r/s) =
      4*(z-s*y+g*x)/(r*s*x) := by
    unfold read
    field_simp
    linear_combination -x * gap
  unfold eadd
  rw [e,eq_div_iff (by positivity : 2*y/(s*x) ≠ 0),←sub_eq_zero,d,div_eq_zero_iff]
  simp [show r*s*x≠0 by positivity]

theorem sameFirst : norm2 1 1 = 2 ∧ norm2 2 1 = 5 ∧
    residual 1 1 1 0 1 1 = 0 ∧ residual 1 1 0 1 1 1 = -3 ∧
    tr 1 1 1 0 = tr 1 1 0 1 ∧ det 1 1 1 0 ^ 2 = det 1 1 0 1 ^ 2 := by
  norm_num [residual,norm2,tr,det]
end ReturnMap
#print axioms ReturnMap.identity
#print axioms ReturnMap.criterion
#print axioms ReturnMap.bridge
#print axioms ReturnMap.sameFirst
