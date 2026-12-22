import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Imprint

/- Loading per label and the homogeneous constraint. -/
theorem loading_split (z g h : ℝ) (hu : z=g+6*h) : z/3=2*h+g/3 := by linarith

theorem reciprocal (M R d s f : ℝ)
    (hs : (4*d+6*(3*M+4*R))*s=(3*M+4*R)*f) :
    (4*d+6*(3*M+4*R))*(f-6*s)=4*d*f := by
  linear_combination -6*hs

theorem compression_share (k J : ℝ) (hk : 0<k) (hJ : 0<J) :
    0 < 4*k/(4*k+6*J) ∧ 4*k/(4*k+6*J) < 1 := by
  constructor
  · exact div_pos (by linarith) (by linarith)
  · rw [div_lt_one (by linarith : 0<4*k+6*J)]
    linarith

theorem compression_increases (k l J : ℝ) (hk : 0<k) (hl : k<l) (hJ : 0<J) :
    4*k/(4*k+6*J) < 4*l/(4*l+6*J) := by
  rw [div_lt_div_iff₀ (by linarith : 0<4*k+6*J) (by linarith : 0<4*l+6*J)]
  nlinarith [mul_pos (sub_pos.mpr hl) hJ]

theorem conformal_cancel (m r d v z lap q : ℝ) (hv : v ≠ 0)
    (h : -4*q*lap+3*d*v^5=3*m*z/v+3*r/v^3) :
    d*v^6=m*z+r/v^2+4*q*lap*v/3 := by
  field_simp at h ⊢
  nlinarith only [h]

theorem adiabatic_cost (x : ℝ) :
    x^4-1-4/3*(x^3-1)=(x-1)^2*(3*x^2+2*x+1)/3 := by ring

theorem positive_cost (x : ℝ) (hx : 0<x) (hu : x ≠ 1) :
    0 < x^4-1-4/3*(x^3-1) := by
  rw [adiabatic_cost]
  exact div_pos (mul_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr hu))
     (by nlinarith [sq_nonneg x])) (by norm_num)

theorem shift_factor (r k J : ℝ) :
    2*r/9*(4*k)^2-4*k/3*J^2=4*k/9*(8*r*k-3*J^2) := by ring

theorem switch_sign (r k J : ℝ) (hk : 0<k) (hp : 0<r)
    (hj : 0<J) :
    0 < 2*r/9*(4*k/(4*k+6*J))^2-4*k/3*(J/(4*k+6*J))^2 ↔
    3*J^2/(8*r) < k := by
  have hx : 0<4*k+6*J := by linarith
  have he : 2*r/9*(4*k/(4*k+6*J))^2-4*k/3*(J/(4*k+6*J))^2 =
      (4*k/9)*(8*r*k-3*J^2)/(4*k+6*J)^2 := by
    rw [← shift_factor]
    simp only [div_pow]
    ring
  rw [he, lt_div_iff₀ (pow_pos hx 2), zero_mul, mul_pos_iff_of_pos_left (by linarith : 0<4*k/9),
      div_lt_iff₀ (by linarith : 0<8*r)]
  constructor <;> intro h <;> linarith

/- Radiation present in the expansion law. -/
theorem acceleration (A v s b r : ℝ)
    (h : A+(s^2-2*v^2)/3<b/2+r) :
    A+(s^2+v^2)/3+b+r + (-v^2-3*b/2-2*r)<0 := by linarith

theorem finite_time_bound (y h r : ℝ) (hy : 0<y) (hr : 0<r)
    (hh : r*y^2≤h) : 1/(y*h)≤1/(r*y^3) := by
  have hs : 0<r*y^3 := mul_pos hr (pow_pos hy 3)
  exact one_div_le_one_div_of_le hs (by nlinarith [mul_le_mul_of_nonneg_left hh hy.le])

theorem escape (e z : ℝ) (h : z≤6*e) : z-4*e≤2*e := by linarith

/- Position, velocity and angular radiation. -/
theorem stress_subtraction (psi phi r pi c H tau : ℝ)
    (h : psi-phi=4*r+pi) :
    (psi-r+H*tau)-(phi-(-H*tau-3*r-c*pi))=(1-c)*pi := by linarith

theorem velocity_subtraction (q f h u v H t τ : ℝ)
    (h0 : q+H*f=u+v) :
    (q-v-h*t+H*τ)+H*(f-τ)=u-h*t := by linarith

theorem energy_subtraction (a p rho H h u r t v : ℝ)
    (h0 : -a*p=rho+3*H*(u+r)) (h1 : a*t=3*r) (h2 : v=u-h*t) :
    -a*(p+H*t)=(rho+3*H*h*t)+3*H*v := by
  rw [h2]
  linear_combination h0-H*h1

theorem pressure_subtraction (q H u p h f t w x pi : ℝ)
    (h0 : q+3*H*u=h*f+p-pi) :
    (q-(-3*H*h+w)*t-h*x)+3*H*(u-h*t)=h*(f-x)+(p-w*t)-pi := by
  linarith

theorem density_subtraction (q H r p h x k u t w y v j : ℝ)
    (h0 : q+3*H*(r+p)=3*h*x-k*u) (h1 : k*t=3*v) :
    q+3*((-j)*h+H*(-3*H*h+w))*t+3*H*h*y+
    3*H*(r+3*H*h*t+p-w*t)=3*h*(x-v-j*t+H*y)-k*(u-h*t) := by
  linear_combination h0-h*h1

theorem stream_quadrupole (p f H h t u Y d e r l : ℝ)
    (hr : 3*r=l*t) :
    (p+r-h*t-H*u)*Y-(f+u+H*t)*d+(h*t+H*u)*Y+(u+H*t)*d+t*e=
    p*Y-f*d+t*(e+l*Y/3) := by
  linear_combination Y/3*hr

theorem moment_weight (l b : ℝ) (hb : b^2=(l/3)*(4*(l-3)/15)) :
    45*b^2=4*l*(l-3) := by linarith

theorem exchange (l b a q v r : ℝ)
    (hl : 0<l) (ha : 0<a) (hb : b≠0) (hw : 45*b^2=4*l*(l-3)) :
    2*r*q*(3*b*v/l)+ (l-3)/(4*a)*2*v*(-16*a*r*q/(15*b))=0 := by
  field_simp
  nlinarith only [congrArg (fun x : ℝ => x*v*r*q) hw]

theorem marker_damping (l r v h p : ℝ) :
    2*v*(-2*h*v-l*r-p)+2*l*r*v = -4*h*v^2-2*v*p := by ring

theorem tracer_dual (a b x y D : ℝ)
    (ha : 0<a) (hd : 0<D) (h : y^2≤x*D) :
    -(b^2*D)/(4*a) ≤ a*x+b*y := by
  rw [div_le_iff₀ (by linarith : 0<4*a)]
  apply le_of_mul_le_mul_right _ hd
  nlinarith only [mul_le_mul_of_nonneg_left h (sq_nonneg (2*a)), sq_nonneg (2*a*y+b*D)]
end Imprint

#print axioms Imprint.loading_split
#print axioms Imprint.reciprocal
#print axioms Imprint.compression_share
#print axioms Imprint.compression_increases
#print axioms Imprint.conformal_cancel
#print axioms Imprint.adiabatic_cost
#print axioms Imprint.positive_cost
#print axioms Imprint.shift_factor
#print axioms Imprint.switch_sign
#print axioms Imprint.acceleration
#print axioms Imprint.finite_time_bound
#print axioms Imprint.escape
#print axioms Imprint.stress_subtraction
#print axioms Imprint.velocity_subtraction
#print axioms Imprint.energy_subtraction
#print axioms Imprint.pressure_subtraction
#print axioms Imprint.density_subtraction
#print axioms Imprint.stream_quadrupole
#print axioms Imprint.moment_weight
#print axioms Imprint.exchange
#print axioms Imprint.marker_damping
#print axioms Imprint.tracer_dual
