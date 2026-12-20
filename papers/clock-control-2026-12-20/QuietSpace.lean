import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebra used by the quiet-space proof. Coefficients multiplying a
   commutator can be absorbed into the first entry. -/
namespace QuietSpace
open Matrix Finset
open scoped Matrix

section Algebra
variable {A : Type*} [Ring A]

def bracket (a b : A) := a*b-b*a

theorem jacobi (x y z : A) :
    bracket z (bracket y x) = bracket (bracket z y) x + bracket y (bracket z x) := by
  unfold bracket
  noncomm_ring

theorem split (p x y : A) (h : p*p=p) :
    p*bracket y x*p =
      bracket (p*y*p) (p*x*p) + p*y*(1-p)*x*p - p*x*(1-p)*y*p := by
  have hj (a b : A) : p*a*p*(p*b*p) = p*a*p*b*p := by
    rw [← mul_assoc, ← mul_assoc, mul_assoc (p*a) p p, h]
  unfold bracket
  rw [hj y x,hj x y]
  noncomm_ring

theorem layer (q r x p : A) (h : q*x=x*q) (hp : q*p=p) :
    r*q*x*p = r*x*p := by
  rw [mul_assoc r q x,h,← mul_assoc, mul_assoc (r*x) q p,hp]

theorem telescope (p q : A) : 1-p*q = (1-q)+(1-p)*q := by
  noncomm_ring

theorem sum_brackets {ι : Type*} (s : Finset ι) (x y : ι → A) (z : A)
    (hc : ∑ i ∈ s, bracket z (bracket (y i) (x i)) = 0) :
    bracket z (∑ i ∈ s, bracket (y i) (x i)) = 0 := by
  rw [bracket, Finset.mul_sum, Finset.sum_mul, ← Finset.sum_sub_distrib]
  exact hc
end Algebra

section Central
variable {n : Type*} [Fintype n] [DecidableEq n]
variable {R : Type*} [CommRing R]

theorem cycle (a x y : Matrix n n R) :
    (a * bracket y x).trace = (bracket x a * y).trace := by
  rw [bracket,bracket,mul_sub,sub_mul,trace_sub,trace_sub,
    ← Matrix.mul_assoc, trace_mul_cycle a y x, Matrix.mul_assoc a x y]

variable [PartialOrder R] [StarRing R] [StarOrderedRing R] [IsProperStar R]

theorem central_zero {ι : Type*} (s : Finset ι) (x y : ι → Matrix n n R)
    (a : Matrix n n R) (hs : aᴴ=a)
    (he : a=∑ i ∈ s, bracket (y i) (x i))
    (hc : ∀ j ∈ s, ∑ i ∈ s, bracket (x j) (bracket (y i) (x i)) = 0) :
    a=0 := by
  apply trace_conjTranspose_mul_self_eq_zero_iff.mp
  conv => lhs; arg 1; rhs; rw [he]
  rw [hs,Finset.mul_sum,trace_sum]
  refine sum_eq_zero ?_
  intro j hj
  have ha : bracket (x j) a = 0 := by
    rw [he]
    exact sum_brackets s x y (x j) (hc j hj)
  rw [cycle, ha, Matrix.zero_mul,trace_zero]

end Central

section Coordinates
variable {K : Type*} [Field K] [CharZero K]

def u (x y z : K) := x*(y^2+z^2)/4-x^3/12+x/48
def v (x y z : K) := y*(-x^2+z^2)/4-y^3/12+y/48
def w (x y z : K) := -z*(x^2+y^2)/4+z^3/12-z/48
def phi (x y z : K) := (x^2+y^2-z^2)/2

theorem diagonal (x y z : K) :
    2*(u (x+1/2) y z-u (x-1/2) y z)+phi x y z = y^2 ∧
    2*(v x (y+1/2) z-v x (y-1/2) z)+phi x y z = 0 ∧
    2*(w x y (z+1/2)-w x y (z-1/2))+phi x y z = 0 := by
  unfold u v w phi
  constructor
  · ring
  constructor <;> ring

theorem mixed (x y z : K) :
    u x (y+1/2) z-u x (y-1/2) z+v (x+1/2) y z-v (x-1/2) y z=0 ∧
    u x y (z+1/2)-u x y (z-1/2)+w (x+1/2) y z-w (x-1/2) y z=0 ∧
    v x y (z+1/2)-v x y (z-1/2)+w x (y+1/2) z-w x (y-1/2) z=0 := by
  unfold u v w
  constructor
  · ring
  constructor <;> ring

theorem affine (a b x y : K) :
    2*((x+1/2)*(a+b*y)/2 - (x-1/2)*(a+b*y)/2) = a+b*y ∧
    x*(a+b*(y+1/2))/2-x*(a+b*(y-1/2))/2 -
    b*(x+1/2)^2/4+b*(x-1/2)^2/4 = 0 := by
  constructor <;> ring

omit [CharZero K] in
theorem fourth (x y : K) :
    (y-x)^4 = y^4 - 4*x*y^3 + 6*x^2*y^2 - 4*x^3*y + x^4 := by ring

theorem weighted_target (n : K) :
    ((-2)^4 - 4*(-1)^4 + 6*0^4 - 4*1^4 + 2^4)*n/8=3*n := by ring
end Coordinates

end QuietSpace
