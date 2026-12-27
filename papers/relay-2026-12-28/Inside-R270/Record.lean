import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
open Matrix
namespace Record270
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 16000


variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem triangle_budget {p q r s : ℝ} (hp : 0 < p) (hs : 0 < s)
    (hz : 0 < q + r) {u v w : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1)
    (meet : p • u - q • v = r • v - s • w) : q + r ≤ p + s := by
  have k : (q + r) • v = p • u + s • w := by
    rw [add_smul]
    have h := sub_eq_sub_iff_add_eq_add.mp meet
    exact (add_comm _ _).trans h.symm
  have i := norm_add_le (p • u) (s • w)
  rw [← k, norm_smul, norm_smul, norm_smul, hu, hv, hw, Real.norm_eq_abs,
      Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hp, abs_of_pos hs, abs_of_pos hz] at i
  simpa only [mul_one] using i

theorem robust_excess {a b c d p q r s t : ℝ} (ha : p ≤ a+t) (hb : b-t ≤ q)
    (hc : c-t ≤ r) (hd : s ≤ d+t) (h : 4*t < b+c-a-d) : p+s < q+r := by
  linarith

theorem cross_forced {p s z C : ℝ} (hp : 0 < p) (hs : 0 < s)
    (h : z^2 = p^2+s^2+2*p*s*C) : C = (z^2-p^2-s^2)/(2*p*s) := by
  apply (eq_div_iff (by positivity : 2*p*s ≠ 0)).2
  linarith

theorem strict_sign {p s z C : ℝ} (hp : 0 < p) (hs : 0 < s)
    (h : z^2 = p^2+s^2+2*p*s*C) (hz : p+s < z) : 1 < C := by
  have k := mul_pos (sub_pos.mpr hz) (show 0 < z+(p+s) by linarith)
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ 2*p*s by positivity)
  linarith

theorem indefinite {C : ℝ} (h : 1 < C) : 1-C^2 < 0 ∧ 0 < 2+2*C ∧ 2-2*C < 0 := by
  have k := mul_pos (sub_pos.mpr h) (show 0 < C+1 by linarith)
  constructor
  · linarith
  constructor <;> linarith

theorem middle_products {p s z C : ℝ} (hz : z ≠ 0)
    (h : z^2 = p^2+s^2+2*p*s*C) :
    p*((p+s*C)/z)+s*((s+p*C)/z) = z := by
  field_simp
  linarith

theorem middle_speed {p s z C : ℝ} (hz : z ≠ 0)
    (h : z^2 = p^2+s^2+2*p*s*C) :
    ((p+s*C)/z)^2-1 = s^2*(C^2-1)/z^2 := by
  field_simp
  linarith

theorem interval_agreement {p q r s C : ℝ} (hz : q+r ≠ 0)
    (h : (q+r)^2 = p^2+s^2+2*p*s*C) :
    p^2+q^2-2*p*q*((p+s*C)/(q+r)) = r^2+s^2-2*r*s*((s+p*C)/(q+r)) := by
  field_simp
  linear_combination (q-r)*h

theorem third_coefficients {p q r s : ℝ} (hz : q+r ≠ 0) :
    p-q*(p/(q+r))=p*r/(q+r) ∧ q*(s/(q+r))=q*s/(q+r) := by
  constructor <;> field_simp
  ring

theorem joining {p q r s a b x : ℝ} (h : p*a+s*b = q+r)
    (hu : p^2*(a^2-1)=x^2) (hw : s^2*(b^2-1)=x^2) :
    (p*a-q)^2-x^2 = (r-s*b)^2-x^2 ∧
    (p*a-q)^2-x^2 = p^2+q^2-2*p*q*a ∧ (r-s*b)^2-x^2 = r^2+s^2-2*r*s*b := by
  rw [show p*a-q = r-s*b by linarith] at *
  constructor
  · rfl
  constructor
  · rw [show r-s*b = p*a-q by linarith]
    linarith
  · linarith

theorem fourth_test {t x g j a b : ℝ} (ht : g - j*a = t) (hx : -(j*b) = x)
    (hj : j ≠ 0) : (a^2-b^2 = 1) ↔ ((g-t)^2-x^2 = j^2) := by
  rw [← ht, ← hx, show (g-(g-j*a))^2-(-(j*b))^2 = j^2*(a^2-b^2) by ring]
  constructor
  · intro h
    rw [h, mul_one]
  · intro h
    apply mul_left_cancel₀ (pow_ne_zero 2 hj)
    simpa only [mul_one] using h

theorem clock_plane {x y i j S H : ℝ} (hi : i ≠ 0) (hj : j ≠ 0)
    (h : S = (x/i)^2+(y/j)^2-2*(x/i)*(y/j)*H) :
    2*x*y*H = (j/i)*x^2+(i/j)*y^2-i*j*S := by
  rw [h]
  field_simp
  ring

theorem gain_unique {A B u v : ℝ} (ha : 0 < A) (hb : 0 < B)
    (hu : 0 < u) (hv : 0 < v) (h : A*u-B/u = A*v-B/v) : u = v := by
  have k : 0 < A*u*v+B := by positivity
  field_simp at h
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show (u-v)*(A*u*v+B) = 0 by linarith)).resolve_right k.ne'

theorem contact_polynomial {u v : ℝ} :
    (1-u^2)*(1-v^2) + (u-v)^2 = (1-u*v)^2 := by ring

theorem placement_invariant {a b u v t x : ℝ} (h : a-b=t) (k : a*u-b*v=x) :
    a^2*(1-u^2)+b^2*(1-v^2)-2*a*b*(1-u*v) = t^2-x^2 := by
  rw [← h, ← k]
  ring

theorem mixture_strict {c d f g : ℝ} (hc : 1 < c) (hd : c < d)
    (hf : f^2=c^2-1) (hg : g^2=d^2-1) (h1 : 0 < f) (h2 : 0 < g) :
    (1+d/g)/2 < (1+c/f)/2 := by
  have e : 0 < d := by linarith
  have e' : 0 < c := by linarith
  have m : (d*f)^2 < (c*g)^2 := by
    rw [mul_pow, mul_pow, hf, hg]
    linarith [mul_pos (sub_pos.mpr hd) (add_pos e e')]
  have n : d*f < c*g := by
    by_contra! hn
    exact (not_lt_of_ge (pow_le_pow_left₀ (mul_pos e' h2).le hn 2)) m
  linarith [(div_lt_div_iff₀ h2 h1).mpr n]

theorem interval_direct {p q r s a : ℝ} (hz : q+r ≠ 0)
    (h : 2*p*(q+r)*a = (q+r)^2+p^2-s^2) :
    p^2+q^2-2*p*q*a = (r*p^2+q*s^2)/(q+r)-q*r := by
  field_simp
  linear_combination -q*h

theorem alternating_products {a b c d : ℝ} (hb : b ≠ 0) (hc : c ≠ 0)
    (h : a*b=b*c) (k : b*c=c*d) : a=c ∧ b=d := by
  constructor
  · apply mul_right_cancel₀ hb
    rw [h,mul_comm]
  · apply mul_right_cancel₀ hc
    rw [k,mul_comm]

theorem exponential_coefficients {a b u v : ℝ}
    (h : a*u+b=0) (k : a*v+b=0) (d : u ≠ v) : a=0 ∧ b=0 := by
  have z := (mul_eq_zero.mp (show a*(u-v)=0 by linarith)).resolve_right (sub_ne_zero.mpr d)
  subst a
  simpa using h

theorem competing_rate :
    let f := fun v : ℝ => (1-v^2)*(1+25*v^2/36)
    f 0 = 1 ∧ f (3/5) = 4/5 ∧ 10*f (9/10) = 95/32 ∧
    (4:ℝ)+4 < 5+5 ∧ 5+(95:ℝ)/32 < 4+8 ∧ ((95:ℝ)/32)^2 < 19 := by
  norm_num

theorem null_control {p q r s : ℝ} (h : q+r=p+s) :
    (q+r)^2-p^2-s^2=2*p*s := by rw [h]; ring

end

#print axioms triangle_budget
#print axioms robust_excess
#print axioms cross_forced
#print axioms strict_sign
#print axioms indefinite
#print axioms middle_products
#print axioms middle_speed
#print axioms interval_agreement
#print axioms third_coefficients
#print axioms joining
#print axioms fourth_test
#print axioms clock_plane
#print axioms gain_unique
#print axioms contact_polynomial
#print axioms placement_invariant
#print axioms mixture_strict
#print axioms interval_direct
#print axioms alternating_products
#print axioms exponential_coefficients
#print axioms competing_rate
#print axioms null_control
end Record270
