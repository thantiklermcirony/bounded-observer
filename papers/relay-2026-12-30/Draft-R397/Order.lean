import Mathlib.Tactic.NoncommRing

/-! R397. Jordan chains and the trace identity for a repeated label.
No matrix representation is assumed in the ring identities. -/

namespace Order397

variable {R : Type*} [Ring R]

def j (a b : R) := a*b+b*a
def c (a b : R) := a*b-b*a

theorem jordanAssoc (a b d : R) :
    c (c a b) d = j a (j b d) - j b (j a d) := by
  unfold c j
  noncomm_ring

theorem conjugate (a b : R) (ha : a*a=1) :
    j a (j a b) = 2*(b + a*b*a) := by
  unfold j
  calc
    _ = a*a*b + b*(a*a) + 2*(a*b*a) := by noncomm_ring
    _ = _ := by rw [ha, one_mul, mul_one]; noncomm_ring

theorem reorder (a b d : R) (hb : b*b=1) (h : j d a*b=b*j d a) :
    a*b*d*a*b*d + a*b*a*d*b*d = a*j d a*d := by
  calc
    _ = a*b*(j d a*b)*d := by unfold j; noncomm_ring
    _ = a*(b*b)*j d a*d := by rw [h]; noncomm_ring
    _ = _ := by rw [hb,mul_one]

theorem tripleExpansion (a b d : R) :
    c a b*d*c a b*d =
    a*b*d*a*b*d + b*a*d*b*a*d - (a*b*d*b*a*d + b*a*d*a*b*d) := by
  unfold c
  noncomm_ring

theorem twoSquares (a b : R) (ha : a*a=1) (hb : b*b=1) :
    c a b*c a b = a*b*a*b + b*a*b*a - (1+1) := by
  unfold c
  calc
    _ = a*b*a*b + b*a*b*a - (a*(b*b)*a + b*(a*a)*b) := by noncomm_ring
    _ = _ := by rw [ha,hb,mul_one,mul_one,ha,hb]

theorem splitSquare (x d : R) (hd : d*d=1) :
    j x d*j x d = x*d*x*d + d*x*d*x + x*x + d*x*x*d := by
  unfold j
  calc
    _ = x*d*x*d + d*x*d*x + x*(d*d)*x + d*x*x*d := by noncomm_ring
    _ = _ := by rw [hd,mul_one]

theorem release (a b : R) (ha : a*a=1) (t : R)
    (h : a*b+b*a=t) :
    b-a*b*a = 2*b-a*t := by
  rw [← h, mul_add, ← mul_assoc a a b, ha, one_mul]
  noncomm_ring

end Order397

#print axioms Order397.jordanAssoc
#print axioms Order397.conjugate
#print axioms Order397.reorder
#print axioms Order397.tripleExpansion
#print axioms Order397.twoSquares
#print axioms Order397.splitSquare
#print axioms Order397.release
