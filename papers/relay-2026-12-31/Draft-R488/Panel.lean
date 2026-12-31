import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Linarith

namespace Panel488

theorem intertwine {M : Type} [Ring M] (H W C F : M)
    (unitary : C*W=1) (eq : H*W=W*F) :
    C*H*W=F := by
  rw [mul_assoc,eq,← mul_assoc,unitary,one_mul]

theorem pointer (a b blank price : ℝ)
    (upper : a-blank ≤ price) (lower : blank-b ≤ price) :
    (a-b)/2 ≤ price := by linarith

theorem readiness (b yes no err : ℝ)
    (blank : b ≤ err) (respond : 1-err ≤ yes) (miss : no ≤ err)
    (price : ℝ) (one : yes-b ≤ price) (two : b-no ≤ price) :
    1-2*err ≤ price ∧ (1-2*err)/2 ≤ price := by
  constructor <;> linarith

end Panel488

#print axioms Panel488.intertwine
#print axioms Panel488.pointer
#print axioms Panel488.readiness
