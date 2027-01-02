import Mathlib

namespace MatchedWalk
open Matrix
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "M" => Matrix ι ι ℂ

theorem overlap (A B D : M) (a : A * A.conjTranspose = 1)
    (b : B.conjTranspose * B = 1) :
    trace ((-B*A).conjTranspose * (-B*D*A)) = trace D := by
  rw [neg_mul,neg_mul,neg_mul,conjTranspose_neg,neg_mul_neg,conjTranspose_mul]
  rw [mul_assoc, ← mul_assoc B.conjTranspose, ← mul_assoc B.conjTranspose,
    b,one_mul,trace_mul_comm, mul_assoc, a, mul_one]

theorem defect (A B D : M) :
    (-B*A) - (-B*D*A) = -B*(1-D)*A := by
  rw [mul_sub,mul_one,sub_mul]

theorem trace_preserved (A B L : M) (a : A * A.conjTranspose = 1)
    (b : B.conjTranspose * B = 1) :
    trace ((B*L*A).conjTranspose * (B*L*A)) = trace (L.conjTranspose*L) := by
  rw [conjTranspose_mul,conjTranspose_mul,trace_mul_comm]
  calc
    _ = trace (B*L*(A*A.conjTranspose)*L.conjTranspose*B.conjTranspose) := by
      simp only [mul_assoc]
    _ = _ := by
      rw [a,mul_one,trace_mul_comm,← mul_assoc B.conjTranspose,
        ← mul_assoc B.conjTranspose,b,one_mul,trace_mul_comm]

theorem tangent (q a w p : ℝ) (h : (w*q)^2 ≤ p) :
    2*a*w*q ≤ a^2+p := by
  nlinarith only [h,sq_nonneg (w*q-a)]

theorem price (q a w p : ℝ) (ha : 0 < a) (hw : 0 < w)
    (h : (w*q)^2 ≤ p) :
    q ≤ a/w + (p-a^2)/(2*a*w) := by
  field_simp
  nlinarith only [tangent q a w p h]

theorem under_cap (q a w : ℝ) (hw : 0 ≤ w)
    (hq : 0 ≤ q) (cap : q ≤ 1) (bound : w ≤ a) : (w*q)^2 ≤ a^2 := by
  have c : w*q ≤ a := (mul_le_of_le_one_right hw cap).trans bound
  gcongr

theorem profile (a w : ℝ) (ha : 0 < a) (hw : a < w) : (w*(a/w))^2 = a^2 := by
  have ne : w ≠ 0 := ne_of_gt (lt_trans ha hw)
  field_simp

end MatchedWalk
#print axioms MatchedWalk.overlap
#print axioms MatchedWalk.defect
#print axioms MatchedWalk.trace_preserved
#print axioms MatchedWalk.tangent
#print axioms MatchedWalk.price
#print axioms MatchedWalk.under_cap
#print axioms MatchedWalk.profile
