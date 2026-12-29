import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith

/-! R402. Operator identities on the visible orbit.
Use the doubled odd projection to avoid division by two.
The last trace lemma takes values in any additive abelian group. -/

namespace Route402

variable {R : Type*} [Ring R]

def odd2 (x a : R) := a-x*a*x
def anti (a b : R) := a*b+b*a

theorem reflection (x a : R) (ha : a*a=1) (hx : x*x=1) :
    x * odd2 x a * a = odd2 a x := by
  unfold odd2
  rw [mul_sub, ← mul_assoc, ← mul_assoc x x, hx, one_mul, sub_mul,
    mul_assoc x a a, ha, mul_one]

theorem oddSquare (x a : R) (ha : a*a=1) (hx : x*x=1) :
    anti a (odd2 x a) = odd2 x a * odd2 x a := by
  have h : x*a*x*(x*a*x) = 1 := by
    calc
      _ = x*a*(x*x)*a*x := by noncomm_ring
      _ = x*(a*a)*x := by rw [hx, mul_one, mul_assoc x a a]
      _ = _ := by rw [ha, mul_one, hx]
  unfold anti odd2
  rw [sub_mul, mul_sub, mul_sub, sub_mul, sub_mul, h, ha]
  noncomm_ring

theorem oddOrbit (x a d u : R) (ha : a*a=1) (hx : x*x=1)
    (hd : d*d=1) (hu : ∀ r : R, u*r=r*u)
    (odd : odd2 x a = u*d) : u * anti a d = u*u := by
  have h := oddSquare x a ha hx
  rw [odd] at h
  calc
    _ = anti a (u*d) := by
      unfold anti
      rw [mul_add, ← mul_assoc u a d, hu a, mul_assoc a u d, ← mul_assoc u d a]
    _ = u*d*(u*d) := h
    _ = u*u*(d*d) := by
      rw [← mul_assoc, mul_assoc u d u, ← hu d]
      noncomm_ring
    _ = u*u := by rw [hd, mul_one]

theorem hidden (x d a u : R) (hd : d*d=1) (hx : x*x=1)
    (h : anti a d = u)
    (o : odd2 x a = u*d) : anti (x*d) a = 0 := by
  have g : x*a-a*x = x*(u*d) := by
    rw [← o]
    unfold odd2
    rw [mul_sub, ← mul_assoc x (x*a) x, ← mul_assoc x x a, hx, one_mul]
  calc
    _ = x*(anti a d)-(x*a-a*x)*d := by unfold anti; noncomm_ring
    _ = x*u - x*u*(d*d) := by rw [h, g]; noncomm_ring
    _ = 0 := by rw [hd, mul_one, sub_self]

theorem commutes (a y z : R) (hy : y*a= -(a*y)) (hz : z*a= -(a*z)) :
    y*z*a = a*(y*z) := by
  rw [mul_assoc, hz, mul_neg, ← mul_assoc, hy, neg_mul, neg_neg, mul_assoc]

theorem tracePair {A : Type*} [AddCommGroup A] (tr : R →+ A)
    (cyclic : ∀ r s, tr (r*s) = tr (s*r))
    (v a b : R) (hc : v*a=a*v) :
    tr (v*anti a b)=tr (v*a*b)+tr (v*a*b) := by
  have h : tr (v*(b*a))=tr (v*a*b) := by
    rw [← mul_assoc, cyclic (v*b), ← mul_assoc, ← hc]
  unfold anti
  rw [mul_add, map_add, h, ← mul_assoc]

end Route402

#print axioms Route402.reflection
#print axioms Route402.oddSquare
#print axioms Route402.oddOrbit
#print axioms Route402.hidden
#print axioms Route402.commutes
#print axioms Route402.tracePair
