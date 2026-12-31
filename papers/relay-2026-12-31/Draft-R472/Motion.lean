import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Card

noncomputable section
namespace Motion472
section Operators
variable {R : Type*} [Ring R]

theorem reflect_shift (g d e : R) (rev : g*d*g=e) (unit : e*d=1) :
    (g*d)^2=1 := by
  rw [pow_two,← mul_assoc,rev,unit]

theorem center (d : R) : 4-d = 1-(-3+d) := by
  rw [show (4:R)=1+3 by norm_num]
  abel

theorem compress_anticommutator (r s p : R) (h : p*r=p) (k : r*p=p) :
    p*(r*s+s*r)*p = 2*(p*s*p) := by
  rw [mul_add,← mul_assoc p r s,h,add_mul,mul_assoc p (s*r) p,
    mul_assoc s r p,k,← mul_assoc,two_mul]

theorem commute_real (r s : R) (h : r*r=1) :
    r*(r*s+s*r) = (r*s+s*r)*r := by
  rw [mul_add,add_mul,← mul_assoc r r s,h,mul_assoc s r r,h,one_mul,mul_one,
    mul_assoc r s r,add_comm]

theorem mass_square (k a b : R) (anti : a*k = -(k*a)) (square : a*a=b) :
    (k+a)^2=k^2+b := by
  rw [pow_two, add_mul,mul_add,mul_add,anti,square,pow_two]
  abel

theorem gap_shift (k c x : R) (comm : c*x=x*c) (unit : c*c=1) :
    (k+c*x)^2=k^2+(k*c+c*k)*x+x^2+(c*x*k-c*k*x) := by
  have e : c*x*(c*x)=x^2 := by
    rw [mul_assoc,← mul_assoc x c x,← comm,← mul_assoc,← mul_assoc,unit,one_mul,pow_two]
  rw [pow_two, add_mul,mul_add,mul_add,e]
  noncomm_ring

theorem overlap_identity (c u : R) (h : u*c*u=c) :
    (1+u)*c*(1+u)=(1+u)*c+c*(1+u) := by
  calc
    _ = (1+u)*c+c*(1+u)+(u*c*u-c) := by noncomm_ring
    _ = _ := by rw [h,sub_self,add_zero]

theorem involution_pair (c s : R) (hc : c*c=1) (hs : s*s=1) :
    (c*s)*c*(c*s)=c := by
  calc
    _ = c*s*(c*c)*s := by noncomm_ring
    _ = _ := by rw [hc,mul_one,mul_assoc,hs,mul_one]

theorem obstruction_commutator (u x y : R) (hu : u*u=1)
    (flip : u*x = -(x*u)) (stay : u*y=y*u) :
    (x+u*y)^2*u-u*(x+u*y)^2=2*(x*y-y*x) := by
  have c : u*x*u = -x := by rw [flip,neg_mul,mul_assoc,hu,mul_one]
  have d : u*y*u = y := by rw [stay,mul_assoc,hu,mul_one]
  have a : u*x^2=x^2*u := by
    rw [pow_two,← mul_assoc,flip,neg_mul,mul_assoc,flip,mul_neg,neg_neg,mul_assoc]
  have b : u*y^2=y^2*u := by
    rw [pow_two,← mul_assoc,stay,mul_assoc,stay,mul_assoc]
  have h : (x+u*y)^2=x^2+x*u*y+u*y*x+y^2 := by
    calc
      _ = x^2+x*u*y+u*y*x+(u*y*u)*y := by noncomm_ring
      _ = _ := by rw [d,pow_two y]
  rw [h]
  calc
    _ = (x^2*u-u*x^2) + (y^2*u-u*y^2) +
        x*(u*y*u) + (u*y*x*u) - (u*x*u)*y - (u*u)*y*x := by noncomm_ring
    _ = _ := by
      rw [a,b,d,c,hu,stay,mul_assoc y u x,mul_assoc y (u*x) u,c]
      noncomm_ring

end Operators


theorem energy (x y z w : ℝ) :
    (x+y+z+w)^2 + (2*x-x^2)+(2*y-y^2)+(2*z-z^2)+(2*w-w^2) =
      2*(x+y+z+x*y+x*z+y*z) + 2*w*(1+x+y+z) := by ring

theorem lowest (x y z w : ℝ) (a : 0 ≤ x) (b : 0 ≤ y) (c : 0 ≤ z) (d : 0 ≤ w)
    (e : 2*(x+y+z+x*y+x*z+y*z)+2*w*(1+x+y+z) ≤ 2*w) :
    x=0 ∧ y=0 ∧ z=0 := by
  have h : x+y+z ≤ 0 := by
    nlinarith [mul_nonneg a b,mul_nonneg a c,mul_nonneg b c,
      mul_nonneg d a,mul_nonneg d b,mul_nonneg d c]
  exact ⟨by linarith,by linarith,by linarith⟩

theorem optimal_speed (a b : ℝ) (hb : 0 ≤ b) (s : b ≤ a) (p : a+b ≤ 1) :
    3*b^2 ≤ 1-a^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr s) hb,
    mul_nonneg (sub_nonneg.mpr p) (show 0 ≤ 1+(a+b) by linarith)]

theorem unique_speed (a b : ℝ) (hb : 0 < b) (s : b ≤ a) (p : a+b ≤ 1)
    (e : 3*b^2 = 1-a^2) : a=1/2 ∧ b=1/2 := by
  have h : (a-b)*b=0 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr s) hb.le,
      mul_nonneg (sub_nonneg.mpr p) (show 0 ≤ 1+(a+b) by linarith)]
  have h1 := (mul_eq_zero.mp h).resolve_right hb.ne'
  have h2 : b = 1/2 := by
    have h3 : (2*b-1)*(2*b+1)=0 := by
      rw [sub_eq_zero.mp h1] at e
      nlinarith
    have h4 := (mul_eq_zero.mp h3).resolve_right (by linarith)
    linarith
  exact ⟨by linarith,h2⟩

theorem floor_four (a w : ℝ) :
    (a^2+4)^2+8*a^2+6+w = a^4+16*a^2+22+w := by ring

theorem trace_tick (h : ℝ) :
    8*((1+h)/2)^4-8*((1+h)/2)^2+1 =
     -1/2-2*h+h^2+2*h^3+h^4/2 := by ring

theorem calibrated_tick (w : ℝ) :
    3/5+2/5*(-1/2+20/64+(534+w)/8192) -
      (3/5+2/5*(-1/2+20/64+534/8192)) = w/20480 := by ring

theorem cost_split (x y t : ℝ) (a : 0 ≤ x) (b : 0 ≤ y)
    (h : (2401*t)^2 ≤ 16*x*y) : 2401*|t| ≤ 2*(x+y) := by
  nlinarith [sq_abs t, sq_nonneg (x-y), abs_nonneg t,
    mul_nonneg (abs_nonneg t) (add_nonneg a b)]

theorem scalar_sign (x y : ℝ) :
    (2*y^3 - 3*x*y^2 + x^3) * (x+y)^2 =
      (x^2-y^2)^2*(x+2*y) := by ring

theorem gap_inequality (x y g : ℝ) (p : 0 < g) (a : g ≤ x) (b : g ≤ y) :
    4*g^4*(x+2*y) ≤ 3*y^3*(x+y)^2 := by
  have h : 4*g*(x+2*y) ≤ 3*(x+y)^2 := by
    nlinarith [sq_nonneg (x-g),sq_nonneg (y-g),
      mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b),
      mul_nonneg p.le (sub_nonneg.mpr a),mul_nonneg p.le (sub_nonneg.mpr b)]
  have m := pow_le_pow_left₀ p.le b 3
  nlinarith only [mul_le_mul_of_nonneg_left h (pow_nonneg p.le 3),
    mul_le_mul_of_nonneg_right m (sq_nonneg (x+y))]

end Motion472

#print axioms Motion472.reflect_shift
#print axioms Motion472.center
#print axioms Motion472.compress_anticommutator
#print axioms Motion472.commute_real
#print axioms Motion472.mass_square
#print axioms Motion472.gap_shift
#print axioms Motion472.overlap_identity
#print axioms Motion472.involution_pair
#print axioms Motion472.obstruction_commutator
#print axioms Motion472.energy
#print axioms Motion472.lowest
#print axioms Motion472.optimal_speed
#print axioms Motion472.unique_speed
#print axioms Motion472.floor_four
#print axioms Motion472.trace_tick
#print axioms Motion472.calibrated_tick
#print axioms Motion472.cost_split
#print axioms Motion472.scalar_sign
#print axioms Motion472.gap_inequality
