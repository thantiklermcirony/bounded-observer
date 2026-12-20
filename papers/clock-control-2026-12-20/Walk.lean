import Mathlib.Tactic.NoncommRing

/- Fixed-space operator algebra used by the response construction.
   The port and register maps can be padded with zero blocks to live in
   one endomorphism ring. Use the projection-only identities below. -/
namespace Walk

variable {R : Type*} [Ring R]

def coin (p : R) := p + p - 1

theorem reflection (p : R) (hp : p*p = p) : coin p * coin p = 1 := by
  simp only [coin, mul_sub, sub_mul, mul_add, add_mul, hp, mul_one, one_mul]
  noncomm_ring

theorem left_inverse (p s : R) (hp : p*p = p) (hs : s*s = 1) :
    (coin p*s)*(s*coin p) = 1 := by
  rw [← mul_assoc, mul_assoc (coin p) s s, hs, mul_one, reflection p hp]

theorem projected_tick (p s : R) (hp : p*p = p) :
    p*(s*coin p + coin p*s) = (p*s*p+p*s*p)*p := by
  have h : p*s*p*p = p*s*p := by rw [mul_assoc (p*s) p p,hp]
  rw [add_mul,h]
  have h1 : p*coin p = p := by
    rw [coin, mul_sub, mul_add, hp, mul_one]
    noncomm_ring
  rw [mul_add, ← mul_assoc p (coin p), h1]
  unfold coin
  noncomm_ring

theorem front (p s w : R) (hw : p*w = 0) :
    p*(s*coin p)*w = -(p*s*w) := by
  rw [mul_assoc, mul_assoc, coin, sub_mul, add_mul, hw, one_mul]
  noncomm_ring

theorem projection_recurrence (p u v c w : R) (n : ℕ) (hu : v*u = 1)
    (hc : p*(u+v) = (c+c)*p) :
    p*u^(n+2)*w = (c+c)*(p*u^(n+1)*w) - p*u^n*w := by
  have h : v*u^(n+1)=u^n := by rw [pow_succ', ← mul_assoc, hu, one_mul]
  have e := congrArg (fun y => y*u^(n+1)*w) hc
  change p*(u+v)*u^(n+1)*w = (c+c)*p*u^(n+1)*w at e
  rw [mul_assoc p (u+v), add_mul, h, ← pow_succ', mul_add, add_mul,
      mul_assoc (c+c) p, mul_assoc (c+c)] at e
  exact eq_sub_of_add_eq e

theorem reversed_tick (p s : R) (hp : p*p=p) :
    coin p * (s*coin p) * coin p = coin p*s := by
  rw [← mul_assoc, mul_assoc (coin p*s), reflection p hp, mul_one]

end Walk
