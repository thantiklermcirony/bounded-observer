import Relay
import Mathlib.Tactic.LinearCombination
open Complex
namespace MixedScale

-- m = minus, p = plus. B is the inserted hidden sign. The real
-- frequencies are encoded as complex scalars in the identity.
theorem mixed (x z l fp fm b n u : ℂ)
    (dd : fm-fp=2*x*n)
    (ray : u=(1-I*l)/2*(z*fp+x*b)+(1+I*l)/2*(fm*z-x*b)) :
    u=z*(fp+fm)/2+I*l*x*(z*n-b) := by
  linear_combination ray+(I*l*z/2)*dd

theorem static (x z l f b : ℂ) :
    (1-I*l)/2*(z*f+x*b)+(1+I*l)/2*(f*z+x*b)=z*f+x*b := by ring

theorem oppositePart (x z l fp fm b n u : ℂ)
    (h : z^2=1) (dd : fm-fp=2*x*n)
    (ray : u=(1-I*l)/2*(z*fp+x*b)+(1+I*l)/2*(fm*z-x*b)) :
    u-z*(fp+fm)/2=2*I*z*x*l*((n-z*b)/2) := by
  rw [mixed _ _ _ _ _ _ _ _ dd ray]
  linear_combination I*l*x*b*h

theorem dividedDifference {R : Type} [Ring R] (d e f a b : R)
    (left : a*(d-e)=1) (right : (d-f)*b=1) :
    a-b=a*(e-f)*b := by
  calc
    _=a*((d-f)*b)-(a*(d-e))*b := by rw [right,left,mul_one,one_mul]
    _=_ := by noncomm_ring

theorem correction {R : Type} [Ring R] (w v r d y x : R)
    (h : d*y=1) (k : r*d=1) :
    w*r*(d*x+x*d)*y*v=w*x*y*v+w*r*x*v := by
  calc
    _=w*(r*d)*x*y*v+w*r*x*(d*y)*v := by noncomm_ring
    _=_ := by rw [h,k];noncomm_ring

theorem bounds (a b x δ y : ℝ) (part : y=a+b-2*x)
    (positive : 0≤y) (cap : y≤δ) :
    (a+b-δ)/2 ≤ x ∧ x ≤ (a+b)/2 := by constructor <;> linarith

theorem exactInterval (u l x a b : ℝ) (ha : 0<a) (lo : a≤x)
    (hi : x≤b) (hl : 0≤l) (measured : u=l*x) :
    u/b ≤ l ∧ l ≤ u/a := by
  constructor
  · apply (div_le_iff₀ (by linarith : 0<b)).mpr
    rw [measured]
    exact mul_le_mul_of_nonneg_left hi hl
  · apply (le_div_iff₀ ha).mpr
    rw [measured]
    exact mul_le_mul_of_nonneg_left lo hl

theorem twoRadii (x y : ℝ) (hx : 0<x) (hy : 0≤y) (r : y≤x) :
    (x-y)^2 ≤ x^2 := by nlinarith

theorem matching (x : ℝ) (d : 1-2*x^2 ≠ 0) :
    (1/(1-2*x^2))*((1-x^2)-x^2)=1 := by
  rw [show 1-x^2-x^2=1-2*x^2 by ring]
  exact div_mul_cancel₀ _ d

theorem halfTest (x : ℝ) (h : x≠0) : (x/2)^2+(1-x^2)≠1 := by
  intro he
  nlinarith [sq_pos_of_ne_zero h]

theorem unique (l r d : ℝ) (hd : 0<d) (h : l*d=r*d) : l=r :=
  mul_right_cancel₀ hd.ne' h

theorem narrowing (a b x h : ℝ) (ha : 0<a)
    (hb : x≤b) (hw : b-a≤h) :
    x/a-1≤h/a := by
  apply (sub_le_iff_le_add).mpr
  rw [show h/a+1=(h+a)/a by rw [add_div,div_self ha.ne']]
  exact (div_le_div_iff_of_pos_right ha).mpr (by linarith)

#print axioms mixed
#print axioms static
#print axioms oppositePart
#print axioms dividedDifference
#print axioms correction
#print axioms bounds
#print axioms exactInterval
#print axioms twoRadii
#print axioms matching
#print axioms halfTest
#print axioms unique
#print axioms narrowing
end MixedScale
