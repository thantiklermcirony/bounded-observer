import Mathlib

/-! Consequences of a Hermitian response identity and scalar pulse square. -/
namespace ClockMass
open Matrix
open scoped ComplexOrder
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

theorem residual (B M : Mat) (q : ℂ) (hb : B.IsHermitian) (hm : M.IsHermitian)
    (hs : B*B = q • (1 : Mat)) :
    trace ((B*M+M*B).conjTranspose * (B*M+M*B)) =
      2 * (trace (B*M*B*M) + q * trace (M*M)) := by
  have r1 : trace (B*M*M*B) = q * trace (M*M) := by
    rw [trace_mul_comm (B*M*M) B, ← mul_assoc, ← mul_assoc, hs]
    simp
  have r2 : trace (M*B*B*M) = q * trace (M*M) := by
    rw [mul_assoc M B B, hs]
    simp
  have r3 : trace (M*B*M*B) = trace (B*M*B*M) := by
    rw [trace_mul_comm (M*B*M) B, ← mul_assoc, ← mul_assoc]
  rw [conjTranspose_add,conjTranspose_mul,conjTranspose_mul,hb.eq,hm.eq]
  have e : (M*B+B*M)*(B*M+M*B) = M*B*B*M + M*B*M*B + B*M*B*M + B*M*M*B := by
    noncomm_ring
  rw [e,trace_add,trace_add,trace_add,r1,r2,r3]
  ring

theorem anticommute (B M : Mat) (q : ℂ) (hb : B.IsHermitian) (hm : M.IsHermitian)
    (hs : B*B = q • (1 : Mat))
    (ht : trace (B*M*B*M) + q * trace (M*M) = 0) :
    B*M+M*B = 0 := by
  apply trace_conjTranspose_mul_self_eq_zero_iff.mp
  rw [residual B M q hb hm hs,ht,mul_zero]

theorem dispersion (B M : Mat) (q : ℂ) (hb : B.IsHermitian) (hm : M.IsHermitian)
    (hs : B*B = q • (1 : Mat))
    (ht : trace (B*M*B*M) + q * trace (M*M) = 0) :
    (M+B)*(M+B) = M*M + q • (1 : Mat) := by
  have he := anticommute B M q hb hm hs ht
  calc
    _ = M*M + B*B + (B*M+M*B) := by noncomm_ring
    _ = _ := by rw [hs, he, add_zero]

theorem fourth (A B C X : Mat) (xa : X*A = -(A*X)) (xb : X*B = -(B*X))
    (xc : X*C = -(C*X)) (xx : X*X = 1) :
    X*(A*B*C)*X = -(A*B*C) := by
  rw [← mul_assoc, ← mul_assoc, xa, neg_mul, mul_assoc A X B, xb, mul_neg,
    neg_neg, ← mul_assoc, mul_assoc (A*B) X C, xc, mul_neg, neg_mul,
    ← mul_assoc, mul_assoc (A*B*C) X X, xx, mul_one]

end ClockMass
#print axioms ClockMass.residual
#print axioms ClockMass.anticommute
#print axioms ClockMass.dispersion
#print axioms ClockMass.fourth
