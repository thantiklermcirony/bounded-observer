import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/- R121. Scalar consequences of the norm and angular bounds.
   The Hilbert-space estimates and dynamics are written hypotheses. -/
namespace Lasting

theorem moving_center (h d e m : ℝ) :
    (h^2+2*d*m+d^2)-(h^2+2*d*e+d^2) = 2*d*(m-e) := by ring

theorem root_remainder (x d a m : ℝ)
    (h : x^2=d^2+2*d*m+a) : (x+d)*(x-d-m)=a-m*(x-d) := by
  linear_combination h

theorem speed_width (p q s t : ℝ) (pos : 0 < p) (ord : p ≤ q)
    (hp : p^2=s) (hq : q^2=t) :
    2*p*(q-p) ≤ t-s := by
  have w : 0 ≤ p * (q-p) := mul_nonneg pos.le (sub_nonneg.mpr ord)
  nlinarith [sq_nonneg (q-p)]

theorem late_open (s : ℝ) (h : 250 ≤ s) :
    (10+s*285/2000000)^2 ≤ (6/1000)*(s-111)^2 := by
  nlinarith only [h,sq_nonneg (s-250)]

theorem closed (e p : ℝ) (he : e ≤ 1002) (hp : 200000*p ≤ e) :
    p ≤ 6/1000 := by linarith

theorem survive (e f : ℝ) (he : e ≤ 105/10000) (hf : f ≤ 1/100000) :
    e+f ≤ 11/1000 := by linarith

theorem clean (edge miss over dist : ℝ)
    (he : edge ≤ 66/10000) (hm : miss ≤ 6/1000)
    (ho : over ≤ 6/1000) (hd : dist ≤ 11/1000) :
    edge+miss+over+dist ≤ 3/100 := by linarith

theorem on_side (flag side pi : ℝ) (h : flag ≤ 15/1000)
    (hpi : 0 < pi) (hu : pi ≤ 22/7)
    (hs : (side - 1/2)*pi = 1-2*flag) : 808/1000 ≤ side := by
  by_contra bad
  have z := mul_pos (show 0 < 808/1000-side by linarith) hpi
  nlinarith only [hs,z,h,hu]

theorem off_side (flag side pi : ℝ) (h : 765/1000 ≤ flag)
    (hpi : 0 < pi) (hu : pi ≤ 22/7)
    (hs : (side - 1/2)*pi = 1-2*flag) : side ≤ 332/1000 := by
  by_contra bad
  have z := mul_pos (show 0 < side-332/1000 by linarith) hpi
  nlinarith only [hs,z,h,hu]

theorem stable_separation (smallFlag largeFlag a b πv yes no er dr clip miss over : ℝ)
    (hf : smallFlag ≤ 15/1000) (hs : 765/1000 ≤ largeFlag)
    (p : 0 < πv) (q : πv ≤ 22/7)
    (u : (a-1/2)*πv=1-2*smallFlag) (v : (b-1/2)*πv=1-2*largeFlag)
    (e : er ≤ 105/10000) (d : dr ≤ 1/100000) (c : clip ≤ 33/10000)
    (m : miss ≤ 6/1000) (o : over ≤ 6/1000)
    (lo : a-clip-miss-over-(er+dr) ≤ yes)
    (hi : no ≤ b+clip+over+(er+dr)) :
    77/100 ≤ yes ∧ no ≤ 36/100 ∧ 41/100 ≤ yes-no := by
  have s := survive er dr e d
  have w := on_side smallFlag a πv hf p q u
  have t := off_side largeFlag b πv hs p q v
  constructor
  · linarith
  · constructor <;> linarith

#print axioms moving_center
#print axioms root_remainder
#print axioms speed_width
#print axioms late_open
#print axioms closed
#print axioms survive
#print axioms clean
#print axioms on_side
#print axioms off_side
#print axioms stable_separation
end Lasting
