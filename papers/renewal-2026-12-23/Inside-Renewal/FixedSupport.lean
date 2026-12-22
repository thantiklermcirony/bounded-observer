import Mathlib.Algebra.Algebra.Basic
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Abel

namespace FixedSupport
variable {A : Type*} [Ring A]

-- x = Q V - V P, y is its adjoint. W stands for V* and R for the input span.
theorem inter {Q P V W R : A} (q : Q*Q=Q) (p : P*P=P)
    (r : R*P=P) (iso : W*V=R) (compressed : W*Q*V=P)
    (faithful : (W*Q-P*W)*(Q*V-V*P)=0 → Q*V-V*P=0) :
    Q*V=V*P := by
  apply sub_eq_zero.mp
  apply faithful
  calc
    _ = W*(Q*Q)*V - W*Q*V*P - P*(W*Q*V) + P*(W*V)*P := by noncomm_ring
    _ = 0 := by rw [q,compressed,iso, mul_assoc P R P,r,p]; abel

theorem effect {Q P V W B : A} (a : Q*V=V*P) (b : W*Q=P*W)
    (h : Q*B=B*Q) : P*(W*B*V) = W*B*V*P := by
  calc
    _ = (P*W)*B*V := by simp [mul_assoc]
    _ = W*(Q*B)*V := by rw [← b,mul_assoc W Q B]
    _ = W*B*(V*P) := by rw [h,← a];simp [mul_assoc]
    _ = _ := by simp [mul_assoc]

theorem scalar {P B : A} {x : ℂ} [Algebra ℂ A] (p : P*P=P)
    (comm : P*B=B*P) (rank : P*B*P=x • P) :
    P*B=x • P ∧ B*P=x • P := by
  rw [comm,mul_assoc,p] at rank
  exact ⟨comm.trans rank,rank⟩

theorem overlap [Algebra ℂ A] [Module.IsTorsionFree ℂ A] {P R B : A} {x y : ℂ}
    (a : P*B=x • P) (b : B*R=y • R) (nz : P*R ≠ 0) : x=y := by
  have h : x • (P*R)=y • (P*R) := by
    rw [← smul_mul_assoc,← mul_smul_comm,← a,← b,mul_assoc]
  exact smul_left_injective ℂ nz h

end FixedSupport

#print axioms FixedSupport.inter
#print axioms FixedSupport.effect
#print axioms FixedSupport.scalar
#print axioms FixedSupport.overlap
