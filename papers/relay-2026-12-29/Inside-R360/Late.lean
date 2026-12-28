import Mathlib

/-! Timing and the cost of binary records. These steps are scalar reductions.
s is the square of the leading Schmidt amplitude. L is the squared spectral
norm of the two by two block norm matrix. k is twice c t. -/
namespace Late360

theorem determinant {s L d k : ℝ} (half : 1/2 ≤ s) (hi : s ≤ L)
    (det : d^2 = L*(1-L)) (cost : k^2=4*s*(1-s)) (pk : 0 ≤ k) :
    2*d ≤ k := by
  have : L*(1-L) ≤ s*(1-s) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ L+s-1 by linarith)]
  nlinarith

theorem identity {a b z k : ℝ} (total : a^2+b^2+2*z^2=1) :
    (a^2-b^2)^2 - (1+k)*((a^2+b^2-2*z^2)-k)
    = (2*z^2+k)^2 - (2*a*b)^2 := by
  linear_combination (a^2+b^2-2*z^2-k)*total

theorem sharper {a b z k : ℝ} (total : a^2+b^2+2*z^2=1)
    (pa : 0 ≤ a) (pb : 0 ≤ b) (det : 2*(a*b-z^2) ≤ k) :
    (1+k)*((a^2+b^2-2*z^2)-k) ≤ (a^2-b^2)^2 := by
  have h : (2*a*b)^2 ≤ (2*z^2+k)^2 := by
    apply pow_le_pow_left₀ (by positivity) (by linarith)
  linarith [identity (k:=k) total]

theorem centered {a b z k : ℝ} (total : a^2+b^2+2*z^2=1)
    (pa : 0 ≤ a) (pb : 0 ≤ b) (det : 2*(a*b-z^2) ≤ k) (pk : 0 ≤ k) :
    a^2+b^2-2*z^2-(a^2-b^2)^2 ≤ k := by
  have p := sharper total pa pb det
  by_contra! bad
  have h : 0 < a^2+b^2-2*z^2-k := by nlinarith [sq_nonneg (a^2-b^2)]
  nlinarith [mul_nonneg pk h.le]

theorem rigid {s L d : ℝ} (half : 1/2 ≤ s) (hi : s ≤ L)
    (det : d^2 = L*(1-L)) (tight : d^2 = s*(1-s)) : L=s := by
  by_contra ne
  have u := lt_of_le_of_ne hi (Ne.symm ne)
  nlinarith [mul_pos (sub_pos.mpr u) (show 0 < L+s-1 by linarith)]

theorem gram_chsh {k a b x y : ℝ} (pk : 0 ≤ k)
    (xlim : x^2 ≤ k*a) (ylim : y^2 ≤ k*b) (parallelogram : a+b ≤ 4*k) :
    (x+y)^2 ≤ 8*k^2 := by
  nlinarith [sq_nonneg (x-y)]

theorem sign_table {k q : ℝ} (h : (2*q+2*q)^2 ≤ 8*k^2) :
    2*q^2 ≤ k^2 := by nlinarith

theorem angle_budget {L c t k a b z : ℝ}
    (half : 1/2 ≤ c^2) (hi : c^2 ≤ L) (mass : c^2+t^2=1)
    (product : k=2*c*t) (pc : 0 ≤ c) (pt : 0 ≤ t)
    (total : a^2+b^2+2*z^2=1) (pa : 0 ≤ a) (pb : 0 ≤ b)
    (det : (a*b-z^2)^2 = L*(1-L)) :
    a^2+b^2-2*z^2-(a^2-b^2)^2 ≤ k := by
  have pk : 0 ≤ k := by rw [product]; positivity
  have h : k^2 = 4*c^2*(1-c^2) := by
    rw [product,show 1-c^2=t^2 by linarith]
    ring
  exact centered total pa pb (determinant half hi det h pk) pk

theorem table_gap {a b c d : ℝ} (positive : 0 ≤ a*d-b*c)
    (mass : a^2+b^2+c^2+d^2=1) :
    2*(a^2*d^2-b^2*c^2) ≤ a*d-b*c := by
  have h : 2*(a*d+b*c) ≤ 1 := by nlinarith [sq_nonneg (a-d),sq_nonneg (b-c)]
  nlinarith [mul_le_mul_of_nonneg_right h positive]

theorem column {a c t r f : ℝ} (ha : 0 ≤ a) (upper : a ≤ 1)
    (hr : 0 ≤ r) (rt : r ≤ t) (tc : t ≤ c)
    (balance : a*(c^2-r^2) ≤ t^2-r^2)
    (loss : (1-a^2)*(c-r)^2 ≤ 1-f) :
    (c^2-t^2)*(c-r) ≤ (1-f)*(c+r) := by
  have q : a^2*(c^2-r^2) ≤ t^2-r^2 := by
    have h : a^2 ≤ a := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right h (show 0 ≤ c^2-r^2 by nlinarith)]
  have p : c^2-t^2 ≤ (1-a^2)*(c^2-r^2) := by linarith
  have g := mul_le_mul_of_nonneg_right p (show 0 ≤ c-r by linarith)
  have b := mul_le_mul_of_nonneg_right loss (show 0 ≤ c+r by linarith)
  linarith

end Late360

#print axioms Late360.determinant
#print axioms Late360.identity
#print axioms Late360.sharper
#print axioms Late360.centered
#print axioms Late360.rigid
#print axioms Late360.gram_chsh
#print axioms Late360.sign_table
#print axioms Late360.angle_budget
#print axioms Late360.table_gap
#print axioms Late360.column
