import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace MaterialTime

theorem solved_constraint (v c p r : ℝ) (hv : 0 < v) (h : p^2 = -2*v*c-r) :
    c+(p^2+r)/(2*v)=0 := by
  rw [h]
  field_simp
  ring

theorem pulse_root (p q a : ℝ) (h : q^2=p^2-2*a) :
    (p-q)*(p+q)=2*a := by nlinarith

theorem root_residual (p q a : ℝ) (h : q^2=p^2-2*a) :
    2*p*(p-q)-2*a=(p-q)^2 := by nlinarith

theorem initial_delta (H : ℝ) (h : 0 < H) :
    H^2*(-6/H)^2/6-1-3=2 := by
  field_simp
  ring

theorem initial_speed (H t p b curv r : ℝ)
    (h : 2*H*p-t-curv+b+2*r=0) :
    b-r=3*b/2+H*p-t/2-curv/2 := by linarith

theorem homogeneous_speed (H p dl b : ℝ) :
    3*b/2+(H*p+6*dl)-3*dl=3*b/2+H*p+3*dl := by ring

theorem shear (p a b q r t c : ℝ) :
    a*(q-c*b*t)+b*(r+c*a*t)=a*q+b*r ∧
    3/2*(p+2/3*(a*q+b*r))=3/2*p+(a*q+b*r) := by
  constructor <;> ring

theorem norm_tensor (r : ℝ) :
    1/4+2*(1/2+r)^2=3/4+2*r+2*r^2 := by ring

theorem noise_mode (H w k : ℝ) (hh : 0 < H) (hw : 0 < w) :
    H^2*(3/4+2*(k^2/(4*H^2))+2*(k^2/(4*H^2))^2)/(2*w)
      +3*H^2*w/(2*H^2)+9*w/8 =
    21*w/8+3*H^2/(8*w)+k^2/(4*w)+k^4/(16*H^2*w) := by
  field_simp
  ring

theorem residual_scaling (x d r : ℝ) (hx : 0 < x) (hd : d ≠ 0) :
    (r^2*(x^2*d)^2)/(x^2*d) = r^2*x^2*d := by
  field_simp

theorem variable_normalization (H x u d : ℝ) :
    (u*H)^2*(x^2*H^3*d)^2=u^2*x^4*H^8*d^2 := by ring

theorem phase_pair (p a : ℝ) : (p+a)-(p-a)=2*a := by ring

theorem optimal_stationary (u z : ℝ) (hu : 0 < u) :
    4*u*(1+u)*(1/u-5/(4*(1+u))-z/2)
       = 4-(1+2*z)*u-2*z*u^2 := by
  have hp : 0 < 1+u := by linarith
  field_simp
  ring

theorem root_equation (z b : ℝ) (hz : 0 ≤ z) (hb : 0 ≤ b)
    (h : b^2=(1+2*z)^2+32*z) :
    let u := 8/(1+2*z+b)
    (1+2*z)*u+2*z*u^2=4 := by
  dsimp
  have hp : 0 < 1+2*z+b := by linarith
  field_simp
  nlinarith

theorem strict_decrease (u v z : ℝ) (hu : 0 ≤ u) (hv : u < v) (hz : 0 ≤ z) :
    4-(1+2*z)*v-2*z*v^2 < 4-(1+2*z)*u-2*z*u^2 := by
  have h : u^2 < v^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h.le hz, mul_le_mul_of_nonneg_left hv.le hz]

theorem optimal_ceiling (z u : ℝ) (hz : 0 ≤ z) (hu : 0 < u)
    (h : (1+2*z)*u+2*z*u^2=4) : u ≤ 4 := by
  nlinarith [mul_nonneg hz hu.le, mul_nonneg hz (sq_nonneg u)]

theorem binary_coefficient (m : ℝ) : (m/4)^2*2/2=m^2/16 := by ring
theorem affinity (a b : ℝ) (h : a-b=3/2) : (a-b)^2/16=9/64 := by rw [h]; norm_num

theorem rotor_overlap_bound (m e : ℝ) (h : m^2 ≤ 4*(1-m^2)*e)
    (hm : m^2 < 1) : m^2/(4*(1-m^2)) ≤ e := by
  rw [div_le_iff₀ (by linarith : 0 < 4*(1-m^2))]
  linarith

theorem rotor_lower (n p q t e u v : ℝ)
    (h : 2*n=p+q-1) (hq : 0 ≤ q) (hp : t^2*(e+u*v) ≤ p) :
    (t^2*(e+u*v)-1)/2 ≤ n := by linarith

theorem rotor_upper (n p q t k eps : ℝ)
    (h : 2*n=p+q-1) (hs : p+q=t^2*k+1+2*eps) :
    n=t^2*k/2+eps := by linarith

theorem pivot (x y t p : ℝ) (hp : 0 < p) :
    p*x^2-t*x*y = p*(x-t*y/(2*p))^2 - t^2*y^2/(4*p) := by
  field_simp
  ring

theorem critical_cost (t r v k : ℝ) (h : t^2=8*r^2*v) :
    t^2*k/2=4*r^2*v*k := by rw [h]; ring

theorem degree_cost (x H d r : ℝ) (p : ℕ) :
    (r*H)^2*(x^(2*p)*H^3*d)^2 = r^2*x^(4*p)*H^8*d^2 := by
  rw [show 4*p = 2*p*2 by ring, pow_mul x (2*p)]
  ring

theorem control_separation (v a b : ℝ) (hv : 0.8 < v)
    (ha : 1/2 ≤ a) (hb : b ≤ -(1/2)) :
    0.4 < (1+v*a)/2-(1+v*b)/2 := by
  have hp : 0 ≤ v := by linarith
  linarith [mul_le_mul_of_nonneg_left ha hp, mul_le_mul_of_nonneg_left hb hp]

theorem cubic_bound (v u c : ℝ) (h : 0 ≤ u) (hu : u ≤ 1) (hv : 0 ≤ v)
    (hc : 0 ≤ c) : c*u^3*v ≤ c*u*v := by
  have h2 : u^2 ≤ 1 := by nlinarith
  apply mul_le_mul_of_nonneg_right _ hv
  apply mul_le_mul_of_nonneg_left _ hc
  nlinarith [mul_le_mul_of_nonneg_left h2 h]

theorem affine_flow (p q r s x y : ℝ) (h : p*s-q*r=1) :
    (p*(r*x+s*y)-r*(p*x+q*y) = y) ∧
    (s*(p*x+q*y)-q*(r*x+s*y) = x) := by
  constructor
  · linarith [congrArg (fun t : ℝ => t*y) h]
  · linarith [congrArg (fun t : ℝ => t*x) h]

theorem transfer (x c d q : ℝ) (hd : d ≠ 0) :
    (x + d*c*q^2)/d = x/d + c*q^2 := by
  field_simp

theorem taylor_weights (x y z : ℝ) :
    (x+x^2*y+x^3*z)^3 - x^3 - 3*x^4*y =
      x^5*(3*z+3*(y+x*z)^2+x*(y+x*z)^3) := by ring

theorem five_rows : (5 : ℕ)*36+5*400+700+8 ≤ 3000 := by decide

theorem joint_error (x n : ℝ) (a b : ℕ) (hn : 0 < n) (hx : x*n^(a+b) ≤ 1) :
    x*n^a ≤ 1/n^b := by
  rw [le_div_iff₀ (pow_pos hn b), mul_assoc, ← pow_add]
  exact hx

end MaterialTime

#print axioms MaterialTime.solved_constraint
#print axioms MaterialTime.pulse_root
#print axioms MaterialTime.root_residual
#print axioms MaterialTime.initial_delta
#print axioms MaterialTime.initial_speed
#print axioms MaterialTime.homogeneous_speed
#print axioms MaterialTime.shear
#print axioms MaterialTime.norm_tensor
#print axioms MaterialTime.noise_mode
#print axioms MaterialTime.residual_scaling
#print axioms MaterialTime.variable_normalization
#print axioms MaterialTime.phase_pair
#print axioms MaterialTime.optimal_stationary
#print axioms MaterialTime.root_equation
#print axioms MaterialTime.strict_decrease
#print axioms MaterialTime.optimal_ceiling
#print axioms MaterialTime.binary_coefficient
#print axioms MaterialTime.affinity
#print axioms MaterialTime.rotor_overlap_bound
#print axioms MaterialTime.rotor_lower
#print axioms MaterialTime.rotor_upper
#print axioms MaterialTime.pivot
#print axioms MaterialTime.critical_cost
#print axioms MaterialTime.degree_cost
#print axioms MaterialTime.control_separation
#print axioms MaterialTime.cubic_bound
#print axioms MaterialTime.affine_flow
#print axioms MaterialTime.transfer
#print axioms MaterialTime.taylor_weights
#print axioms MaterialTime.five_rows
#print axioms MaterialTime.joint_error
