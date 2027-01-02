import Mathlib
/-! Inheritance of a quadratic form from a receiving sector. -/
namespace ContactLaw
open Matrix
open scoped ComplexOrder
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

def triple (A B : Mat) := A*(A*B-B*A)-(A*B-B*A)*A

theorem residual (A B : Mat) (ha : A.IsHermitian) (hb : B.IsHermitian) :
    trace ((A*B+B*A).conjTranspose * (A*B+B*A)) +
      4*trace (B*(1-A*A)*B) =
        trace (B*((4:ℂ) • B - triple A B)) := by
  let C := A*B+B*A
  have hc : C.conjTranspose = C := by
    simp only [C,conjTranspose_add,conjTranspose_mul,hb.eq,ha.eq,add_comm]
  have h1 : trace (C*C) = trace (B*(A*C+C*A)) := by
    change trace ((A*B+B*A)*C) = _
    rw [add_mul,trace_add,mul_add B (A*C) (C*A),trace_add,trace_mul_comm (A*B) C,
      mul_assoc B A C,← mul_assoc C A B, trace_mul_comm (C*A) B,add_comm]
  have h2 : B*(A*C+C*A) + B*triple A B =
      B*A*A*B + B*A*A*B + B*B*A*A + B*B*A*A := by
    unfold C triple
    noncomm_ring
  have h3 : trace (B*B*A*A) = trace (B*A*A*B) := by
    rw [mul_assoc B B A,mul_assoc B (B*A) A,trace_mul_comm B (B*A*A)]
  have h4 := congrArg trace h2
  simp only [trace_add,h3] at h4
  change trace (C.conjTranspose*C) + _ = _
  rw [hc,h1, mul_sub B 1, mul_one, sub_mul,← mul_assoc B A A, trace_sub,
    mul_sub B ((4:ℂ) • B), mul_smul_comm, trace_sub,trace_smul,smul_eq_mul]
  linear_combination h4

theorem reverse (A B : Mat) (ha : A.IsHermitian) (hb : B.IsHermitian)
    (small : (1-A*A).PosSemidef) (h : triple A B = (4:ℂ) • B) :
    A*B+B*A = 0 := by
  have eq := residual A B ha hb
  rw [h, sub_self, mul_zero, trace_zero] at eq
  have hpos := (small.conjTranspose_mul_mul_same B).trace_nonneg
  rw [hb.eq] at hpos
  apply trace_conjTranspose_mul_self_eq_zero_iff.mp
  have p := (posSemidef_conjTranspose_mul_self (A*B+B*A)).trace_nonneg
  exact le_antisymm ((le_add_of_nonneg_right
    (mul_nonneg (by norm_num : (0:ℂ) ≤ 4) hpos)).trans_eq eq) p

omit [DecidableEq ι] in
theorem reduce (A B : Mat) (ac : A*B+B*A=0)
    (h : triple A B = (4:ℂ) • B) : A*A*B=B := by
  have e : B*A= -(A*B) := eq_neg_iff_add_eq_zero.mpr ((add_comm _ _).trans ac)
  have t : triple A B = (4:ℂ) • (A*A*B) := by
    unfold triple
    rw [e, mul_sub, sub_mul, neg_mul, mul_neg, mul_assoc A B A, e, mul_neg]
    simp only [mul_assoc,sub_neg_eq_add,neg_neg]
    rw [show (4:ℂ)=1+1+1+1 by norm_num,add_smul,add_smul,add_smul,one_smul]
    abel
  rw [t] at h
  exact (smul_right_injective Mat (by norm_num : (4:ℂ) ≠ 0)) h

theorem same_square (A B : Mat) (ha : A.IsHermitian) (hb : B.IsHermitian)
    (sa : (1-A*A).PosSemidef) (sb : (1-B*B).PosSemidef)
    (ab : triple A B = (4:ℂ) • B) (ba : triple B A = (4:ℂ) • A) :
    A*B+B*A=0 ∧ A*A=B*B ∧ A*A*A=A := by
  have e := reverse A B ha hb sa ab
  have left := reduce A B e ab
  have right := reduce B A (reverse B A hb ha sb ba) ba
  have rt := congrArg Matrix.conjTranspose right
  simp only [conjTranspose_mul,ha.eq,hb.eq] at rt
  have hs : A*A=B*B := by
    calc
      A*A = A*(A*(B*B)) := by rw [rt]
      _ = B*B := by rw [← mul_assoc,← mul_assoc,left]
  exact ⟨e,hs, by rw [hs,right]⟩

end ContactLaw
#print axioms ContactLaw.residual
#print axioms ContactLaw.reverse
#print axioms ContactLaw.reduce
#print axioms ContactLaw.same_square
