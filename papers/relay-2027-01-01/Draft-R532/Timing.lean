import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside532.Timing

theorem missing (d h r q : ℝ) (dmax : d ≤ 1/2) (mass : r ≤ 1)
    (cost : (1-r)/2+d*(r-h) ≤ q) : d*(1-h) ≤ q := by
  nlinarith

theorem readers (d h g q : ℝ) (pos : 0 ≤ d)
    (word : d*(1-h) ≤ q) (joint : h^2 ≤ g) :
    d*(1-g) ≤ 2*q := by
  have hb : 1-g ≤ 2*(1-h) := by nlinarith [sq_nonneg (1-h)]
  nlinarith [mul_le_mul_of_nonneg_left hb pos]

theorem verifier (d e g : ℝ) (code : 2*d*(1-g) ≤ 1-(1-2*e)^2) :
    d*(1-g) ≤ 2*e := by nlinarith [sq_nonneg e]

theorem subcost (d r e f : ℝ) (mass : 0 < r)
    (pgm : 2*d*f*r ≤ r^2-(r-2*e)^2) :
    d*f ≤ 2*e := by
  apply le_of_mul_le_mul_left _ mass
  nlinarith [sq_nonneg e]

theorem four (d q r f e g p : ℝ) (pos : 0 ≤ d)
    (first : d*(1-r) ≤ 2*q) (second : d*f ≤ 2*e)
    (survive : r-f ≤ g) (paid : q+e ≤ p) :
    d*(1-g) ≤ 2*p := by
  nlinarith [mul_le_mul_of_nonneg_left survive pos]

theorem trial (g p : ℝ) (risk : (11/32)*(1-g) ≤ 2*p)
    (loss : p ≤ 4/1000) : 1343/1375 ≤ g := by linarith

theorem budget (D N w g d : ℝ) (np : 0 < N) (dist : 0 ≤ d)
    (cap : N*g ≤ D) (pgm : 2*d*(1-g) ≤ 1-w^2) :
    N*w^2 ≤ N-2*d*(N-D) := by
  nlinarith [mul_le_mul_of_nonneg_left pgm np.le,
    mul_le_mul_of_nonneg_left cap dist]

theorem small (e : ℝ) (bound : 65536*(1-2*e)^2 ≤
     65536-2*(11/32)*(65536-18)) : 11/50 < e := by
  by_contra! h
  nlinarith [sq_nonneg (11/50-e)]

theorem mixture (a d g q p : ℝ) (pos : 0 ≤ a)
    (cost : d*(1-g) ≤ 2*q) (part : a*q ≤ p) :
    a*d*(1-g) ≤ 2*p := by
  nlinarith [mul_le_mul_of_nonneg_left cost pos]

theorem shadow (A B t u v : ℝ) (t0 : 0 ≤ t) (t1 : t ≤ 1)
    (u0 : 0 ≤ u) (v0 : 0 ≤ v) (v2 : v^2 ≤ 1-t^2)
    (u2 : u^2 = A) (decomp : B ≤ (t*u+v)^2) :
    B ≤ 2*A+2*(1-t^2) := by
  have tu : t*u ≤ u := mul_le_of_le_one_left u0 t1
  have h : (t*u+v)^2 ≤ (u+v)^2 := by
    apply pow_le_pow_left₀ (by positivity) (by linarith)
  nlinarith [sq_nonneg (u-v)]

theorem branchCoin (d p a g b loss : ℝ)
    (shadowCost : b ≤ 2*p+4*a) (recovery : d*(1-g) ≤ 2*b)
    (coin : 3*loss = p+2*a) : d*(1-g) ≤ 12*loss := by linarith

theorem risk (loss g : ℝ) (cost : (11/32)*(1-g) ≤ 12*loss)
    (bad : g ≤ 19/20) : 11/7680 ≤ loss := by linarith

end Inside532.Timing

#print axioms Inside532.Timing.missing
#print axioms Inside532.Timing.readers
#print axioms Inside532.Timing.verifier
#print axioms Inside532.Timing.subcost
#print axioms Inside532.Timing.four
#print axioms Inside532.Timing.trial
#print axioms Inside532.Timing.budget
#print axioms Inside532.Timing.small
#print axioms Inside532.Timing.mixture
#print axioms Inside532.Timing.shadow
#print axioms Inside532.Timing.branchCoin
#print axioms Inside532.Timing.risk
