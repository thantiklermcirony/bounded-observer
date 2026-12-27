import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped RealInnerProductSpace
namespace Record301
noncomputable section
set_option maxHeartbeats 1200000

theorem four_too_small : 4*(63/253:ℝ) < 1 := by norm_num

theorem room_gap (a b c d : ℝ)
    (ha : a ≤ 63/253) (hb : b ≤ 63/253) (hc : c ≤ 63/253) (hd : d ≤ 63/253) :
    a+b+c+d ≤ 1-1/253 := by linarith

theorem counts (l a b c s : ℝ) (ha : a ≤ 2*l)
    (hb : 252-l ≤ 120-b+100-s) (hc : 252-l ≤ 120-c+100-s)
    (hs : 0≤s) : a+b+c+s ≤ 4*l-64 := by linarith

theorem high_excess (l low : ℝ) (h : low ≤ 4*l-64)
    (hp : low ≤ 3*l) :
    4 ≤ 760-low-3*(252-l) ∧ (252-l)-184 ≤ 760-low-3*(252-l) := by
  constructor <;> linarith

theorem district (d y z : ℝ) (hd : 0 < d) (hy : 4 ≤ y) (hl : d-184 ≤ y)
    (h : y^2 ≤ d*z) : 16/188 ≤ z := by
  have h1 : 16*d ≤ 188*y^2 := by
    nlinarith [sq_nonneg (y-4)]
  apply le_of_mul_le_mul_left _ hd
  linarith

theorem square_floor (a b : ℝ) : 2*a*b ≤ a^2+b^2 := by
  nlinarith [sq_nonneg (a-b)]

theorem constant_shift (z : ℝ) (h : 16/188 ≤ z) :
    16/188-16/252 ≤ z-16/252 := by linarith

def extra (t x y u v w : ℝ) : ℝ :=
    x^2+(58-t)*x+y^2+(58-t)*y+u^2+(43-t)*u+v^2+(43-t)*v+w^2+(78-t)*w

def upper (t a b c d e f g : ℝ) : ℝ :=
    a*(42-t+a)+b*(42-t+b)+c*(100-t+c)+d*(100-t+d)+
    e*(143-t+e)+f*(143-t+f)+g*(178-t+g)-t*(188-t)
def lower (t a b c d e f g : ℝ) : ℝ :=
    (146-a)*(t-a)+(146-b)*(t-b)+(88-c)*(t-c)+(88-d)*(t-d)+
    (45-e)*(t-e)+(45-f)*(t-f)+(10-g)*(t-g)-t*(188-t)

theorem expand_upper (t a b c d e f g : ℝ) :
    upper t a b c d e f g = t^2/2-4*t+100*(a+b+c+d+e+f+g-3*t)+
      (c-t/2)^2+(d-t/2)^2+extra t (t-a) (t-b) e f g := by
  unfold upper extra
  ring

theorem expand_lower (t a b c d e f g : ℝ) :
    lower t a b c d e f g = t^2/2-88*(a+b+c+d+e+f+g-3*t)+
      (c-t/2)^2+(d-t/2)^2+extra t (t-a) (t-b) e f g := by
  unfold lower extra
  ring

theorem extra_bound {t a b e f g : ℝ} (ht : t ≤ 94)
    (ha : a ≤ t) (hb : b ≤ t) (he : 0 ≤ e) (hf : 0 ≤ f) (hg : 0 ≤ g) :
    -(t^2/4) ≤ extra t (t-a) (t-b) e f g := by
  have h1 (x : ℝ) (hx : 0 ≤ x) : -(t^2/25) ≤ x^2+(58-t)*x := by
    nlinarith [sq_nonneg (x-t/5),mul_nonneg hx (show 0 ≤ 58-3*t/5 by linarith)]
  have h2 (x : ℝ) (hx : 0 ≤ x) : -(121*t^2/1600) ≤ x^2+(43-t)*x := by
    nlinarith [sq_nonneg (x-11*t/40),mul_nonneg hx (show 0 ≤ 43-9*t/20 by linarith)]
  have h3 : -(t^2/100) ≤ g^2+(78-t)*g := by
    nlinarith [sq_nonneg (g-t/10),mul_nonneg hg (show 0 ≤ 78-4*t/5 by linarith)]
  unfold extra
  linarith [h1 (t-a) (sub_nonneg.mpr ha),h1 (t-b) (sub_nonneg.mpr hb),
    h2 _ he,h2 _ hf,sq_nonneg t]

theorem top_excludes {t a b c d e f g : ℝ} (ht : t ≤ 94)
    (ha : a ≤ t) (hb : b ≤ t) (he : 0 ≤ e) (hf : 0 ≤ f) (hg : 0 ≤ g)
    (hn : 3*t+1 ≤ a+b+c+d+e+f+g) : 0 < upper t a b c d e f g := by
  rw [expand_upper]
  linarith [extra_bound ht ha hb he hf hg,sq_nonneg (c-t/2),
    sq_nonneg (d-t/2),sq_nonneg (t-8)]

theorem low_excludes {t a b c d e f g : ℝ} (ht : t ≤ 94) (ht0 : 0 < t)
    (ha : a ≤ t) (hb : b ≤ t) (he : 0 ≤ e) (hf : 0 ≤ f) (hg : 0 ≤ g)
    (hn : a+b+c+d+e+f+g-3*t ≤ 0 ∨ (47 < t ∧ a+b+c+d+e+f+g-3*t ≤ 1)) :
    0 < lower t a b c d e f g := by
  rw [expand_lower]
  have h := extra_bound ht ha hb he hf hg
  have hc := sq_nonneg (c-t/2)
  have hd := sq_nonneg (d-t/2)
  rcases hn with hn | ⟨hh,hn⟩
  · linarith [sq_pos_of_pos ht0]
  · nlinarith

theorem rank_high (t m : ℤ) (ht : 0<t) (hm : 188*m>568*t) : 3*t+1 ≤ m := by omega

theorem rank_low (t m : ℤ) (ht : t≤94) (hm : 188*m<568*t) :
    m-3*t≤0 ∨ (47<t ∧ m-3*t≤1) := by omega

theorem candidate :
    (64:ℝ)*3+188*(3+1/47)=760 ∧
    64*(1/63:ℝ)^2+188*(1/47-1/63:ℝ)^2=16/188-16/252 ∧
    1-(63/253:ℝ)*(3+1/47)>0 := by norm_num

theorem relative_variance :
    (16/188-16/252:ℝ)/(252*253)=64/(47*63*252*253) := by norm_num

theorem haar_reduction (d r x v : ℝ) (hd : 0 < d) (hr : 0 < r)
    (hx : 0 < x) (h : v*r≥x^2) :
    (d/r-1)/(d+1) ≤ (d*v/x^2-1)/(d+1) := by
  apply div_le_div_of_nonneg_right _ (by positivity)
  rw [sub_le_sub_iff_right]
  rw [div_le_div_iff₀ hr (by positivity : 0 < x^2)]
  nlinarith [mul_nonneg hd.le (sub_nonneg.mpr h)]

end

#print axioms four_too_small
#print axioms room_gap
#print axioms counts
#print axioms high_excess
#print axioms district
#print axioms square_floor
#print axioms constant_shift
#print axioms expand_upper
#print axioms expand_lower
#print axioms extra_bound
#print axioms top_excludes
#print axioms low_excludes
#print axioms rank_high
#print axioms rank_low
#print axioms candidate
#print axioms relative_variance
#print axioms haar_reduction
end Record301
