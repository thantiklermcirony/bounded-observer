import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Ray

theorem gapIdentity {a z h p q : ℝ}
    (one : 2*p*q + q^2 = 2*a + 1)
    (two : 2*p*((z+h)*q) + ((z+h)*q)^2 = 2*a*z + z^2) :
    (z+h)*(z+h-1)*q^2 = z*(z-1)-(2*a+1)*h := by
  linear_combination two - (z+h)*one

theorem scaledRadius {a p q R : ℝ}
    (one : 2*p*q + q^2 = 2*a + 1) (zero : p^2 = a^2 + R) :
    4*q^2*R = (1-q^2)*((2*a+1)^2-q^2) := by
  have t : 2*p*q = 2*a+1-q^2 := by linarith
  have k := congrArg (fun x : ℝ => x^2) t
  linear_combination k - 4*q^2*zero

theorem splitNumerator (u z h : ℝ) :
    u^2*(z+h)*(z+h-1) - (z*(z-1)-u*h) =
    (u*(h+z)+z)*(u*(h+z-1)-(z-1)) := by ring

theorem splitFirst (u z h : ℝ) :
    (z+h)*(z+h-1) - (z*(z-1)-u*h) = h*(h+2*z-1+u) := by ring

theorem distanceOrder {z h t : ℝ} (dom : h < z*(z-1)*t)
    (pos : 0 < h) :
    z*(h+(z-1)*(1-t)) < (z-1)*(h+z*(1+t)) := by nlinarith

theorem reciprocalCubes {a b z : ℝ} (hb : 0 < b) (ba : b < a)
    (hz : 1 < z) (pair : z*b < (z-1)*a) :
    z / a^3 < (z-1) / b^3 := by
  have ha := hb.trans ba
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  have k := mul_lt_mul_of_pos_right pair (by positivity : 0 < b^2)
  have j := mul_lt_mul_of_pos_left (pow_lt_pow_left₀ ba hb.le (by decide : (2:ℕ) ≠ 0))
    (by have := sub_pos.mpr hz; positivity : 0 < (z-1)*a)
  linarith

theorem poleBound {u v Q h : ℝ} (hv : 0 < v) (uv : v < u)
    (hh : 0 < h) (dom : u*h < Q) :
    (u^2-v^2)/Q^2 < (u/(Q-u*h))^2 - (v/(Q-v*h))^2 := by
  have hu := hv.trans uv
  have hvq := (mul_lt_mul_of_pos_right uv hh).trans dom
  have hq := (mul_pos hv hh).trans hvq
  have a := sub_pos.mpr dom
  have b := sub_pos.mpr hvq
  have h1 : (u-v)/Q < u/(Q-u*h) - v/(Q-v*h) := by
    rw [div_sub_div _ _ a.ne' b.ne',div_lt_div_iff₀ hq (mul_pos a b)]
    have c := mul_lt_mul_of_pos_left
      (mul_lt_mul (show Q-u*h < Q by nlinarith) (show Q-v*h ≤ Q by nlinarith)
        b hq.le) (sub_pos.mpr uv)
    linarith
  have h2 : (u+v)/Q < u/(Q-u*h) + v/(Q-v*h) := by
    rw [add_div]
    exact add_lt_add
      (div_lt_div_of_pos_left hu a (by nlinarith))
      (div_lt_div_of_pos_left hv b (by nlinarith))
  calc
    _ = ((u-v)/Q)*((u+v)/Q) := by rw [div_mul_div_comm]; ring
    _ < (u/(Q-u*h)-v/(Q-v*h))*(u/(Q-u*h)+v/(Q-v*h)) :=
      mul_lt_mul h1 h2.le (by positivity) ((div_pos (sub_pos.mpr uv) hq).trans h1).le
    _ = _ := by ring

theorem curvature {a b c u v Q : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : (u^2-v^2)/Q^2 < c) :
    0 < a+b+c-(u^2-v^2)/Q^2 := by linarith

def chord (f : ℝ → ℝ) (a b x y : ℝ) :=
  a*f x + b*f y - f (a*x+b*y)

theorem chordGap (f g : ℝ → ℝ) (s : Set ℝ) (k x y a b : ℝ)
    (cv : StrictConvexOn ℝ s (fun t => f t - g t - k*t^2/2))
    (hx : x ∈ s) (hy : y ∈ s) (diff : x ≠ y)
    (ha : 0 < a) (hb : 0 < b) (unit : a+b=1) :
    k*(a*x+b*y-x)*(y-(a*x+b*y))/2 < chord f a b x y - chord g a b x y := by
  have w := cv.2 hx hy diff ha hb unit
  simp only [smul_eq_mul] at w
  unfold chord
  rw [show a*x+b*y-x = b*(y-x) by linear_combination x*unit,
      show y-(a*x+b*y) = a*(y-x) by linear_combination -y*unit]
  have id : a*x^2 + b*y^2 - (a*x+b*y)^2 = a*b*(y-x)^2 := by
    linear_combination -(a*x^2+b*y^2)*unit
  have s1 : k*(a*x^2 + b*y^2 - (a*x+b*y)^2) = k*(a*b*(y-x)^2) := by rw [id]
  linarith only [w,s1]

/-- A three-point comparison rejects a second fitted curve with a constant
    offset, given the displayed differential bound for their difference. -/
theorem thirdReading (f g : ℝ → ℝ) (s : Set ℝ) (k x y a b c : ℝ)
    (sc : Convex ℝ s) (kh : 0 < k)
    (cont : ContinuousOn (fun t => f t - g t - k*t^2/2) s)
    (diff2 : ∀ t ∈ interior s, 0 < (deriv^[2] (fun t => f t - g t - k*t^2/2)) t)
    (hx : x ∈ s) (hy : y ∈ s) (lt : x < y)
    (ha : 0 < a) (hb : 0 < b) (unit : a+b=1)
    (left : f x - g x = c) (right : f y - g y = c) :
    f (a*x+b*y) - g (a*x+b*y) < c := by
  have cv := strictConvexOn_of_deriv2_pos sc cont diff2
  have d := chordGap f g s k x y a b cv hx hy lt.ne ha hb unit
  have h₁ : 0 < a*x+b*y-x := by
    rw [show a*x+b*y-x = b*(y-x) by linear_combination x*unit]
    exact mul_pos hb (sub_pos.mpr lt)
  have h₂ : 0 < y-(a*x+b*y) := by
    rw [show y-(a*x+b*y) = a*(y-x) by linear_combination -y*unit]
    exact mul_pos ha (sub_pos.mpr lt)
  have w := lt_trans (by positivity) d
  unfold chord at w
  have q : a*(f x-g x)+b*(f y-g y) = c := by
    rw [left,right,← add_mul,unit,one_mul]
  linarith

theorem commonRatio {f g c t : ℝ} (hf : 0 < f) (hg : 0 < g)
    (ht : 0 < t) (hc : 0 < c) :
    Real.log (f*t) - Real.log (g*t) = Real.log (f*c) - Real.log (g*c) := by
  rw [Real.log_mul hf.ne' ht.ne', Real.log_mul hg.ne' ht.ne',
      Real.log_mul hf.ne' hc.ne', Real.log_mul hg.ne' hc.ne']
  ring


end Ray
#print axioms Ray.gapIdentity
#print axioms Ray.scaledRadius
#print axioms Ray.splitNumerator
#print axioms Ray.splitFirst
#print axioms Ray.distanceOrder
#print axioms Ray.reciprocalCubes
#print axioms Ray.poleBound
#print axioms Ray.curvature
#print axioms Ray.chordGap
#print axioms Ray.thirdReading
#print axioms Ray.commonRatio
