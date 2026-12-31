import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Star.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NoncommRing

namespace Defect485
variable {R : Type} [Ring R] [StarRing R]
variable {S : Type} [AddCommGroup S]
variable {I J : Type} [Fintype I] [Fintype J]

theorem cross (t : R →+ S) (cyc : ∀ a b, t (a*b) = t (b*a)) (x b y : R) :
    t (star (x*b*y) * (y*b*x)) = t (star (b*(y*star x)) * ((star x*y)*b)) := by
  rw [show star (x*b*y) * (y*b*x) = (star (x*b*y) * (y*b))*x by simp [mul_assoc],cyc]
  simp [star_mul,mul_assoc]

theorem balanced (x y : I → J → I → R)
    (hx : ∑ i, ∑ j, ∑ k, star (x i j k) * x i j k = 1)
    (hy : ∑ i, ∑ j, ∑ k, star (y i j k) * y i j k = 1)
    (t : R →+ S) :
    (∑ i, ∑ j, ∑ k, t (star (x i j k-y i j k) * (x i j k-y i j k))) =
      t 1 + t 1 - ∑ i, ∑ j, ∑ k, (t (star (x i j k)*y i j k) + t (star (y i j k)*x i j k)) := by
  have e (a b : R) :
      t (star (a-b)*(a-b)) = t (star a*a)+t (star b*b)-(t (star a*b)+t (star b*a)) := by
    rw [← map_add,← map_add,← map_sub,star_sub]
    congr 1
    noncomm_ring
  simp only [e,Finset.sum_add_distrib,Finset.sum_sub_distrib,← map_sum,hx,hy]

theorem peel (x : I → R) (a : ∑ i, star (x i) * x i = 1) (z : R) :
    ∑ i, star (x i*z) * (x i*z) = star z * z := by
  calc
    _ = ∑ i, star z * (star (x i)*x i) * z := by simp [star_mul,mul_assoc]
    _ = _ := by rw [← Finset.sum_mul,← Finset.mul_sum,a,mul_one]

theorem line {L : Type} [Fintype L] (x : I → R) (y : J → R) (z : L → R)
    (a : ∑ i, star (x i) * x i = 1)
    (b : ∑ j, star (y j) * y j = 1)
    (c : ∑ k, star (z k) * z k = 1) :
    ∑ k, ∑ j, ∑ i, star (x i * y j * z k) * (x i * y j * z k) = 1 := by
  simp only [mul_assoc,peel x a,peel y b,c]

omit [StarRing R] in
theorem rotate {L : Type} [Fintype L] (g : I → J → L → R) :
    ∑ i, ∑ j, ∑ k, g i j k = ∑ j, ∑ k, ∑ i, g i j k := by
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_comm

omit [StarRing R] in
theorem reverseSum (g : I → J → I → R) :
    ∑ i, ∑ j, ∑ k, g i j k = ∑ k, ∑ j, ∑ i, g i j k := by
  rw [rotate g,Finset.sum_comm]

theorem sandwich (a : I → R) (b : J → R)
    (u : ∑ i, star (a i) * a i = 1) (v : ∑ i, a i * star (a i) = 1)
    (w : ∑ j, star (b j) * b j = 1)
    (t : R →+ S) (cyc : ∀ x y, t (x*y) = t (y*x)) :
    ∑ i, ∑ j, ∑ k, t (star (a i*b j*a k-a k*b j*a i)*(a i*b j*a k-a k*b j*a i)) =
    ∑ i, ∑ j, ∑ k, t (star (b j*(a k*star (a i))-star (a i)*a k*b j)*
      (b j*(a k*star (a i))-star (a i)*a k*b j)) := by
  let x := fun i j k => a i*b j*a k
  let y := fun i j k => a k*b j*a i
  let z := fun i j k => b j*(a k*star (a i))
  let q := fun i j k => star (a i)*a k*b j
  have nv : ∑ i, star (star (a i)) * star (a i) = 1 := by simpa using v
  have hx : ∑ i, ∑ j, ∑ k, star (x i j k) * x i j k = 1 := by
    rw [reverseSum]
    exact line a b a u w u
  have hy : ∑ i, ∑ j, ∑ k, star (y i j k) * y i j k = 1 := line a b a u w u
  have hz : ∑ i, ∑ j, ∑ k, star (z i j k) * z i j k = 1 := by
    simp only [z,← mul_assoc]
    refine Eq.trans (Finset.sum_congr rfl fun i _ => Finset.sum_comm) ?_
    simpa only [← mul_assoc] using line b a (fun i => star (a i)) w u nv
  have hq : ∑ i, ∑ j, ∑ k, star (q i j k) * q i j k = 1 := by
    rw [rotate]
    exact line (fun i => star (a i)) a b nv u w
  refine (balanced x y hx hy t).trans (Eq.trans ?_ (balanced z q hz hq t).symm)
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => ?_
  simp only [x,y,z,q]
  rw [cross t cyc (a i) (b j) (a k)]
  congr 1
  simp only [star_mul,star_star,mul_assoc]
  rw [cyc (star (a i)) _]
  simp only [mul_assoc]

end Defect485

#print axioms Defect485.cross
#print axioms Defect485.balanced
#print axioms Defect485.peel
#print axioms Defect485.line
#print axioms Defect485.rotate
#print axioms Defect485.reverseSum
#print axioms Defect485.sandwich
