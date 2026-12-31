import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Selected inequalities for the surviving two-dimensional cross block.
The finite coefficient enclosures and the spectral argument are separate. -/
namespace Relation480

theorem determinant (t r : ℕ) (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (bx : x ≤ (132/1000)*(39/1000)^t*(322/1000)^r)
    (by' : y ≤ (152/1000)*(39/1000)^t*(355/1000)^r)
    (bz : (38/1000)*(46/1000)^t*(319/1000)^r ≤ z) :
    x*y < z := by
  have a : (39/1000 : ℝ)^t * (39/1000)^t ≤ (46/1000)^t := by
    rw [← mul_pow]
    exact pow_le_pow_left₀ (by norm_num) (by norm_num) t
  have b : (322/1000 : ℝ)^r * (355/1000)^r ≤ (319/1000)^r := by
    rw [← mul_pow]
    exact pow_le_pow_left₀ (by norm_num) (by norm_num) r
  calc
    x*y ≤ _ := mul_le_mul bx by' hy (hx.trans bx)
    _ = (132/1000)*(152/1000) * ((39/1000 : ℝ)^t * (39/1000)^t) *
          ((322/1000)^r * (355/1000)^r) := by ring
    _ ≤ (132/1000)*(152/1000)*(46/1000 : ℝ)^t*(319/1000)^r := by
      exact mul_le_mul (mul_le_mul_of_nonneg_left a (by norm_num)) b
        (by positivity) (by positivity)
    _ < (38/1000 : ℝ)*(46/1000)^t*(319/1000)^r := by
      exact mul_lt_mul_of_pos_right
        (mul_lt_mul_of_pos_right (by norm_num) (by positivity)) (by positivity)
    _ ≤ z := bz

theorem norm_square (x y z : ℝ) :
    1+x^2+y^2+z^2+2*(z-x*y) = (1+z)^2+(y-x)^2 := by ring

theorem gain (x y z : ℝ) (h : x < y) :
    (1+z)^2 < (1+z)^2 + (y-x)^2 := by
  exact lt_add_of_pos_right _ (sq_pos_of_ne_zero (sub_ne_zero.mpr h.ne'))

theorem residual (x y z : ℝ) (a : x < 152/1000) (b : y < 152/1000)
    (c : z < 146/1000) (u : 0 ≤ x) (v : 0 ≤ y) :
    z-x*y < 1-x^2 ∧ z-x*y < 1-y^2 := by
  have p := mul_nonneg u v
  have q := mul_self_lt_mul_self u a
  have r := mul_self_lt_mul_self v b
  constructor <;> nlinarith

theorem gap_identity (s d a b x y z : ℝ)
    (ns : s = 1+z) (nd : d = y-x) (na : a = x+y) (nb : b = 1-z) :
    s^2+d^2 = a^2+b^2+4*(z-x*y) := by
  rw [ns, nd, na, nb]
  ring

theorem effect_identity (s d a b u v w : ℝ) :
    ((s^2+d^2)+s*(a*v+b*u))^2 -
      (s^2+d^2)*((s+a*v+b*u)^2+d^2*w^2) =
    d^2*((s^2+d^2)*(1-w^2)-(a*v+b*u)^2) := by ring

theorem effect_lower (s d a b u v w det : ℝ)
    (gap : s^2+d^2 = a^2+b^2+4*det)
    (ball : v^2+w^2+u^2 ≤ 1) :
    d^2*(4*det*(1-w^2)) ≤
      ((s^2+d^2)+s*(a*v+b*u))^2 -
        (s^2+d^2)*((s+a*v+b*u)^2+d^2*w^2) := by
  rw [effect_identity]
  apply mul_le_mul_of_nonneg_left _ (sq_nonneg d)
  have cs : (a*v+b*u)^2 ≤ (a^2+b^2)*(v^2+u^2) := by
    nlinarith [sq_nonneg (a*u-b*v)]
  have lift := mul_le_mul_of_nonneg_left
    (show v^2+u^2 ≤ 1-w^2 by linarith) (show 0 ≤ a^2+b^2 by positivity)
  rw [gap]
  linarith

theorem equality_axis (s d a b u v w det : ℝ)
    (gap : s^2+d^2 = a^2+b^2+4*det)
    (ball : v^2+w^2+u^2 ≤ 1) (hd : 0 < d) (hp : 0 < det)
    (tight : ((s^2+d^2)+s*(a*v+b*u))^2 =
        (s^2+d^2)*((s+a*v+b*u)^2+d^2*w^2)) :
    v = 0 ∧ u = 0 ∧ w^2 = 1 := by
  have lo := effect_lower s d a b u v w det gap ball
  rw [tight, sub_self] at lo
  have hw : 1 ≤ w^2 := by
    by_contra! bad
    have : 0 < d^2*(4*det*(1-w^2)) := by positivity
    exact (not_lt_of_ge lo) this
  have hv : v = 0 := by
    by_contra bad
    nlinarith [sq_pos_of_ne_zero bad, sq_nonneg u]
  have hu : u = 0 := by
    by_contra bad
    nlinarith [sq_pos_of_ne_zero bad, sq_nonneg v]
  exact ⟨hv, hu, by nlinarith [sq_nonneg v, sq_nonneg u]⟩

theorem quadratic_cost (N det d v top m : ℝ)
    (ht : 0 ≤ top) (bound : top ≤ 2*N^2)
    (loss : 4*det*d^2*v^2 ≤ top^2 - N^2*m^2) (nonneg : 0 ≤ det) :
    det*d^2*v^2 ≤ N^2*(top-N*m) := by
  have h : N^2*m^2 ≤ top^2 := by
    have h0 : 0 ≤ 4*det*d^2*v^2 := by positivity
    linarith
  have h1 : N*m ≤ top := by
    by_contra! bad
    have big := mul_self_lt_mul_self ht bad
    nlinarith
  have h2 := mul_nonneg (sub_nonneg.mpr h1)
    (show 0 ≤ 4*N^2-(top+N*m) by linarith)
  linarith

end Relation480

#print axioms Relation480.determinant
#print axioms Relation480.norm_square
#print axioms Relation480.gain
#print axioms Relation480.residual
#print axioms Relation480.gap_identity
#print axioms Relation480.effect_identity
#print axioms Relation480.effect_lower
#print axioms Relation480.equality_axis
#print axioms Relation480.quadratic_cost
