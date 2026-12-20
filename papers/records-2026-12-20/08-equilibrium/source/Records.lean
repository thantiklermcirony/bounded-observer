import Mathlib
/-! Algebra after the angular integrations and the geodesic Jacobian
calculation, with the normalizations used in the text. -/
namespace ThermalRecord

theorem angular (g M : ℝ) (h : 3*M=g) : 9*M=3*g := by linarith

theorem bit_unique {a b : ℝ} (ha : |a|<1) (hb : |b|<1)
    (hp : 2+3*a-a^3=2+3*b-b^3) : a=b := by
  have aa := abs_lt.mp ha
  have bb := abs_lt.mp hb
  have qa : a^2 < 1 := by nlinarith [mul_pos (sub_pos.mpr aa.2) (show 0 < 1+a by linarith)]
  have qb : b^2 < 1 := by nlinarith [mul_pos (sub_pos.mpr bb.2) (show 0 < 1+b by linarith)]
  have k : 0 < 3-a^2-a*b-b^2 := by nlinarith [sq_nonneg (a-b)]
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show (a-b)*(3-a^2-a*b-b^2)=0 from by linarith)).resolve_right
  exact k.ne'

theorem bit_line (h b q c : ℝ) (hb : b ≠ 0) (hc : c ≠ 0)
    (geom : b^2*(1-h^2*(q-c^2))=h^2*c^2) :
    (h/b)^2=1/c^2+(1-q/c^2)*h^2 := by
  field_simp
  linarith

theorem two_steps (x y A B a b : ℝ) (ne : x ≠ y)
    (l : A+B*x=a+b*x) (r : A+B*y=a+b*y) :
    A=a ∧ B=b := by
  have e := (mul_eq_zero.mp (show (B-b)*(x-y)=0 from by linarith)).resolve_right
    (sub_ne_zero.mpr ne)
  have t := sub_eq_zero.mp e
  rw [t] at l
  exact ⟨by linarith,t⟩

theorem bit_metric (c q : ℝ) (hc : c ≠ 0) :
    (1-(1-q/c^2))/(1/c^2)=q := by field_simp; ring

theorem cancel (u r K : ℝ) (hr : r ≠ 0) :
    2*(2*(-K-u^2+1/r^2))+4*(2*(u-1/r))/r+(2*(u-1/r))^2 = -4*K := by
  field_simp
  ring

theorem distance (g b t : ℝ) (ht : t ≠ 0) :
    t^2*((44*g/(3*t^2)+b)-(44*g/(3*(2*t)^2)+b))/11 = g := by
  field_simp
  ring

theorem curvature (g k t : ℝ) (ht : t ≠ 0) :
    ((44*g/(3*t^2)-4*k*g/3)-4*(44*g/(3*(2*t)^2)-4*k*g/3))/4 = k*g := by
  field_simp
  ring

theorem lapse (u v z : ℝ) :
    z+11*u*v-(-11*u)*(-11*v)/11=z := by ring

#print axioms angular
#print axioms bit_unique
#print axioms bit_line
#print axioms two_steps
#print axioms bit_metric
#print axioms cancel
#print axioms distance
#print axioms curvature
#print axioms lapse
end ThermalRecord
