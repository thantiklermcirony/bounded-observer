import Mathlib

/-! The additive charge which separates two proposed kinetic squares.
The two operators in each subsystem may fail to commute. The operators in
distinct subsystems commute in their common matrix representation. -/
namespace MovingReference
variable {ι : Type*} [Fintype ι]
local notation "Mat" => Matrix ι ι ℂ

def bracket (A B : Mat) := A*B - B*A
def test (A B : Mat) (q : ℂ) := bracket B (bracket B A) - (4*q) • A

theorem pass (U A B : Mat) (ha : U*A=A*U) (hb : U*B=B*U) :
    U*bracket A B = bracket A B*U := by
  unfold bracket
  rw [mul_sub,sub_mul,← mul_assoc,← mul_assoc U B,ha,hb,
    mul_assoc A U B,mul_assoc B U A,hb,ha,mul_assoc,mul_assoc B A U]

theorem test_preserved (U A B : Mat) (q : ℂ) (ha : U*A=A*U) (hb : U*B=B*U) :
    U*test A B q = test A B q*U := by
  unfold test
  rw [mul_sub,sub_mul,pass U B _ hb (pass U B A hb ha),mul_smul_comm,smul_mul_assoc,ha]

theorem split (A B C D : Mat) (ha : A*D=D*A) (hb : B*C=C*B) :
    bracket (A+C) (B+D) = bracket A B + bracket C D := by
  unfold bracket
  simp only [add_mul,mul_add,ha,hb]
  abel

theorem additive (A B C D : Mat) (q : ℂ)
    (ad : A*D=D*A) (bc : B*C=C*B) (bd : B*D=D*B) :
    test (A+C) (B+D) q = test A B q + test C D q := by
  unfold test
  rw [split B A D C bc ad, split B _ D _ (pass B D C bd bc)
      (pass D B A bd.symm ad.symm).symm, smul_add]
  abel

variable [DecidableEq ι]

theorem nested (A B : Mat) (q : ℂ) (hb : B*B = q • (1 : Mat))
    (ba : B*A = -(A*B)) : bracket B (bracket B A) = (4*q) • A := by
  have h1 : B*B*A = q • A := by rw [hb,smul_mul_assoc,one_mul]
  have h2 : A*B*B = q • A := by rw [mul_assoc,hb,mul_smul_comm,mul_one]
  have h3 : B*A*B = -(q • A) := by rw [ba,neg_mul,h2]
  calc
    _ = B*B*A - B*A*B - B*A*B + A*B*B := by unfold bracket; noncomm_ring
    _ = _ := by
      rw [h1,h2,h3, sub_neg_eq_add, sub_neg_eq_add, ← add_smul, ← add_smul, ← add_smul]
      congr 1
      ring

theorem quintic (A B : Mat) (p q : ℂ) (ha : A*A = p • (1 : Mat))
    (hb : B*B = q • (1 : Mat)) (ba : B*A = -(A*B)) :
    bracket B (bracket A (bracket A (bracket B A))) = (16*p*q) • A := by
  have ac : A*bracket B A = -(bracket B A*A) := by
    have h : A*(A*B) = B*A*A := by rw [← mul_assoc,ha,smul_mul_assoc,one_mul,
      mul_assoc B,ha,mul_smul_comm,mul_one]
    unfold bracket
    rw [mul_sub,sub_mul,h,mul_assoc A B A]
    abel
  rw [nested _ A p ha ac]
  have h : ∀ (c : ℂ) (T : Mat), bracket B (c • T) = c • bracket B T := by
    intro c T
    unfold bracket
    rw [mul_smul_comm,smul_mul_assoc,smul_sub]
  rw [h,nested _ B q hb ba,smul_smul]
  congr 1
  ring

theorem separation (A B : Mat) (q t : ℂ) (hb : B*B = q • (1 : Mat))
    (ba : B*A = -(A*B)) : test A B t = (4*(q-t)) • A := by
  unfold test
  rw [nested A B q hb ba,← sub_smul,mul_sub]

theorem square (A B : Mat) (p q t : ℂ)
    (ha : A*A = p • (1 : Mat)) (hb : B*B = q • (1 : Mat))
    (ba : B*A = -(A*B)) :
    test A B t * test A B t = ((4*(q-t))^2*p) • (1 : Mat) := by
  rw [separation A B q t hb ba,smul_mul_assoc,mul_smul_comm,ha,pow_two,
    smul_smul,smul_smul]

omit [DecidableEq ι] in
theorem speed_equal (X Y : Mat) (p q t : ℂ) (hp : p ≠ 0)
    (E F : Mat →ₗ[ℂ] ℂ) (comm : X*Y=Y*X)
    (same : E (X+Y) = F (X+Y))
    (same2 : E ((X+Y)*(X+Y)) = F ((X+Y)*(X+Y)))
    (reset : E Y = F Y) (reset2 : E (Y*Y) = F (Y*Y))
    (product : E (X*Y) = E X * E Y)
    (src : E (X*X) = (4*(q-t))^2*p)
    (dst : F X = 0) (dst2 : F (X*X) = 0) (cross : F (X*Y) = 0) : q=t := by
  rw [map_add,map_add,reset,dst,zero_add] at same
  have ex : E X = 0 := add_right_cancel (b := F Y) (by rw [zero_add]; exact same)
  simp only [mul_add,add_mul,← comm,map_add,product,ex,zero_mul,src,dst2,cross,reset2,
    add_zero,zero_add] at same2
  have hz : (4*(q-t))^2*p = 0 := add_right_cancel (b := F (Y*Y)) (by rw [zero_add]; exact same2)
  have h := (mul_eq_zero.mp hz).resolve_right hp
  exact sub_eq_zero.mp ((mul_eq_zero.mp (sq_eq_zero_iff.mp h)).resolve_left (by norm_num))

end MovingReference
#print axioms MovingReference.pass
#print axioms MovingReference.test_preserved
#print axioms MovingReference.split
#print axioms MovingReference.additive
#print axioms MovingReference.nested
#print axioms MovingReference.quintic
#print axioms MovingReference.separation
#print axioms MovingReference.square
#print axioms MovingReference.speed_equal
