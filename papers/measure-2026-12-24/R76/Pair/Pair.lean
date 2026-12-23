import Meter
import Mathlib.Algebra.Order.BigOperators.Group.Finset
open Meter Geometry Streams Orientation Complex
namespace Paired

theorem dark (a : ℂ) : 1 + I*(a + -a) = 1 := by ring

theorem pureProduct (x y z u v w : ℝ)
    (h : x^2+y^2+z^2 ≤ 1) (k : u^2+v^2+w^2 ≤ 1) :
    x*u-y*v+z*w ≤ 1 := by
  nlinarith [sq_nonneg (x-u),sq_nonneg (y+v),sq_nonneg (z-w)]

theorem mixture {ι : Type} (s : Finset ι) (p q : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, q i ≤ 1) :
    ∑ i ∈ s, p i*q i ≤ ∑ i ∈ s, p i := by
  exact Finset.sum_le_sum fun i hi =>
    mul_le_of_le_one_right (hp i hi) (hq i hi)

theorem balanced (a b c d e f : ℝ) (dopp : d=a) (eopp : e=b) :
    ((a+d)^2+(b+e)^2)/8=(a^2+b^2)/2 ∧
    ((a^2+b^2)+(d^2+e^2)+2*(c^2+f^2))/4=((a^2+b^2)+(c^2+f^2))/2 := by
  rw [dopp,eopp]
  constructor <;> ring

theorem pairedLaw (p q r j c : ℝ)
    (ready : 2*r=p+q) (bell : 2*j=p) (corr : c=4*j-r) :
    c-r=p-q ∧ c+r=2*p := by constructor <;> linarith

theorem certificate (p q r j c : ℝ)
    (ready : 2*r=p+q) (bell : 2*j=p) (corr : c=4*j-r)
    (lo : 999933/1000000<p) (hi : q<8336/10000) :
    1663/10000<c-r ∧ 5453/10000*r<j ∧ 1181/1000*r<c := by
  obtain ⟨h1,h2⟩ := pairedLaw p q r j c ready bell corr
  constructor
  · linarith
  constructor <;> linarith

theorem discrepancy (p q r j c : ℝ)
    (ready : 2*r=p+q) (bell : 2*j=p) (corr : c=4*j-r)
    (separable : c≤r) : p≤q := by
  linarith [(pairedLaw p q r j c ready bell corr).1]

theorem matched (p q r j c u : ℝ) (h : c+r=2*p) (k : u+j=2*q) (w : ℝ) :
    w*c+(1-w)*u+(w*r+(1-w)*j)=2*(w*p+(1-w)*q) := by
  linear_combination w*h + (1-w)*k

theorem robust (a b c d : ℝ) (h : 1663/10000<a-b)
    (hc : |a-c|≤3/100) (hd : |b-d|≤1/100) :
    1263/10000<c-d := by
  rw [abs_le] at hc hd
  linarith

theorem feedbackScale (s : ℝ) (a b : ℝ)
    (ha : (1+s^2)*a=1) (hb : (1+s^2/4)^2*b=1) :
    a-b=a*b*(s^4/16-s^2/2) := by
  linear_combination b*ha - a*hb

theorem incompatible (s : ℂ) (eq : (1+I*s/2)^2=1+I*s) : s=0 := by
  have h : (I*s)^2=0 := by linear_combination 4*eq
  exact (mul_eq_zero.mp (sq_eq_zero_iff.mp h)).resolve_left Complex.I_ne_zero

theorem cancellation {V X : Type} (w : Web V X) (f g : V → X → X → ℂ)
    (flip : ∀ i x y, f i x y = -g i x y) :
    (coupled w (fun i x y => f i x y + g i x y)).hop = w.hop := by
  funext i x y
  apply inactive
  simp [flip]

theorem randomize (x y a : ℂ) (hx : x^2=1) (hy : y^2=1) (diff : x= -1 ∨ y= -1) :
    (a + x*a + y*a + x*y*a)/4=0 ∧ (x*y)^2=1 := by
  constructor
  · rcases diff with h|h <;> rw [h] <;> ring
  · rw [mul_pow,hx,hy,one_mul]

theorem commonBit (a : ℂ) : (a+(-1)*(-1)*a)/2=a := by ring

#print axioms dark
#print axioms pureProduct
#print axioms mixture
#print axioms balanced
#print axioms pairedLaw
#print axioms certificate
#print axioms discrepancy
#print axioms matched
#print axioms robust
#print axioms feedbackScale
#print axioms incompatible
#print axioms cancellation
#print axioms randomize
#print axioms commonBit
end Paired
