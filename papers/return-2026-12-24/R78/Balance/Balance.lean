import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace ThermalBalance

-- Source energy levels lo, hi. The real scale is (lo+hi)/2.
theorem exchange (lo hi l : ℂ) (z : ℂ) :
    (z*hi+lo*z-Complex.I*l*(z*hi-lo*z))/2 =
      z*((lo+hi)/2-Complex.I*l*(hi-lo)/2) := by ring

theorem balanced (p q r u : ℝ) (gibbs : p=r*q) :
    p*u=r*(q*u) := by rw [gibbs];ring

theorem contrast (p q r : ℝ) (ratio : p=r*q) (count : p+q≠0) (pos : 0≤r) :
    (q-p)/(q+p)=(1-r)/(1+r) := by
  apply (div_eq_div_iff (by rw [add_comm];exact count) (by linarith)).mpr
  rw [ratio]
  ring

theorem quadruple (a b s t : ℝ) :
    ((a+s)^2+(b+t)^2-((a-s)^2+(b-t)^2))/4=a*s+b*t ∧
    ((a-t)^2+(b+s)^2-((a+t)^2+(b-s)^2))/4=b*s-a*t := by
  constructor <;> ring

theorem gridMix (p q r s t : ℝ) (full : p= (s+t)/3) (cold : q=(2*s+t)/7)
    (sum : r=3*p) : s=7*q-r ∧ t=2*r-7*q := by constructor <;> linarith

-- The two measured real components of a complex contrast with common phase a+ib.
noncomputable def xx (a b s x y : ℝ) := s*(a*x+b*y)
noncomputable def yy (a b s x y : ℝ) := s*(b*x-a*y)
theorem determinant (a b s t x z y : ℝ) :
    xx a b s x y*yy a b t z y-yy a b s x y*xx a b t z y =
    s*t*(a^2+b^2)*y*(z-x) := by unfold xx yy;ring

theorem scalarProduct (a b s t x z y : ℝ) :
    xx a b s x y*xx a b t z y+yy a b s x y*yy a b t z y =
    s*t*(a^2+b^2)*(x*z+y^2) := by unfold xx yy;ring

theorem fourthLine (u v w s y : ℝ) :
    (2*u*w*y)*(2*v*s*y)=4*(u*v*y)*(w*s*y) := by ring

theorem lineScale (u v w y : ℝ) (det : 2*u*w*y≠0) :
    (2*(u*v*y)/(2*u*w*y))*w=v := by
  rw [div_mul_eq_mul_div]
  apply (div_eq_iff det).mpr
  ring

theorem lineSlope (a b s t x y r : ℝ) (gain : r*t=s) :
    r*xx a b t (x+1) y-xx a b s x y=s*a ∧
    r*yy a b t (x+1) y-yy a b s x y=s*b := by
  unfold xx yy
  constructor <;> rw [← mul_assoc, gain] <;> ring

theorem lineRecover (a b s x y : ℝ) (nz : (s*a)^2+(s*b)^2≠0) :
    -2*((s*a)*yy a b s x y-(s*b)*xx a b s x y)/((s*a)^2+(s*b)^2)=2*y := by
  apply (div_eq_iff nz).mpr
  unfold xx yy
  ring

-- An oriented product cancels the vertex reference phases. The reversed
-- path uses inverse unit phases, equivalent to complex conjugation.
theorem trianglePhase {G : Type} [CommGroup G] (a b c s t : G) :
    (a*b⁻¹*s)*(b*c⁻¹*s)*(a*c⁻¹*t)⁻¹=s^2*t⁻¹ := by
  simp only [mul_inv_rev, inv_inv, pow_two]
  calc
    _ = (a*a⁻¹)*(b*b⁻¹)*(c*c⁻¹)*(s*s)*t⁻¹ := by simp only [mul_comm, mul_left_comm, mul_assoc]
    _ = _ := by simp

noncomputable def cubic (x l : ℝ) := x^3+(3*l^2-1)*x/4
noncomputable def ordinate (l : ℝ) := l*(1+l^2)/4
noncomputable def radius (t l : ℝ) := t^2+l^2/4
noncomputable def quartic (t l : ℝ) :=
  t^4+5*(l^2-1)*t^2/4+(4-l^2+4*l^4)/16

theorem triangleReal (x l : ℝ) :
    ((x-1/2)*(x+1/2)-l^2/4)*x+l^2*x=cubic x l := by
  unfold cubic
  ring

theorem triangleImag (x l : ℝ) :
    ((x-1/2)*(x+1/2)-l^2/4)*l-l*x^2= -ordinate l := by
  unfold ordinate
  ring

theorem adjacentDot (t l : ℝ) :
    cubic (t-1/2) l*cubic (t+1/2) l+ordinate l^2 =
    radius t l*quartic t l := by unfold cubic ordinate radius quartic;ring

theorem adjacentChord (t l : ℝ) :
    cubic (t+1/2) l-cubic (t-1/2) l=3*radius t l := by
  unfold cubic radius
  ring

theorem adjacentCross (t l : ℝ) :
    ordinate l*(cubic (t+1/2) l-cubic (t-1/2) l) =
    3*ordinate l*radius t l := by rw [adjacentChord];ring

theorem detects (t l : ℝ) (active : l≠0) :
    3*ordinate l*radius t l≠0 := by
  have h : 0<radius t l := by
    unfold radius
    nlinarith [sq_nonneg t, sq_pos_of_ne_zero active]
  have f : 1+l^2≠0 := by nlinarith [sq_nonneg l]
  exact mul_ne_zero (mul_ne_zero (by norm_num)
    (div_ne_zero (mul_ne_zero active f) (by norm_num))) h.ne'

theorem cotangent (r t l : ℝ) (nz : r*(3*ordinate l*radius t l)≠0) :
    (r*(radius t l*quartic t l)/(r*(3*ordinate l*radius t l)))*(3*ordinate l)
      =quartic t l := by
  rw [div_mul_eq_mul_div]
  apply (div_eq_iff nz).mpr
  ring

theorem difference (t l : ℝ) :
    quartic (t+4) l-4*quartic (t+3) l+6*quartic (t+2) l-
    4*quartic (t+1) l+quartic t l=24 := by
  unfold quartic
  ring

theorem gainIdentity (a b c d e t l : ℝ)
    (fa : a*(3*ordinate l)=quartic t l)
    (fb : b*(3*ordinate l)=quartic (t+1) l)
    (fc : c*(3*ordinate l)=quartic (t+2) l)
    (fd : d*(3*ordinate l)=quartic (t+3) l)
    (fe : e*(3*ordinate l)=quartic (t+4) l) :
    (e-4*d+6*c-4*b+a)*(l*(1+l^2))=32 := by
  have f : (e-4*d+6*c-4*b+a)*(3*ordinate l)=24 := by
    linear_combination fe-4*fd+6*fc-4*fb+fa+difference t l
  unfold ordinate at f
  linear_combination 4*f/3

theorem strict (u v : ℝ) (h : u*(1+u^2)=v*(1+v^2)) : u=v := by
  have k : (u-v)*(1+u^2+u*v+v^2)=0 := by linear_combination h
  have f : 0<1+u^2+u*v+v^2 := by
    nlinarith [sq_nonneg u, sq_nonneg v, sq_nonneg (u+v)]
  exact sub_eq_zero.mp ((mul_eq_zero.mp k).resolve_right f.ne')

theorem unique (u v k : ℝ) (a : k*(u*(1+u^2))=32)
    (b : k*(v*(1+v^2))=32) : u=v := by
  have kn : k≠0 := by intro h; rw [h,zero_mul] at a;norm_num at a
  exact strict u v (mul_left_cancel₀ kn (a.trans b.symm))

theorem zeroBlind (l e : ℝ) (noSignal : e*ordinate l=0) (present : e≠0) :
    l=0 := by
  have h := (mul_eq_zero.mp noSignal).resolve_left present
  unfold ordinate at h
  have k : l*(1+l^2)=0 := by linarith
  exact (mul_eq_zero.mp k).resolve_right (by nlinarith [sq_nonneg l])

theorem drift (a b c r : ℂ) :
    r*a+c*(r*b)=r*(a+c*b) := by ring

theorem secondQuery (p q w z : ℝ) (hit : p≠0)
    (first : p=w*z) (second : q=4*w*z*(1-z)) : 1-q/(4*p)=z := by
  have nz : 4*p≠0 := mul_ne_zero (by norm_num) hit
  have f : q/(4*p)=1-z := by
    apply (div_eq_iff nz).mpr
    rw [first,second]; ring
  rw [f]; ring

theorem calibrate (a b c d w k l s t : ℝ)
    (realA : a=k*s+b) (realB : c=k*t+b)
    (imag : d=k*l*w) (pickup : k≠0) (line : s-t≠0) (work : w≠0) :
    d*(s-t)/((a-c)*w)=l := by
  have h : a-c=k*(s-t) := by rw [realA,realB]; ring
  rw [h,imag]
  apply (div_eq_iff (mul_ne_zero (mul_ne_zero pickup line) work)).mpr
  ring

#print axioms secondQuery
#print axioms calibrate
#print axioms exchange
#print axioms balanced
#print axioms contrast
#print axioms quadruple
#print axioms gridMix
#print axioms determinant
#print axioms scalarProduct
#print axioms fourthLine
#print axioms lineScale
#print axioms lineSlope
#print axioms lineRecover
#print axioms trianglePhase
#print axioms triangleReal
#print axioms triangleImag
#print axioms adjacentDot
#print axioms adjacentChord
#print axioms adjacentCross
#print axioms detects
#print axioms cotangent
#print axioms difference
#print axioms gainIdentity
#print axioms strict
#print axioms unique
#print axioms zeroBlind
#print axioms drift
end ThermalBalance
