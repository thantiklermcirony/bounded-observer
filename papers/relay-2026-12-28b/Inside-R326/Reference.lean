import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace Reference326
noncomputable section

theorem single_overlap (x : ℝ) :
    9*((1+2*x)/3)-3-3+2 = 6*x-1 := by ring

theorem repeated_term (L U n d : ℝ)
    (hn : n ≠ 0) (h : n^2*L = n*d + n*(n-1)*U) :
    n*L - (n-1)*U = d := by
  apply mul_left_cancel₀ hn
  linarith

theorem batch_term (L U n b w : ℝ)
    (hn : n ≠ 0) (h : n^2*L = n*b*w + n*(n-b)*U) :
    n*L - (n-b)*U = b*w := by
  apply mul_left_cancel₀ hn
  linarith

theorem joint_pair (x y : ℤ) :
    (6*x-1)*(6*y-1)+(6*x-1)+(6*y-1)+1=36*(x*y) := by ring

theorem grow (w v a b : ℤ) :
    (w+6*a)*(v+6*b)=w*v+6*(w*b+v*a+6*a*b) := by ring

theorem ordered_twice (a b d : ℤ) :
    (a+6*b)+(a+6*b)+d = 2*a+d+12*b := by ring

theorem joint_five (m one two three four five : ℤ) :
    -m+6*one-36*two+216*(2*three)-1296*(2*four)+7776*(2*five)
      = -m+6*one-36*two+432*(three-6*four+36*five) := by ring

end

#print axioms single_overlap
#print axioms repeated_term
#print axioms batch_term
#print axioms joint_pair
#print axioms grow
#print axioms ordered_twice
#print axioms joint_five

end Reference326
