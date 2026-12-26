import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pair216
noncomputable section

def base (g x y a b : ℝ) : ℝ :=
  (x + a^2/x + y + b^2/y)/2 - g*x*y/(x+y)

theorem merge {S T : ℝ} (hS : 0 < S) (hT : 0 < T) (p r : ℝ) :
    ((1-p)*S+(1-r)*T)*(p*S+r*T)/(S+T) -
    S*p*(1-p) - T*r*(1-r) = S*T*(p-r)^2/(S+T) := by
  have h := add_pos hS hT
  field_simp
  ring

theorem loss {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    x*y/(x+y) - x*y/(1+x+y) ≤ 1/4 := by
  have h := add_pos hx hy
  have j : 0 < 1+x+y := by linarith
  field_simp
  linarith only [sq_nonneg (x-y), h]

theorem fractions {a b u v p : ℝ} (hu : 0 < u) (hv : 0 < v)
    (h : b*(1-p)*u = a*p*v) : p*(a/u) = (1-p)*(b/v) := by
  field_simp
  linarith only [h]

theorem scalar_square {s x a : ℝ} (hx : 0 < x) :
    s^2*x/2 + a^2/(2*x)-s*a = (s*x-a)^2/(2*x) := by
  field_simp
  ring

theorem tangent {x y : ℝ} (hx : 0 < x) (hy : 0 < y) (p : ℝ) :
    p^2*x+(1-p)^2*y-x*y/(x+y) = (p*x-(1-p)*y)^2/(x+y) := by
  have h := add_pos hx hy
  field_simp
  ring

theorem gap {g x y a b u v p : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hu : u^2=1-2*g*p^2) (hv : v^2=1-2*g*(1-p)^2) :
    base g x y a b - (u*a+v*b) =
    (u*x-a)^2/(2*x)+(v*y-b)^2/(2*y)+g*((p*x-(1-p)*y)^2/(x+y)) := by
  rw [← scalar_square hx,← scalar_square hy,← tangent hx hy,hu,hv]
  unfold base
  ring

theorem finite_error {s η x a ε : ℝ}
    (hx : 0 < x) (he : η*x=a) (he1 : η ≤ 1)
    (hb : (s*x-a)^2/(2*x) ≤ ε) : a*(s-η)^2 ≤ 2*ε := by
  have le : a ≤ x := by nlinarith
  have h : x*(s-η)^2 ≤ 2*ε := by
    apply le_of_mul_le_mul_right _ hx
    linarith only [(div_le_iff₀ (show 0 < 2*x by linarith)).mp (by rw [he]; exact hb :
      (s*x-η*x)^2/(2*x) ≤ ε)]
  exact (mul_le_mul_of_nonneg_right le (sq_nonneg _)).trans h

theorem amplify {t p u v g : ℝ} (ht : 1 < t) (hp : 0 < p) (hl : p < 1)
    (hu : 0 < u) (hv : 0 < v) (hg : 0 < g)
    (hu2 : u^2 = 1-2*g*p^2) (hv2 : v^2 = 1-2*g*(1-p)^2)
    (eq : t*((1-p)*u) = p*v) : 1/2 < p ∧ t < t*v/u := by
  have hx := mul_lt_mul_of_pos_right ht (mul_pos (sub_pos.mpr hl) hu)
  have key : v^2-u^2=2*g*(2*p-1) := by linarith
  have ph : 1/2 < p := by
    by_contra! h
    have lim : v ≤ u := by
      nlinarith only [hu,hv,key,mul_nonpos_of_nonneg_of_nonpos hg.le
        (show 2*p-1 ≤ 0 by linarith)]
    linarith only [eq,hx,mul_le_mul_of_nonneg_left lim hp.le,
      mul_le_mul_of_nonneg_right (show p ≤ 1-p by linarith) hu.le]
  have gt : u < v := by
    nlinarith only [hu,hv,key,mul_pos hg (show 0 < 2*p-1 by linarith)]
  exact ⟨ph,(lt_div_iff₀ hu).mpr (mul_lt_mul_of_pos_left gt (by linarith))⟩

theorem inverse {r t p f z : ℝ} (h : r*t*(1-p) = p*f) (hz : z=t*f) :
    r*z*(1-p) = p*f^2 := by
  rw [hz]
  linarith only [congrArg (fun u : ℝ => u*f) h]

end
end Pair216

#print axioms Pair216.merge
#print axioms Pair216.loss
#print axioms Pair216.fractions
#print axioms Pair216.scalar_square
#print axioms Pair216.tangent
#print axioms Pair216.gap
#print axioms Pair216.finite_error
#print axioms Pair216.amplify
#print axioms Pair216.inverse
