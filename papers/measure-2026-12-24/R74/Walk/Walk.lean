import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace Walk

theorem squareDiff (j m : ℝ) :
    (j-1)*(2*m-(j-1))-j*(2*m-j) = 2*j-(2*m+1) := by ring

theorem rootHeight (m : ℝ) : 2*(m*(3*m+1)/2)-(2*m+1)*m=m^2 := by ring

theorem ladderStep (a b k M : ℝ) (before : a=k*(M-k+1)) (move : b=a+M-2*k) :
    b=(k+1)*(M-k) := by rw [move,before];ring

theorem ladderPositive (k M : ℝ) (hk : 0 ≤ k) (h : k<M) : 0 < (k+1)*(M-k) :=
  mul_pos (by linarith) (by linarith)

theorem amplitudeRecursion (s t a b c k M : ℝ) (hs : s ≠ 0) (ht : t ≠ 0)
    (left : b*s=k*t*a) (right : c*t=(M-k)*s*a) :
    (k*t/s-(M-k)*s/t)*a = b-c := by
  field_simp
  linear_combination -t*left+s*right

theorem shiftBound (j m : ℝ) : j*(2*m-j) ≤ m^2 := by nlinarith [sq_nonneg (j-m)]

theorem sectorBudget (B u v : ℝ) (h1 : -B/4 ≤ u) (h2 : u ≤ B/4)
    (h3 : -B/4 ≤ v) (h4 : v ≤ B/4) :
    0 ≤ B/4+u ∧ 0 ≤ B/4-v ∧ B/4+u ≤ B/2 ∧ B/4-v ≤ B/2 := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem uniformRate (B g m : ℝ) (hg : 12*m*g=B) (u : ℝ)
    (h : u ≤ 3*(m*g)) : u ≤ B/4 := by linarith

theorem speedCost (m g T p : ℝ) (hg : g*T=p/2) :
    2*(m*g)^2*T^2=m^2*p^2/2 := by
  calc
    _ = 2*m^2*(g*T)^2 := by ring
    _ = _ := by rw [hg];ring

theorem timeFloor (m g T p B : ℝ) (hT : 0 ≤ T) (hp : 2*g*T=p)
    (rate : 12*m*g ≤ B) : 6*m*p ≤ B*T := by
  rw [←hp]
  nlinarith [mul_le_mul_of_nonneg_right rate hT]

theorem slackBound (x : ℝ) (hx : 0 ≤ x) (n : ℕ) :
    1-x^n ≤ n*(1-x) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,Nat.cast_succ]
    have h := mul_le_mul_of_nonneg_right ih hx
    have hn : 0 ≤ (n:ℝ) := Nat.cast_nonneg _
    nlinarith [mul_nonneg hn (sq_nonneg (1-x))]

theorem transferMargin (n : ℕ) (c s e : ℝ) (circle : c^2+s^2=1)
    (noise : s^2 ≤ e^2) : 1-(c^2)^n ≤ n*e^2 := by
  have h := slackBound (c^2) (sq_nonneg _) n
  have hn : 0 ≤ (n:ℝ) := Nat.cast_nonneg _
  exact le_trans h (mul_le_mul_of_nonneg_left (by linarith) hn)

theorem budgetProduct (g m T B : ℝ) (mpos : 0 < m)
    (norm : 12*m*g=B) (time : 0 < g*T) : 0 < B*T := by
  rw [←norm, mul_assoc]
  exact mul_pos (mul_pos (by norm_num) mpos) time

#print axioms squareDiff
#print axioms rootHeight
#print axioms ladderStep
#print axioms ladderPositive
#print axioms amplitudeRecursion
#print axioms shiftBound
#print axioms sectorBudget
#print axioms uniformRate
#print axioms speedCost
#print axioms timeFloor
#print axioms slackBound
#print axioms transferMargin
#print axioms budgetProduct
end Walk
