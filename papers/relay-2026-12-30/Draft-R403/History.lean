import Mathlib.Tactic.NoncommRing
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-! R403. Filtering the product by averaging both commuting conjugations.
The two A-terms and D-terms can carry arbitrary scalar coefficients. -/
namespace History403

variable {R : Type*} [Ring R]

def mixed (x d e l y z f : R) := (x+d+e)*l*(y+z+f)

theorem filter (x d e l y z f : R) :
    mixed x d e l y z f +
    mixed x (-d) (-e) (-l) y (-z) (-f) +
    mixed x (-d) e (-l) y (-z) f +
    mixed x d (-e) l y z (-f) =
    4*(x*l*z+d*l*y) := by
  unfold mixed
  noncomm_ring

theorem compress (x d e l y z f p : R) (a b : R →+* R)
    (ha : ∀ m, p*a m*p=p*m*p) (hb : ∀ m, p*b m*p=p*m*p)
    (ax : a x=x) (ad : a d= -d) (ae : a e= -e) (al : a l= -l)
    (ay : a y=y) (az : a z= -z) (af : a f= -f)
    (bx : b x=x) (bd : b d= -d) (be : b e=e) (bl : b l= -l)
    (byy : b y=y) (bz : b z= -z) (bf : b f=f) :
    4*(p*mixed x d e l y z f*p)=4*(p*(x*l*z+d*l*y)*p) := by
  let m := mixed x d e l y z f
  have avg : m+a m+b m+a (b m)=4*(x*l*z+d*l*y) := by
    simpa only [m, mixed, map_add, map_mul, map_neg, ax, ad, ae, al, ay, az, af,
      bx, bd, be, bl, byy, bz, bf, neg_neg] using filter x d e l y z f
  calc
    _ = p*(m+a m+b m+a (b m))*p := by
      rw [mul_add, mul_add, mul_add, add_mul, add_mul, add_mul, ha m, hb m,
        ha (b m), hb m]
      change 4*(p*m*p)=_
      noncomm_ring
    _ = _ := by rw [avg]; noncomm_ring

theorem endpoints (a b d : R) (hd : d*d=1) (db : d*b= -(b*d))
    (ba : b*a=a*b) :
    a*(b*d)*d=a*b ∧ d*(b*d)*a= -(a*b) := by
  constructor
  · rw [mul_assoc, mul_assoc b d d, hd, mul_one]
  · rw [← mul_assoc d b d, db, neg_mul, mul_assoc b d d, hd, mul_one, neg_mul, ba]

theorem kernel (r s a b c u v : ℝ) (hr : r^2=1) (hs : s^2=1) :
    (1 + a*r*(c*r) + b*s*(c*s) + (a*r)*(b*s)*((c^2-u*v)*r*s))/4 =
    (1+(a+b)*c+a*b*(c^2-u*v))/4 := by
  ring_nf
  rw [hr,hs]
  ring

end History403

#print axioms History403.filter
#print axioms History403.compress
#print axioms History403.endpoints
#print axioms History403.kernel
