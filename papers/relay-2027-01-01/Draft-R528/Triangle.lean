import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside528.Triangle

theorem square {R : Type} [Ring R] (x y z : R) (hx : x*x=1) (hy : y*y=1)
    (hz : z*z=1) :
    (x-y)^2+(y-z)^2+(z-x)^2+(x+y+z)^2 = 9 := by
  calc
    _ = 3*(x*x+y*y+z*z) := by noncomm_ring
    _ = _ := by rw [hx,hy,hz]; norm_num

theorem residual (r u v w m a b c : ℝ)
    (norm : u+v+w+m=9) (root : r^2=3) :
    (u + r^2 - 2*r*a) + (v + r^2 - 2*r*b) +
      (w + r^2 - 2*r*c) + m = 2*r*(3*r-(a+b+c)) := by
  nlinarith

theorem other (d e t v w : ℝ)
    (diameter : d^2+t^2=4)
    (total : d^2+v^2+w^2+e^2=9)
    (down : 1 ≤ t+e) (up : t ≤ 1+e) :
    v^2+w^2 ≤ 4+2*t := by
  have hd : (1-t)^2 ≤ e^2 := by
    nlinarith [mul_nonneg (by linarith : 0 ≤ e+t-1) (by linarith : 0 ≤ e-t+1)]
  nlinarith

theorem mid (u s t d : ℝ) (hu : 2*u^2=1-t/2) (hs : 2*s^2=1+t/2)
    (h : d^2+t^2=4) (pu : 0 ≤ u) (ps : 0 ≤ s) (pd : 0 ≤ d) :
    d=4*u*s ∧ s^2=1-u^2 := by
  have hd : (4*u*s)^2=d^2 := by
    calc
      _ = 4*(2*u^2)*(2*s^2) := by ring
      _ = _ := by rw [hu,hs]; nlinarith
  have hp : 0 ≤ 4*u*s := mul_nonneg (mul_nonneg (by norm_num) pu) ps
  constructor <;> nlinarith

theorem cap (u v w d s : ℝ)
    (small : u ≤ d) (sides : v^2+w^2 ≤ 8*s^2) (pos : 0 ≤ s) :
    u+v+w ≤ d+4*s := by
  nlinarith [sq_nonneg (v-w)]

theorem paired (d s u a b p : ℝ) (hd : d=4*u*s)
    (ha : a ≤ 2*d) (hb : b ≤ d+4*s) (lo : 0 ≤ p) (hi : p ≤ 1) :
    (1-p)*a+p*b ≤ 4*s*((2-p)*u+p) := by
  have h1 := mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hi)
  have h2 := mul_le_mul_of_nonneg_left hb lo
  rw [hd] at h1 h2
  linarith only [h1,h2]

-- R527.Both, reused
theorem factor (u t c p : ℝ) (root : c*(1-2*t^2)=p*t) :
    (1-t^2)*(c*t+p)^2-(1-u^2)*(c*u+p)^2 =
      (u-t)^2*(c^2*u^2+2*c*(p+t*c)*u+p^2+3*c*p*t+t^2*c^2) := by
  linear_combination -(u-t)*(c*(t+u)+2*p)*root

theorem optimum (u t c p s r : ℝ) (root : c*(1-2*t^2)=p*t)
    (hu : 0 ≤ u) (ht : 0 ≤ t) (hc : 0 ≤ c) (hp : 0 ≤ p)
    (hs : s^2=1-u^2) (hr : r^2=1-t^2) (pr : 0 ≤ r) :
    4*s*(c*u+p) ≤ 4*r*(c*t+p) := by
  have h : (s*(c*u+p))^2 ≤ (r*(c*t+p))^2 := by
    rw [mul_pow, mul_pow r, hs,hr,← sub_nonneg,factor u t c p root]
    positivity
  have h0 : 0 ≤ r*(c*t+p) := by positivity
  have h1 : s*(c*u+p) ≤ r*(c*t+p) := by nlinarith
  linarith

open Finset

theorem blind {I : Type} [Fintype I] (w a b u s d : I → ℝ)
    (p t r M y0 y1 : ℝ)
    (nn : ∀ i, 0 ≤ w i) (unit : ∑ i, w i=1)
    (ha : ∀ i, a i ≤ 2*d i) (hb : ∀ i, b i ≤ d i+4*s i)
    (hd : ∀ i, d i=4*u i*s i)
    (hu : ∀ i, 0 ≤ u i) (hs : ∀ i, (s i)^2=1-(u i)^2)
    (hy0 : y0 ≤ ∑ i, w i*a i) (hy1 : y1 ≤ ∑ i, w i*b i)
    (lo : 0 ≤ p) (hi : p ≤ 1)
    (root : (2-p)*(1-2*t^2)=p*t)
    (ht : 0 ≤ t) (hr : r^2=1-t^2) (pr : 0 ≤ r)
    (value : M=4*r*((2-p)*t+p)) :
    (1-p)*y0+p*y1 ≤ M := by
  calc
    _ ≤ (1-p)*(∑ i, w i*a i)+p*(∑ i, w i*b i) :=
      add_le_add (mul_le_mul_of_nonneg_left hy0 (sub_nonneg.mpr hi))
        (mul_le_mul_of_nonneg_left hy1 lo)
    _ = ∑ i, w i*((1-p)*a i+p*b i) := by
      rw [mul_sum,mul_sum,← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      ring
    _ ≤ ∑ i, w i*M := by
      apply sum_le_sum
      intro i _
      apply mul_le_mul_of_nonneg_left _ (nn i)
      rw [value]
      exact (paired _ _ _ _ _ _ (hd i) (ha i) (hb i) lo hi).trans
        (optimum _ _ _ _ _ _ root (hu i) ht (by linarith) lo (hs i) hr pr)
    _ = _ := by rw [← sum_mul,unit,one_mul]

theorem signal (a b f y z m h p g B T : ℝ)
    (split : z ≤ f*(h+B*T)+(1-f)*B)
    (bound : (1-p)*y+p*h ≤ g) (mass : m=a+b*f)
    (hm : 0 ≤ m) (hb : 0 ≤ b) (mix : m*p=b*f) :
    a*y+b*z ≤ m*g + b*(1-f)*B+b*f*B*T := by
  have h0 := mul_le_mul_of_nonneg_left bound hm
  have h1 := mul_le_mul_of_nonneg_left split hb
  linarith only [h0,h1,congrArg (fun x => x*y) mass,
    congrArg (fun x => x*y) mix,congrArg (fun x => x*h) mix]

end Inside528.Triangle

#print axioms Inside528.Triangle.square
#print axioms Inside528.Triangle.residual
#print axioms Inside528.Triangle.other
#print axioms Inside528.Triangle.mid
#print axioms Inside528.Triangle.cap
#print axioms Inside528.Triangle.paired
#print axioms Inside528.Triangle.factor
#print axioms Inside528.Triangle.optimum
#print axioms Inside528.Triangle.blind
#print axioms Inside528.Triangle.signal
