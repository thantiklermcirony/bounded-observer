import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/- Scalar identities for the transferred record. The wavepacket isometry,
   Fourier inversion and physical reduction are written arguments. -/
namespace RecordClock

theorem threshold (p q l : ℝ) (hp : 0 ≤ p) (hq : p < q) (hl : 0 < l) :
    l^2*(p^2+l^2) < l^2*(q^2+l^2) := by
  apply mul_lt_mul_of_pos_left _ (pow_pos hl 2)
  nlinarith

theorem full_flux (p l : ℝ) :
    p^2*(p^2+l^2)+l^2*(p^2+l^2) = (p^2+l^2)^2 := by ring

theorem logistic (h l : ℝ) :
    2*h*(2*l*h*(1-h)) = 4*l*h^2*(1-h) := by ring

theorem cross_mass (p q u v b : ℝ)
    (hp : u^2=p^2+b^2) (hq : v^2=q^2+b^2) :
    (u-v)*(u+v)=(p-q)*(p+q) := by
  linear_combination hp - hq

theorem ordered_speeds (p q u v b : ℝ)
    (hp : u^2=p^2+b^2) (hq : v^2=q^2+b^2)
    (hp0 : 0<p) (hlt : p < q) (hu : 0<u) (hv : 0<v) (hb : 0<b) :
    p*v < q*u := by
  have e : (q*u)^2-(p*v)^2=b^2*(q^2-p^2) := by
    linear_combination q^2*hp - p^2*hq
  have u2 : 0 < q^2-p^2 := by nlinarith
  have z := mul_pos (pow_pos hb 2) u2
  nlinarith only [e,z,mul_pos hp0 hv,mul_pos (lt_trans hp0 hlt) hu]

theorem pair_inverse (p q u v b : ℝ) (hp : u^2=p^2+b^2) (hq : v^2=q^2+b^2) :
    ((p-q)^2-(u-v)^2)*(p+q)^2 =
      (u-v)^2*((p-q)^2-(u-v)^2+4*b^2) := by
  have cross := cross_mass p q u v b hp hq
  linear_combination -((p-q)*(p+q)+(u-v)*(u+v))*cross +
    2*(u-v)^2*hp + 2*(u-v)^2*hq

theorem scale (p u v b : ℝ) (hp : u^2=p^2+b^2) (h : u*v=p) :
    b^2*v^2=p^2*(1-v^2) := by
  linear_combination -v^2*hp + (u*v+p)*h

theorem identification (b c M P : ℝ) (hb : 0 < b) (hc : 0 < c) (hm : 0 < M)
    (h : b^2*M=1-P) (g : c^2*M=1-P) : b=c := by
  have d : b^2=c^2 := mul_right_cancel₀ (ne_of_gt hm) (h.trans g.symm)
  nlinarith

theorem lost_tail (z r : ℝ) : 4*r*(z-r) ≤ z^2 := by
  nlinarith only [sq_nonneg (z-2*r)]

theorem orientation (x v r : ℝ) (hx : 0≤x) (hv : 0≤v) (hr : r ≤ 0) :
    (x*v)^2 ≤ (r-x*v)^2 := by
  nlinarith only [sq_nonneg r,mul_nonpos_of_nonpos_of_nonneg hr (mul_nonneg hx hv)]

end RecordClock
#print axioms RecordClock.threshold
#print axioms RecordClock.full_flux
#print axioms RecordClock.logistic
#print axioms RecordClock.cross_mass
#print axioms RecordClock.ordered_speeds
#print axioms RecordClock.pair_inverse
#print axioms RecordClock.scale
#print axioms RecordClock.identification
#print axioms RecordClock.lost_tail
#print axioms RecordClock.orientation
