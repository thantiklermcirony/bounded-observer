import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Rival
open Finset
noncomputable section

-- Factor at each retained distinct scalar frequency.
theorem root (F : Finset ℝ) (r : ℝ) (hr : r ∈ F) :
    (∏ z ∈ F, (r-z)) = 0 :=
  Finset.prod_eq_zero hr (sub_self r)

theorem same_on_kernel (h c u : ℝ) (hu : u = 0) :
    h - c*u^2 = h := by simp [hu]

theorem lowered (h c u : ℝ) (hc : 0 ≤ c) :
    h - c*u^2 ≤ h :=
  sub_le_self _ (mul_nonneg hc (sq_nonneg u))

-- Eigenvalues sorted in descending order.
theorem no_new_lines (j cutoff b a : ℝ)
    (h : b ≤ a) (h0 : a < cutoff) (hb : j ≤ b) :
    j < cutoff := lt_of_le_of_lt (hb.trans h) h0

-- A sign-free version of the min-max witness using its Rayleigh quotient.
theorem strict (a b h d : ℝ) (ha : h ≤ a) (hb : b ≤ h-d)
    (hd : 0 ≤ d) (joint : h = a → d = 0 → False) : b < a := by
  by_contra! bad
  exact joint (by linarith) (by linarith)

-- Quantitative projection estimate. x is the norm away from the original
-- level, y the norm away from the local kernel and r its minimal leakage
-- on that level. g and d are positive penalties on the two components.
theorem combine (g d x y : ℝ) :
    (g+d)*(g*x^2+d*y^2) - g*d*(x+y)^2 = (g*x-d*y)^2 := by ring

theorem harmonic (g d r x y : ℝ) (hg : 0 < g) (hd : 0 < d)
    (hr : 0 ≤ r) (bound : r ≤ x+y) :
    g*d*r^2/(g+d) ≤ g*x^2+d*y^2 := by
  have hr' := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hr bound 2)
    (mul_pos hg hd).le
  rw [div_le_iff₀ (by linarith : 0 < g+d)]
  linarith only [hr', combine g d x y, sq_nonneg (g*x-d*y)]

theorem gap (a b h g d r x y : ℝ) (hg : 0 < g) (hd : 0 < d)
    (hr : 0 ≤ r) (bound : r ≤ x+y)
    (ha : g*x^2 ≤ a-h) (hb : b ≤ h-d*y^2) :
    g*d*r^2/(g+d) ≤ a-b := by
  linarith only [harmonic g d r x y hg hd hr bound,ha,hb]

theorem local_penalty (s C r f : ℝ) (hs : 0 ≤ s) (hc : 0 < C)
    (hr : 0 ≤ r) (h : r ≤ C*f) :
    s/C^2*r^2 ≤ s*f^2 := by
  have w := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hr h 2) hs
  field_simp
  linarith

-- B is the rival's ranked energy as a function of signed strength.
theorem signed_pair (B : ℝ → ℝ) (mono : Monotone B)
    (t s U V d : ℝ)
    (atPlus : d ≤ U-B t) (atMinus : d ≤ V-B (-t)) :
    d ≤ U-B s ∨ d ≤ V-B (-s) := by
  rcases le_total s t with a|a
  · left
    linarith [mono a]
  · right
    linarith [mono (neg_le_neg a)]

theorem separated (u v z d e : ℝ) (huv : d ≤ u-v) (hd : 2*e < d)
    (hu : |z-u| ≤ e) : e < |z-v| := by
  linarith [(abs_le.mp hu).1, le_abs_self (z-v)]

theorem mismatch (B : ℝ → ℝ) (mono : Monotone B)
    (t s U V u v d e : ℝ)
    (atPlus : d ≤ U-B t) (atMinus : d ≤ V-B (-t)) (hd : 2*e < d)
    (hu : |u-U| ≤ e) (hv : |v-V| ≤ e) :
    e < |u-B s| ∨ e < |v-B (-s)| := by
  rcases signed_pair B mono t s U V d atPlus atMinus with a|a
  · exact Or.inl (separated U (B s) u d e a hd hu)
  · exact Or.inr (separated V (B (-s)) v d e a hd hv)

-- Three-site characteristic polynomial times six.
def cubic (m t x : ℝ) :=
  6*x*(x+1)*(x+m)-t*(2*(x+1)*(x+m)+3*x*(x+m)+x*(x+1))

theorem free_roots (m : ℝ) :
    cubic m 0 0 = 0 ∧ cubic m 0 (-1) = 0 ∧ cubic m 0 (-m) = 0 := by
  simp [cubic]

theorem cubic_det (m t x : ℝ) :
    cubic m t x =
      6*((x+1-t+(m-3)/6)*((x+2+4*(m-3)/6)*(x+1+(m-3)/6)-(-1-2*(m-3)/6)^2)
        -(-1-2*(m-3)/6)^2*((x+1+(m-3)/6)-(m-3)/6)
        +(m-3)/6*((-1-2*(m-3)/6)^2-(m-3)/6*(x+2+4*(m-3)/6))) := by
  unfold cubic
  ring

-- One fixed rank-one perturbation. Subtracting the two secular equations
-- removes its common strength.
theorem divided (x y z w : ℝ) (hx : x ≠ z) (hy : y ≠ z) :
    w/(x-z)-w/(y-z) = (y-x)*(w/((x-z)*(y-z))) := by
  have h := sub_ne_zero.mpr hx
  have k := sub_ne_zero.mpr hy
  field_simp
  ring

theorem subtract (x y c v₁ v₂ h₁ h₂ rv rh : ℝ)
    (hne : x ≠ y) (h : v₁+h₁=c) (g : v₂+h₂=c)
    (dv : v₁-v₂=(y-x)*rv) (dh : h₁-h₂=(y-x)*rh) :
    -rv=rh := by
  apply mul_left_cancel₀ (sub_ne_zero.mpr hne.symm)
  linarith

theorem hidden_order (x y a b : ℝ)
    (hx : a < x) (hy : a < y) (hb : b < a) :
    (x-a)*(y-a) < (x-b)*(y-b) := by
  exact mul_lt_mul_of_pos_of_nonneg' (by linarith) (by linarith) (by linarith)
    (by linarith)

theorem unique_hidden (x y a b : ℝ)
    (ax : a < x) (ay' : a < y) (bx : b < x) (by' : b < y)
    (h : (x-a)*(y-a)=(x-b)*(y-b)) : a=b := by
  rcases lt_trichotomy a b with e|e|e
  · exact False.elim ((ne_of_gt (hidden_order x y b a bx by' e)) h)
  · exact e
  · exact False.elim ((ne_of_lt (hidden_order x y a b ax ay' e)) h)

theorem one_column (q x y z t : ℝ) :
    (q*x*z)*(q*y*t)-(q*x*t)*(q*y*z)=0 := by ring

theorem two_columns (q r x y z t a b c d : ℝ) :
    (q*x*z+r*a*c)*(q*y*t+r*b*d)-(q*x*t+r*a*d)*(q*y*z+r*b*c) =
    q*r*(x*b-y*a)*(z*d-t*c) := by ring

theorem cauchy (x y a b : ℝ)
    (hxa : x ≠ a) (hya : y ≠ a) (hxb : x ≠ b) (hyb : y ≠ b) :
    1/((x-a)*(y-b))-1/((x-b)*(y-a)) =
    (x-y)*(b-a)/((x-a)*(y-b)*(x-b)*(y-a)) := by
  have i := sub_ne_zero.mpr hxa
  have j := sub_ne_zero.mpr hya
  have k := sub_ne_zero.mpr hxb
  have l := sub_ne_zero.mpr hyb
  field_simp
  ring

end
end Rival

#print axioms Rival.root
#print axioms Rival.same_on_kernel
#print axioms Rival.lowered
#print axioms Rival.no_new_lines
#print axioms Rival.strict
#print axioms Rival.combine
#print axioms Rival.harmonic
#print axioms Rival.gap
#print axioms Rival.local_penalty
#print axioms Rival.signed_pair
#print axioms Rival.separated
#print axioms Rival.mismatch
#print axioms Rival.free_roots
#print axioms Rival.cubic_det
#print axioms Rival.divided
#print axioms Rival.subtract
#print axioms Rival.hidden_order
#print axioms Rival.unique_hidden
#print axioms Rival.one_column
#print axioms Rival.two_columns
#print axioms Rival.cauchy
