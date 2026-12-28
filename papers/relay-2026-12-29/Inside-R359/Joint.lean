import Mathlib

/-! Observable covariance after the two-reader operator reduction. -/
namespace Joint359

theorem norm_cost {a b c w x N : ℝ} (hN : 0 ≤ N)
    (sq : 3*N^2 = a^2+b^2+c^2) (ab : 3 ≤ a*b+b*c+c*a)
    (positive : 0 ≤ a+b+c) (gap : (4/5)*(a+b+c-3) ≤ 2*(x-w))
    (hw : w ≤ x) : N ≤ 1+(5/2)*(x-w) := by
  have p : a+b+c ≤ 3+(5/2)*(x-w) := by linarith
  have z := pow_le_pow_left₀ positive p 2
  have t : N^2 ≤ (1+(5/2)*(x-w))^2 := by nlinarith [sq_nonneg (x-w)]
  nlinarith

theorem joint {x y h n s t K E : ℝ}
    (hi : x ≤ s) (hj : y ≤ t)
    (ratio : 9*h ≤ K*n) (mass : h = n+s+t-1)
    (operator : n ≤ 1-x-y+E) (pos : 9 ≤ K) :
    9*(x+y-1)-(K-9)*(1-x)*(1-y) ≤ (K-9)*(E-x*y) := by
  have a := mul_le_mul_of_nonneg_left operator (sub_nonneg.mpr pos)
  linarith

theorem envelope {w A B : ℝ} (whi : w ≤ 3/4)
    (pa : 0 ≤ A) (bdef : B = A*(2*w-1)-(1-w)^2) :
    2*B+1/8 ≤ A := by
  nlinarith

theorem stable {w A B u v : ℝ} (wlo : 7/10 ≤ w) (whi : w ≤ 3/4)
    (pu : 0 ≤ u) (pv : 0 ≤ v) (hu : w+u ≤ 1) (hv : w+v ≤ 1)
    (cap : B ≤ 1/8) (floor : 2*B+1/8 ≤ A)
    (bdef : B = A*(2*w-1)-(1-w)^2) :
    B*(1+(5/2)*u)*(1+(5/2)*v) ≤ A*((w+u)+(w+v)-1)-(1-(w+u))*(1-(w+v)) := by
  have a : 2*(u*v) ≤ (3/10)*(u+v) := by nlinarith
  have b : (5/2)*B + 5/16 ≤ A+1-w := by linarith
  have c := mul_le_mul_of_nonneg_right b (add_nonneg pu pv)
  have d := mul_le_mul_of_nonneg_right cap (mul_nonneg pu pv)
  linarith

theorem exact_value {K A : ℝ} (pk : 9 < K) (defA : A*(K-9)=9) :
    (A/2-1/16)/27 = (81-K)/(432*(K-9)) := by
  have nz : K-9 ≠ 0 := by linarith
  field_simp
  linarith

theorem cap {w A B : ℝ} (wlo : 7/10 ≤ w) (whi : w ≤ 3/4)
    (pa : A ≤ 3/8) (bdef : B = A*(2*w-1)-(1-w)^2) :
    B ≤ 1/8 := by
  nlinarith

theorem infer {a b n m u v r : ℝ}
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hm : 0 ≤ m)
    (cn : n ≤ 1+(5/2)*u) (cm : m ≤ 1+(5/2)*v)
    (test : a*(1+(5/2)*u)*(1+(5/2)*v) ≤ b)
    (score : b ≤ 27*r*n*m) (hr : 0 ≤ r) : a ≤ 27*r := by
  have step := mul_le_mul cn cm hm (by linarith)
  have tmp := mul_le_mul_of_nonneg_left step (show 0 ≤ 27*r by positivity)
  by_contra! bad
  have both := mul_lt_mul_of_pos_right bad (show 0 < (1+(5/2)*u)*(1+(5/2)*v) by positivity)
  linarith

theorem corner_sign {u t : ℝ} (ht : t^2 = 3) (pos : 0 ≤ t)
    (lower : -(3/8)*t ≤ u-7/8) : 0 < u := by
  have : t < 2 := by nlinarith
  linarith

theorem supply {w K h : ℝ} (lo : 7/10 ≤ w) (hi : w ≤ 3/4)
    (k : 33 ≤ K) (tight : K*(1-2*w+h) = 9*h) :
    3*(1-2*w+h)/9 ≤ w-h ∧ (w-h)/3 ≤ h := by
  have pos : 0 < h := by
    by_contra! hn
    nlinarith [mul_nonneg (sub_nonneg.mpr k) (show 0 ≤ 2*w-1-h by linarith)]
  have z : 0 ≤ 1-2*w+h := by
    by_contra! hn
    nlinarith
  have a : h ≤ (11/8)*(2*w-1) := by
    nlinarith
  constructor <;> linarith

end Joint359

#print axioms Joint359.norm_cost
#print axioms Joint359.joint
#print axioms Joint359.envelope
#print axioms Joint359.stable
#print axioms Joint359.exact_value
#print axioms Joint359.cap
#print axioms Joint359.infer
#print axioms Joint359.corner_sign
#print axioms Joint359.supply
