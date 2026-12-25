import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace Echo
noncomputable section

theorem twoTails (z z0 p b : ℝ) (hp : 0 < p) (hle : p ≤ 1)
    (small : 1-p ≤ b^2) (miss : |z-z0| ≤ b^2) (bound : |z| ≤ p) :
    |z/p-z0| ≤ 2*b^2 := by
  have h : |z/p-z| ≤ 1-p := by
    rw [show z/p-z=z*(1-p)/p by field_simp, abs_div, abs_mul,
        abs_of_nonneg (sub_nonneg.mpr hle),abs_of_pos hp]
    rw [div_le_iff₀ hp, mul_comm (1-p)]
    exact mul_le_mul_of_nonneg_right bound (sub_nonneg.mpr hle)
  rw [abs_le] at *
  constructor <;> linarith

theorem clockSquare (m a b c : ℝ)
    (h : 1-c ≤ m^2/2 + 2*m^2*a) (u : a ≤ b) :
    2-2*c ≤ m^2*(1+4*b) := by
  linarith [mul_le_mul_of_nonneg_left u (sq_nonneg m)]

theorem residual (e t err out : ℝ) (a : |e| ≤ err) (h : |t-e| ≤ out) :
    |t| ≤ err+out := by
  rw [abs_le] at *
  constructor <;> linarith

theorem timing (x z k y e : ℝ) (data : |y-k| ≤ e)
    (stop : |y-1/6| ≤ e) (slope : 9/5*|x-z| ≤ |k-1/6|) :
    |x-z| ≤ 10*e/9 := by
  have h : |k-1/6| ≤ 2*e := by
    rw [abs_le] at *
    constructor <;> linarith
  linarith

theorem narrow (x center w : ℝ) (hw : 0 < w) (inside : |x-center| ≤ w/8) :
    3/8 ≤ (x-(center-w/2))/w ∧ (x-(center-w/2))/w ≤ 5/8 := by
  rw [le_div_iff₀ hw,div_le_iff₀ hw]
  rw [abs_le] at inside
  constructor <;> linarith

theorem clip (z y a b : ℝ) (h : a ≤ z) (k : z ≤ b) :
    |min b (max a y)-z| ≤ |y-z| := by
  rcases le_total a y with l|l
  · rw [max_eq_right l]
    rcases le_total b y with r|r
    · rw [min_eq_left r, abs_of_nonneg (sub_nonneg.mpr k),
          abs_of_nonneg (sub_nonneg.mpr (k.trans r))]
      linarith
    · rw [min_eq_right r]
  · rw [max_eq_left l,min_eq_right (h.trans k),abs_of_nonpos (sub_nonpos.mpr h),
        abs_of_nonpos (sub_nonpos.mpr (l.trans h))]
    linarith

theorem update (x z w u v y k p : ℝ) (hw : 0 < w)
    (arg : x=z+w*u) (slope : |u-v|/2 ≤ |y-k|)
    (error : |y-k| ≤ 1/50) (bisect : |v-p| ≤ 1/32768) :
    |x-(z+w*p)| ≤ (w/3)/8 := by
  have step : |u-p| ≤ 1/24 := by
    have h : |u-v| ≤ 1/25 := by linarith
    rw [abs_le] at bisect h ⊢
    constructor <;> linarith
  rw [arg,show z+w*u-(z+w*p)=w*(u-p) by ring,abs_mul,abs_of_pos hw]
  linarith [mul_le_mul_of_nonneg_left step hw.le]

theorem finalWidth : ((1:ℝ)/2)/3^8/8 < 1/100000 := by
  norm_num

theorem ratioUpper (a b c x y z : ℝ) (hx : 0 < x) (hz : 0 < z)
    (ha : x ≤ a) (hc : z ≤ c) (hb : b ≤ y) (hn : 0 ≤ b) :
    b/a+b/c ≤ y/x+y/z := by
  exact add_le_add (div_le_div₀ (hn.trans hb) hb hx ha) (div_le_div₀ (hn.trans hb) hb hz hc)

end
end Echo

#print axioms Echo.twoTails
#print axioms Echo.clockSquare
#print axioms Echo.residual
#print axioms Echo.timing
#print axioms Echo.narrow
#print axioms Echo.clip
#print axioms Echo.update
#print axioms Echo.finalWidth
#print axioms Echo.ratioUpper
