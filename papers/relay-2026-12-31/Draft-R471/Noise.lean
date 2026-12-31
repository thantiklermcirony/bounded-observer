import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! h is twice the quadratic coefficient of the even part of a return matrix. -/
noncomputable section
namespace Noise471
section Algebra
variable {A : Type*} [Ring A]

def h (C W X : A) := 2*X^2 - (C*W+W*C)
def pair (X Y : A) := X*Y + Y*X

theorem quarter_even (C W B : A) :
    4*((C-W)^2+B^2) - 3*C^2 - (C-2*W)^2 = 2*h C W B := by
  unfold h
  noncomm_ring

theorem reversed (C W B : A) :
    h C W B + h (C-2*W) (-W) (-B) = 4*(B^2-W^2) := by
  unfold h
  noncomm_ring

theorem overlap (P Q : A) :
    4*((P-Q)^2-(P+Q)^2) = -8*pair P Q := by
  unfold pair
  noncomm_ring

theorem curvature_sum (C P Q : A) :
    h C (P+Q) (P-Q) + h (C-2*(P+Q)) (-(P+Q)) (-(P-Q)) =
      -8*pair P Q := by
  rw [reversed,overlap]

theorem cross_term (C W V X Y : A) :
    h C (W+V) (X+Y) - h C W X - h C V Y = 2*pair X Y := by
  unfold h pair
  noncomm_ring

theorem extract_mixed (C W V X Y : A)
    (two : ∀ z : A, 2*z=0 → z=0)
    (hx : h C W X=0) (hy : h C V Y=0)
    (hs : h C (W+V) (X+Y)=0) :
    X*Y = -(Y*X) := by
  have q := cross_term C W V X Y
  rw [hs,hx,hy,sub_zero,sub_zero] at q
  exact eq_neg_of_add_eq_zero_left (two _ q.symm)

theorem commute_pair_square (X Y : A) (hyp : X*Y = -(Y*X)) :
    X^2*Y=Y*X^2 := by
  rw [pow_two, mul_assoc, hyp, mul_neg, ← mul_assoc, hyp, neg_mul, neg_neg, mul_assoc]

theorem disjoint_rails (P Q : A) (a : P*Q=0) (b : Q*P=0) :
    (P-Q)^2=(P+Q)^2 := by
  calc
    _ = (P+Q)^2 - 2*(P*Q+Q*P) := by noncomm_ring
    _ = _ := by rw [a,b,add_zero,mul_zero,sub_zero]

theorem quantizing (C W X : A) (two : ∀ z : A, 2*z=0 → z=0)
    (a : h C W X=0) (b : X^2=W^2) (c : W*C=C*W) :
    W*(W-C)=0 := by
  apply two
  calc
    _ = (2*W^2 - (C*W+W*C)) + (C*W-W*C) := by noncomm_ring
    _ = h C W X := by unfold h; rw [b,c,sub_self,add_zero]
    _ = _ := a

theorem signed_mean (C X Y Z : A) (total : 2*(X+Y+Z)=C+1) :
    2*C - ((C-2*X)+(C-2*Y)+(C-2*Z)) = 1 := by
  calc
    _ = 2*(X+Y+Z)-C := by noncomm_ring
    _ = _ := by rw [total]; noncomm_ring

theorem variance_three (C X Y Z S : A)
    (total : 2*C-(X+Y+Z)=5*S) :
    2*(C-S)^2+(X+S)^2+(Y+S)^2+(Z+S)^2 =
      2*C^2+X^2+Y^2+Z^2-5*S^2 := by
  calc
    _ = 2*C^2+X^2+Y^2+Z^2+5*S^2 -
        (2*C-(X+Y+Z))*S - S*(2*C-(X+Y+Z)) := by noncomm_ring
    _ = _ := by rw [total]; noncomm_ring

theorem ternary_square (L D M : A) :
    2*(L-D)^2+(L+D+M)^2+(L+D-M)^2 =
      4*L^2+4*D^2+2*M^2 := by noncomm_ring

theorem sign_readout (F G : A) :
    (2*F-1)-(2*G-1) = 2*(F-G) := by noncomm_ring
end Algebra

theorem weight (m c : ℝ) (balance : 2*m*c=c+1) :
    c = 1/(2*m-1) := by
  have a : c*(2*m-1)=1 := by linarith
  have h : 2*m-1 ≠ 0 := by intro e; rw [e,mul_zero] at a; linarith
  exact (eq_div_iff h).mpr a

theorem mixed_bound (u v : ℝ) :
    (u+v)^2 ≤ 2*(u^2+v^2) := by nlinarith [sq_nonneg (u-v)]

theorem rank_below (x : ℝ) (hx : 0 ≤ x) (h : x ≤ 1/2) :
    x ≤ 2*(x-x^2) := by nlinarith

theorem rank_above (x : ℝ) (hx : x ≤ 1) (h : 1/2 ≤ x) :
    1-x ≤ 2*(x-x^2) := by nlinarith

theorem count_price (n d r e : ℝ) (h : |r-d| ≤ e*d)
    (mul : n ≤ r) : n ≤ (1+e)*d := by
  linarith [(abs_le.mp h).2]

theorem affine_order (n m : ℝ) (h : 1 ≤ n) (q : n ≤ m) :
    1/(2*m-1)^2 ≤ 1/(2*n-1)^2 := by
  apply one_div_le_one_div_of_le
  · exact sq_pos_of_pos (by linarith)
  · nlinarith [mul_nonneg (sub_nonneg.mpr q) (show 0 ≤ m+n-1 by linarith)]

theorem fair_bound (n s t : ℝ) (nonnegative : t ≤ s^2) :
    n-1+4/5*(n-1)^2+5*(s-(4*n+1)/5)^2 ≤
      4*(n-s)^2+n-2*s+2*s^2-t := by
  nlinarith

theorem sum_limit (x y z : ℝ) (a : 0 ≤ x) (b : 0 ≤ y) (c : 0 ≤ z) :
    x^2+y^2+z^2 ≤ (x+y+z)^2 := by
  nlinarith [mul_nonneg a b, mul_nonneg a c, mul_nonneg b c]

theorem competitor_high (s t : ℝ) (u : t ≤ 2+(s-2)^2) :
    44/5 ≤ 4*(3-s)^2+3-2*s+2*s^2-t := by
  nlinarith [sq_nonneg (s-11/5)]

theorem fair_coin (x y a b : ℝ) :
    (a*x+b*y)^2 ≤ (a^2+b^2)*(x^2+y^2) := by
  nlinarith [sq_nonneg (a*y-b*x)]

theorem normalized_floor (a b y z : ℝ) (bound : a^2+b^2 ≤ 1664/30)
    (lower : (26/5)/625 ≤ (a*z+b*y)^2) :
    3/40000 ≤ (z^2+y^2)/2 := by
  have h := mul_le_mul_of_nonneg_right bound (add_nonneg (sq_nonneg z) (sq_nonneg y))
  linarith [fair_coin z y a b]


theorem sharp_three (x y z : ℝ) (a : x ≤ 1) (b : y ≤ 1) (c : z ≤ 1) :
    44/5 ≤ 4*(3-(x+y+z))^2 + (1-x)^2+(1-y)^2+(1-z)^2 +
      4*(x*y+x*z+y*z) := by
  have u : x^2+y^2+z^2 ≤ 2+((x+y+z)-2)^2 := by
    nlinarith [sum_limit (1-x) (1-y) (1-z)
      (sub_nonneg.mpr a) (sub_nonneg.mpr b) (sub_nonneg.mpr c)]
  nlinarith [competitor_high (x+y+z) (x^2+y^2+z^2) u]

theorem sharp_attained :
    (4:ℝ)*(3-(1+1+1/5))^2 + (1-1)^2+(1-1)^2+(1-1/5)^2 +
      4*(1*1+1*(1/5)+1*(1/5)) = 44/5 := by norm_num

theorem numeric_weight (r b : ℝ) (hr : r^2 = 3/2)
    (hb : b^2 = 5*(3*(1+1/5)^2 + (r+1/10)^2)) :
    (5:ℝ)^2 + b^2 ≤ 1664/30 := by
  have t : r ≤ 49/40 := by nlinarith
  nlinarith

theorem discrepancy_three (x y : ℝ) :
    (x+y/5)^2+(x/10+y)^2 ≤ 16/15*(x^2+3*y^2) := by
  nlinarith [sq_nonneg (x-6*y),sq_nonneg x,sq_nonneg y]

theorem improved_coin (u v h : ℝ) (error : h^2 ≤ 16/3*v^2) :
    (5*u+h)^2 ≤ 107/2*((2*u^2+v^2)/3) := by
  nlinarith [sq_nonneg (32*u-15*h)]

theorem improved_floor (u v h : ℝ) (error : h^2 ≤ 16/3*v^2)
    (lower : (26/5)/625 ≤ (5*u+h)^2) :
    155/1000000 ≤ (2*u^2+v^2)/3 := by
  linarith [improved_coin u v h error]
end Noise471

#print axioms Noise471.quarter_even
#print axioms Noise471.reversed
#print axioms Noise471.overlap
#print axioms Noise471.curvature_sum
#print axioms Noise471.cross_term
#print axioms Noise471.extract_mixed
#print axioms Noise471.commute_pair_square
#print axioms Noise471.disjoint_rails
#print axioms Noise471.quantizing
#print axioms Noise471.signed_mean
#print axioms Noise471.variance_three
#print axioms Noise471.ternary_square
#print axioms Noise471.sign_readout
#print axioms Noise471.weight
#print axioms Noise471.mixed_bound
#print axioms Noise471.rank_below
#print axioms Noise471.rank_above
#print axioms Noise471.count_price
#print axioms Noise471.affine_order
#print axioms Noise471.fair_bound
#print axioms Noise471.sum_limit
#print axioms Noise471.competitor_high
#print axioms Noise471.fair_coin
#print axioms Noise471.normalized_floor
#print axioms Noise471.sharp_three
#print axioms Noise471.sharp_attained
#print axioms Noise471.numeric_weight
#print axioms Noise471.discrepancy_three
#print axioms Noise471.improved_coin
#print axioms Noise471.improved_floor
