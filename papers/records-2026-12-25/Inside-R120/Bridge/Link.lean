import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- The input equations are normalized readings. These results do not
   assume direct access to a lapse or to the hidden energy. -/
namespace GeometryRead

theorem chord (u v d h : ℝ) (f : (u+v)*(h+d^2)=2*d*(h+u*v)) :
    h*(2*d-u-v)=(u+v)*d^2-2*d*u*v := by
  linear_combination -f

theorem calibration (u v d h j : ℝ) (s : u+v < 2*d)
    (f : (u+v)*(h+d^2)=2*d*(h+u*v))
    (g : (u+v)*(j+d^2)=2*d*(j+u*v)) : h=j := by
  exact mul_right_cancel₀ (show 2*d-u-v ≠ 0 by linarith)
    ((chord u v d h f).trans (chord u v d j g).symm)

theorem moment (p b e w h : ℝ) (hp : p ≠ 0)
    (k : h*w*(p^2+b+e)=p^2) : w*(h*(1+(b+e)/p^2))=1 := by
  apply mul_right_cancel₀ (pow_ne_zero 2 hp)
  have t : (1+(b+e)/p^2)*p^2=p^2+b+e := by
    rw [add_mul,div_mul_cancel₀ _ (pow_ne_zero 2 hp),one_mul,add_assoc]
  rw [mul_assoc,mul_assoc,t,one_mul]
  linear_combination k

theorem intercept (a b x y h L : ℝ) (f : x=h*(1+L*a)) (g : y=h*(1+L*b)) :
    a*y-b*x = (a-b)*h := by
  rw [f,g]
  ring

theorem common_law (a b x y h L j M : ℝ) (n : a ≠ b)
    (f : x=h*(1+L*a)) (g : y=h*(1+L*b))
    (u : x=j*(1+M*a)) (v : y=j*(1+M*b)) : h=j :=
  mul_left_cancel₀ (sub_ne_zero.mpr n)
    ((intercept a b x y h L f g).symm.trans (intercept a b x y j M u v))

theorem hidden_twin (x y m s t : ℝ) (h : 1 < m) (k : x < y)
    (u : x+s=m*x) (v : y+t=m*y) : s<t := by
  nlinarith only [u,v,mul_pos (sub_pos.mpr h) (sub_pos.mpr k)]

theorem order_mismatch (x y m s t : ℝ) (h : 1 < m) (k : x < y)
    (u : x+s=m*x) (v : y+t=m*y) (ord : t ≤ s) : False :=
  (not_lt_of_ge ord) (hidden_twin x y m s t h k u v)

theorem cross_check (κ A B C Z h L : ℝ) (n : A ≠ B)
    (x : C=h*(1+L*A)) (y : Z=h*(1+L*B))
    (area : 3*κ*(A-B)=2*(A*Z-B*C)) : 3*κ=2*h := by
  apply mul_right_cancel₀ (sub_ne_zero.mpr n)
  rw [area,intercept A B C Z h L x y]
  ring

#print axioms chord
#print axioms calibration
#print axioms moment
#print axioms intercept
#print axioms common_law
#print axioms hidden_twin
#print axioms order_mismatch
#print axioms cross_check
end GeometryRead
