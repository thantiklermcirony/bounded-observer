import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Flow
noncomputable section

-- Two consecutive crossings in the first interval of overlap.
def hat (u : ℝ) := if u ≤ 1/2 then 2*u else if u ≤ 1 then 1 else
  if u ≤ 3/2 then 3-2*u else 0

theorem partition (u : ℝ) (a : 0 ≤ u) (b : u ≤ 1) :
    hat u + hat (u+1) = 1 := by
  unfold hat
  split_ifs <;> linarith

theorem same_moment (u z : ℝ) (a : 0 ≤ u) (b : u ≤ 1) :
    hat u*z + hat (u+1)*z = z := by
  rw [← add_mul, partition u a b, one_mul]

theorem drop_second (u : ℝ) (h : 1/2 ≤ u) : hat (u+1) = 0 := by
  unfold hat
  split_ifs <;> linarith

theorem slope_weight (j m d : ℝ) (hd : d ≠ 0) (hm : m ≠ 0) :
    j/d = (j/m)*(m/d) := by
  field_simp

theorem calibration (f gamma p q u v a b : ℝ) (hf : 0 < f)
    (h : p-q = gamma*f) (hu : |u-p| ≤ a) (hv : |v-q| ≤ b) :
    |(u-v)/f-gamma| ≤ (a+b)/f := by
  rw [abs_le] at *
  constructor
  · rw [le_sub_iff_add_le,le_div_iff₀ hf,add_mul,neg_mul,div_mul_cancel₀ _ hf.ne']
    linarith
  · rw [sub_le_iff_le_add,div_le_iff₀ hf,add_mul,div_mul_cancel₀ _ hf.ne']
    linarith

theorem conditional_mean (p q e c : ℝ) (h : 0 ≤ p) (hu : p ≤ e)
    (hc : |q| ≤ c) : |q - (1-p)*q| ≤ e*c := by
  have hn := (abs_nonneg q).trans hc
  rw [show q-(1-p)*q=p*q by ring, abs_mul, abs_of_nonneg h]
  exact mul_le_mul hu hc (abs_nonneg q) (h.trans hu)

theorem product_err (s z s' z' d r : ℝ) (hs : |s| ≤ 1) (hz : |z'| ≤ 1)
    (ht : |s'-s| ≤ d) (ha : |z'-z| ≤ r) :
    |s'*z'-s*z| ≤ d+r := by
  rw [show s'*z'-s*z = (s'-s)*z' + s*(z'-z) by ring]
  apply (abs_add_le _ _).trans
  rw [abs_mul, abs_mul]
  have h := mul_le_mul ht hz (abs_nonneg z') ((abs_nonneg _).trans ht)
  have k := mul_le_mul hs ha (abs_nonneg _) zero_le_one
  rw [mul_one] at h
  rw [one_mul] at k
  exact add_le_add h k

theorem unwrapped (x y d e q T : ℝ)
    (inc : |y-x| ≤ d) (hx : |e-x| ≤ q) (hy : |T-y| ≤ q) :
    |T-e| ≤ d+2*q := by
  rw [abs_le] at *
  constructor <;> linarith

theorem only_lift (a b r T : ℝ) (ha : |a| ≤ r) (hb : |b| ≤ r)
    (h : 2*r < T) (sep : a = b ∨ T ≤ |a-b|) : a = b := by
  rcases sep with h0|h0
  · exact h0
  exfalso
  rw [abs_le] at ha hb
  rw [le_abs] at h0
  rcases h0 with h0|h0 <;> linarith

theorem cross_window (a b t r e d : ℝ) (l : a ≤ t) (h : t ≤ b)
    (hl : r-e ≤ d) (hh : d ≤ r+e) (ha : d-a ≤ e) (hb : b-d ≤ e) :
    |r-t| ≤ 2*e := by
  rw [abs_le]
  constructor <;> linarith

theorem no_extra (a b c d T e : ℝ) (x : |a-c| ≤ e) (y : |b-d| ≤ e)
    (h : d-c+2*e < T) : b-a < T := by
  rw [abs_le] at x y
  linarith

end
end Flow

#print axioms Flow.partition
#print axioms Flow.same_moment
#print axioms Flow.drop_second
#print axioms Flow.slope_weight
#print axioms Flow.calibration
#print axioms Flow.conditional_mean
#print axioms Flow.product_err
#print axioms Flow.unwrapped
#print axioms Flow.only_lift
#print axioms Flow.cross_window
#print axioms Flow.no_extra