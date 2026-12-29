import Mathlib.Tactic.NoncommRing
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! R403. Composition, observable products, and a scalar triangle inequality. -/
namespace Loops403

variable {R : Type*} [Ring R]

theorem compose (a b c x : R) (hb : b*b=1) :
    a*b*(b*c*x)=a*c*x := by
  calc
    _ = a*(b*b)*c*x := by noncomm_ring
    _ = _ := by rw [hb,mul_one]

theorem stationary (a b x y : R) (hy : y*y=1) (hx : x=a*b*y) :
    x*y=a*b := by
  rw [hx,mul_assoc,hy,mul_one]

theorem across (a b d x : R) (c : b*a=a*b) (h : b*d= -(d*b)) :
    b*(a*d*x) - a*d*x*b = -(a*d*(b*x+x*b)) := by
  rw [← mul_assoc b, ← mul_assoc b, c, mul_assoc a b d, h]
  noncomm_ring

theorem same (a b x : R) (c : b*a=a*b) :
    b*(a*b*x)-a*b*x*b = a*b*(b*x-x*b) := by
  rw [← mul_assoc b, ← mul_assoc b, c]
  noncomm_ring

theorem oddPart (a b h : R) (ha : a*a=1) (hb : b*b=1)
    (c : h*(a*b)=a*b*h) : h-a*h*a = h-b*h*b := by
  have e : a*h*a=b*h*b := by
    calc
      _ = a*(h*(a*b))*b := by
        calc
          _ = a*h*a*(b*b) := by rw [hb,mul_one]
          _ = _ := by noncomm_ring
      _ = a*(a*b*h)*b := by rw [c]
      _ = a*a*(b*h*b) := by noncomm_ring
      _ = _ := by rw [ha,one_mul]
  rw [e]

theorem reading (a x b y : R) :
    (a*x+x*a)*(y*b+b*y)+(a*x-x*a)*(y*b-b*y) =
      2*(a*x*y*b+x*a*b*y) := by noncomm_ring

theorem coordinate (a b c d e f : ℝ) :
    4*(a*e+b*f+c*d+d*b+e*c+f*a) ≤
    3*(a^2+b^2+c^2+d^2+e^2+f^2)+2*(a*d+b*e+c*f) := by
  nlinarith [sq_nonneg (a+d-b-e), sq_nonneg (b+e-c-f),
    sq_nonneg (c+f-a-d), sq_nonneg (a+b+c-d-e-f)]

theorem triangle {ι : Type} [Fintype ι] (a b c d e f : ι → ℝ)
    (unit : ∑ i, (a i^2+b i^2+c i^2+d i^2+e i^2+f i^2) = 6) :
    (∑ i, (a i*e i+b i*f i+c i*d i+d i*b i+e i*c i+f i*a i))/2 ≤
    (9+(∑ i, (a i*d i+b i*e i+c i*f i)))/4 := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    coordinate (a i) (b i) (c i) (d i) (e i) (f i))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
    ← Finset.mul_sum, unit] at h
  linarith

theorem bound (u v w e : ℝ) (h : u+v+w ≤ 3-e/2) :
    u ≤ 1-e/6 ∨ v ≤ 1-e/6 ∨ w ≤ 1-e/6 := by
  by_contra! t
  obtain ⟨p,q,r⟩ := t
  linarith

end Loops403

#print axioms Loops403.compose
#print axioms Loops403.stationary
#print axioms Loops403.across
#print axioms Loops403.same
#print axioms Loops403.oddPart
#print axioms Loops403.reading
#print axioms Loops403.coordinate
#print axioms Loops403.triangle
#print axioms Loops403.bound
