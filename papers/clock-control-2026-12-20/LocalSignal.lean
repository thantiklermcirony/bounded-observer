import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/- Local switch, stress and causal oscillator identities over the reals.
   PDE well-posedness, spectral calculus and experimental assumptions are
   supplied in the companion notes. -/
namespace LocalSignal

theorem two_times (c a b d : ℝ) (hp : c*(a+b)+d ≤ 2) (hm : c*(a+b)-d ≤ 2) :
    c*(a+b) ≤ 2 := by linarith

theorem shared_error (c a b e : ℝ) (hc : 0 ≤ c)
    (ha : 1-2*e ≤ a) (hb : 1-2*e ≤ b)
    (hab : c*(a+b) ≤ 2) : c*(1-2*e) ≤ 1 := by
  nlinarith [mul_le_mul_of_nonneg_left (add_le_add ha hb) hc]

theorem twelfth_period (c e : ℝ) (hc : 0 < c) (hs : c^2 = 3/2)
    (h : c*(1-2*e) ≤ 1) : 917/10000 < e := by
  have a : 24493/20000 < c := by nlinarith
  by_contra! b
  nlinarith [mul_le_mul_of_nonneg_left b hc.le]

theorem spill (a b c d : ℝ) (h : c ≤ 2*a*b)
    (ha : a^2 ≤ d) (hb : b^2 ≤ d) : c ≤ 2*d := by
  nlinarith [sq_nonneg (a-b)]

theorem stress_balance (x y z w : ℝ) :
    x*(y^2+z^2)*w + y*(-x*y*w) + z*(-x*z*w) = 0 := by ring

theorem stress_trace (x y z w : ℝ) :
    ((y^2+z^2)*w+(x^2+z^2)*w+(x^2+y^2)*w)/2 = (x^2+y^2+z^2)*w := by ring

theorem stress_tt (x y z w a b c d e f : ℝ)
    (ht : a+b+c=0) (h1 : x*a+y*d+z*e=0)
    (h2 : x*d+y*b+z*f=0) (h3 : x*e+y*f+z*c=0) :
    w*((y^2+z^2)*a+(x^2+z^2)*b+(x^2+y^2)*c-2*(x*y*d+x*z*e+y*z*f))=0 := by
  linear_combination w*(x^2+y^2+z^2)*ht - w*x*h1 - w*y*h2 - w*z*h3

theorem naive_speed (l : ℝ) (hl : l ≠ 0) : 1 < 1+l^2 := by
  nlinarith [sq_pos_of_ne_zero hl]

theorem cone_cost (l a : ℝ) (ha : 0 < a)
    (hc : 1/a+l^2 ≤ 1) : 1 ≤ a*(1-l^2) := by
  have h := (div_le_iff₀ ha).mp (show 1/a ≤ 1-l^2 by linarith)
  linarith

theorem flux_bound (s l p q : ℝ) (h : s^2+l^2 = 1) :
    (s*p+l*q)^2 ≤ p^2+q^2 := by
  have he : p^2+q^2 - (s*p+l*q)^2 = (l*p-s*q)^2 := by
    linear_combination -(p^2+q^2)*h
  linarith [sq_nonneg (l*p-s*q)]

theorem energy_flux (v g a : ℝ) (hv : v^2 ≤ a) :
    2*v*g ≤ a+g^2 ∧ -(a+g^2) ≤ 2*v*g := by
  constructor <;> nlinarith [sq_nonneg (v-g),sq_nonneg (v+g)]

theorem oscillator_turn (s l p q : ℝ) (h : s^2+l^2=1) :
    (s*p+l*q)^2+(-l*p+s*q)^2=p^2+q^2 := by
  linear_combination (p^2+q^2)*h

theorem local_power (l a b c d e k : ℝ)
    (h1 : a=c) (h2 : b=l*c-k) :
    d*a+e*b+k*e=(d+l*e)*c := by
  linear_combination d*h1+e*h2

theorem equations (l s j k : ℝ) (h : s^2+l^2=1) :
    s*(s*j)+l*(l*j-k)=j-l*k ∧ -l*(s*j)+s*(l*j-k) = -s*k := by
  constructor
  · linear_combination j*h
  · ring

theorem static_minimum (g l s p q : ℝ) :
    g^2 ≤ g^2+(l*p+s*q)^2 := by nlinarith [sq_nonneg (l*p+s*q)]

theorem loading_price (a l e b : ℝ) (he : 0 ≤ e)
    (hl : 1 ≤ a*(1-l^2)) (hq : e*l^2=b) :
    a*b ≤ e*(a-1) := by
  rw [← hq]
  nlinarith [mul_le_mul_of_nonneg_left hl he]

theorem field_error (e a : ℝ) (ha : a ≤ 1001/1000)
    (he : e ≤ 6 * 46 * a / 10000) : e ≤ 28/1000 := by linarith

theorem receiver (g r v x : ℝ) (hg : 11/2 ≤ g) (hu : g ≤ 557/100)
    (hr : 24/25 ≤ r) (hs : r ≤ 26/25)
    (hv : 77/100 ≤ v) (hw : v ≤ 257/250)
    (h : r*x = g*v) : 4 < x ∧ x < 6 := by
  have a := mul_le_mul_of_nonneg_left hv (show 0 ≤ g by linarith)
  have b := mul_le_mul_of_nonneg_left hw (show 0 ≤ g by linarith)
  constructor <;> nlinarith

theorem noise (v a b : ℝ) (ha : a^2 ≤ 3/2)
    (hb : b^2 ≤ 1/12) (hv : 2*v ≤ a*b) : v ≤ 9/50 := by
  have h := mul_le_mul_of_nonneg_right ha (sq_nonneg b)
  nlinarith [show (a*b)^2 ≤ 1/8 by nlinarith]

theorem readout (d s k : ℝ) (hd : 249/250 ≤ d) (hs : 71/100 ≤ s)
    (hk : k = d*s) : 7/10 < k := by nlinarith

theorem reported (k x : ℝ) (h : 7/10 < k) (hx : k-1/20 ≤ x) :
    13/20 < x := by linarith

theorem threshold (y x : ℝ) (hy : y ≤ 1/20) (hx : 13/20 ≤ x) :
    y+3/10 ≤ 7/20 ∧ 7/20 ≤ x-3/10 := by
  constructor <;> linarith

end LocalSignal
