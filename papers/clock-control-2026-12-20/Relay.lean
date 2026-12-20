import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/- Algebra for the compact tensor source, port gains and closed routes.
   The spatial path enumeration and assumptions are given in Relay.md. -/
namespace Relay

theorem source_polynomial (x y z : ℝ) :
    x^2 + y*z + x*z + x*y = (x+y)*(x+z) := by ring

theorem transverse_face (n q : ℝ) :
    (1+2*(n-1)) + (2+4*n+4*(4+6*n))*q + (1+2*(n+1))*q^2 =
      (2*n-1)+(28*n+18)*q+(2*n+3)*q^2 := by ring

theorem face_positive (n q : ℝ) (hn : 1 ≤ n) (hq : -1/64 ≤ q) :
    0 < (2*n-1)+(28*n+18)*q+(2*n+3)*q^2 := by
  have ha : 0 ≤ (28*n+18)*(q+1/64) := mul_nonneg (by linarith) (by linarith)
  have hb : 0 ≤ (2*n+3)*q^2 := mul_nonneg (by linarith) (sq_nonneg q)
  linarith

theorem reversed_time (n a b c : ℤ) (hn : 2 ≤ n) (ha : n-1 ≤ a)
    (hb : n-1 ≤ b) (hc : 2*n-1 ≤ c) : 2*n < a+b+c := by omega

theorem origin_cancellation (ab bc ca ac cb ba a b c : ℤ) :
    ((ab+b-a)+(bc+c-b)+(ca+a-c)) - ((ac+c-a)+(cb+b-c)+(ba+a-b)) =
    (ab+bc+ca)-(ac+cb+ba) := by ring

theorem gain_cancellation (a b c x y z : ℝ) :
    (a*y)*(b*z)*(c*x) = (a*z)*(c*y)*(b*x) := by ring

theorem four_ports (a b c d h x y z g : ℝ) :
    let p := (a*c*h*x^2*(g*x)) * (b*d*h*y*z)
    let r := (a*d*h*(x*y+2*g*x^2*z)) * (b*c*h*x*y)
    r-2*p = a*b*c*d*h^2*x^2*y^2 ∧ y*p = (g*x*z)*(r-2*p) := by
  dsimp
  constructor <;> ring

theorem port_ratio (p r v y : ℝ) (hp : y*p = v*(r-2*p))
    (hy : y ≠ 0) (hr : r-2*p ≠ 0) : p/(r-2*p) = v/y := by
  exact (div_eq_div_iff hr hy).mpr (by rw [mul_comm p y]; exact hp)

theorem port_identifies (p r v w : ℝ) (hp : p = v*(r-2*p))
    (hq : p = w*(r-2*p)) (hr : r-2*p ≠ 0) : v = w := by
  exact mul_right_cancel₀ hr (hp.symm.trans hq)

theorem pair_product (x y z g : ℝ) (hy : y ≠ 0) (hz : z ≠ 0) :
    (g*x*z/y)*(g*x*y/z) = (g*x)^2 := by
  field_simp

theorem route_difference (a b c d e f x y z : ℝ) :
    let u := a*b*c
    let v := d*e*f
    (x*a)*(y*b)*(z*c) - (z*d)*(x*e)*(y*f) = x*y*z*(u-v) := by
  dsimp
  ring

end Relay
