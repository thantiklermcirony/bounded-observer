import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace AngularRead

theorem two_ports (a b u f g x y : ℝ) (hx : x^2=a) (hy : y^2=1-a+b)
    (hf : f=1+u) :
    (g*x)^2*f + (g*y)^2 = g^2*(1+b+a*u) := by
  rw [mul_pow, mul_pow g y, hx, hy, hf]
  ring

theorem total_stiff (P e r a b g k u : ℝ)
    (hc : P^2=e^2*(r-g^2*k^2*(1+b+a*u))) :
    P^2+(e*g*k)^2*(1+b+a*u)=e^2*r := by
  rw [hc]
  ring

theorem impulse (l r x : ℝ) (h : l^2-r^2=x) (p : l+r ≠ 0) :
    l-r=x/(l+r) := by
  rw [eq_div_iff p, ← h]
  ring

theorem clock_floor (t a b r u : ℝ)
    (ht : 0 ≤ t) (ht' : t ≤ 1/16)
    (ha : 1/4 ≤ a) (ha' : a ≤ 3/4) (hb : -1/8 ≤ b) (hb' : b ≤ 1/8)
    (hr : 999/1000 ≤ r) (hr' : r ≤ 1001/1000)
    (hu : -1/100 ≤ u) (hu' : u ≤ 1/100) :
    927/1000 ≤ r-t*(1+b+a*u) ∧ r-t*(1+b+a*u) ≤ 1001/1000 := by
  have ap : 0 ≤ a := by linarith
  have h1 : 0 ≤ 1+b+a*u := by nlinarith
  have h2 : 1+b+a*u ≤ 11325/10000 := by nlinarith
  constructor
  · nlinarith
  · nlinarith

theorem even_pair (l r c h w wl wr : ℝ)
    (hw : 0 ≤ w) (hs : w ≤ 104/100)
    (hu : |l+r-2*c| ≤ 3*h^2)
    (hl : |(wl-w)*(l-c)| ≤ h^2/100)
    (hr : |(wr-w)*(r-c)| ≤ h^2/100) :
    |wl*(l-c)+wr*(r-c)| ≤ 4*h^2 := by
  have hi := mul_le_mul_of_nonneg_left hu hw
  have hj : w*|l+r-2*c| ≤ 312/100*h^2 := by nlinarith [sq_nonneg h]
  rw [abs_le] at hl hr ⊢
  have hn := mul_le_mul_of_nonneg_left (neg_le_abs (l+r-2*c)) hw
  have hp := mul_le_mul_of_nonneg_left (le_abs_self (l+r-2*c)) hw
  constructor <;> nlinarith [sq_nonneg h]

theorem ratio (x y u t : ℝ) (ht : 0 ≤ t)
    (hy : 1/2 ≤ y) (h : |x-u*y| ≤ t/64) :
    |x/y-u| ≤ t/32 := by
  have pos : 0 < y := by linarith
  rw [div_sub' pos.ne', mul_comm y u, abs_div, abs_of_pos pos, div_le_iff₀ pos]
  nlinarith

theorem record_budget (t δ : ℝ) (ht : 0 ≤ t) (hδ : δ ≤ t/65536) :
    2*t/128^2 + 65/10*δ ≤ 23/100000*t := by
  linarith

theorem joint_error :
    (9:ℝ)*((64*(23/100000))^2+((7/1000)/(49/100))^2) < 4/1000 := by
  norm_num

theorem response_lost (error distance e h : ℝ)
    (hp : 0 < h) (hd : distance ≤ e^4/h)
    (hm : 1-2*error ≤ distance) :
    h*(1-2*error) ≤ e^4 := by
  have hf := (le_div_iff₀ hp).mp (hm.trans hd)
  rwa [mul_comm]

end AngularRead

#print axioms AngularRead.two_ports
#print axioms AngularRead.total_stiff
#print axioms AngularRead.impulse
#print axioms AngularRead.clock_floor
#print axioms AngularRead.even_pair
#print axioms AngularRead.ratio
#print axioms AngularRead.record_budget
#print axioms AngularRead.joint_error
#print axioms AngularRead.response_lost
