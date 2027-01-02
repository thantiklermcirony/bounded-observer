import Mathlib

namespace InsideClock
open Matrix
open scoped ComplexOrder
variable {ι J : Type*} [Fintype ι] [DecidableEq ι]
local notation "M" => Matrix ι ι ℂ

def Mix (P : J → M) : Prop :=
  ∀ C : M, (∀ j, C*P j=P j*C) → ∃ z : ℂ, C=z • (1:M)

theorem overlap_scalar (P Q : J → M) (h : Mix Q) (K R : M)
    (p : ∀ j, (P j).conjTranspose = P j)
    (q : ∀ j, (Q j).conjTranspose = Q j)
    (a : ∀ j, K*P j=Q j*K) (b : ∀ j, R*P j=Q j*R) :
    ∃ z : ℂ, K*R.conjTranspose=z • (1:M) := by
  apply h
  intro j
  have t := congrArg Matrix.conjTranspose (b j)
  rw [conjTranspose_mul,conjTranspose_mul,p j,q j] at t
  rw [mul_assoc,← t,← mul_assoc,a j,mul_assoc]

theorem tangent (P : J → M) (h : Mix P) (A H : M) (b : ℂ)
    (t : ∀ j, A*P j-P j*A=b • (H*P j-P j*H)) :
    ∃ z : ℂ, A-b • H=z • (1:M) := by
  apply h
  intro j
  rw [sub_mul,mul_sub,smul_mul_assoc,mul_smul_comm]
  have eq := t j
  rw [smul_sub] at eq
  rw [sub_eq_iff_eq_add.mp eq]
  abel

omit [DecidableEq ι] in
theorem separates (A B : M) (h : ∀ C, trace (C*A)=trace (C*B)) :
    A=B := by
  have v : trace ((A-B).conjTranspose*(A-B))=0 := by
    rw [mul_sub,trace_sub,h,sub_self]
  exact sub_eq_zero.mp (trace_conjTranspose_mul_self_eq_zero_iff.mp v)

omit [DecidableEq ι] in
theorem cyclic (P D R : M)
    (h : ∀ C, trace (R*(P*C))=trace (R*(C*D))) : R*P=D*R := by
  apply separates
  intro C
  rw [trace_mul_comm, mul_assoc, h C, ← mul_assoc, trace_mul_comm,
      ← mul_assoc, trace_mul_comm]
  
theorem lock (P D : J → M) (h : Mix P) (G V R : M) (l : V*G=1) (r : G*V=1)
    (a : ∀ j, G*P j=D j*G)
    (e : ∀ j C, trace (R*(P j*C))=trace (R*(C*D j))) :
    ∃ z : ℂ, R=z • G := by
  have m : ∀ j, V*R*P j=P j*(V*R) := by
    intro j
    have c := cyclic (P j) (D j) R (e j)
    have z : P j*V=V*D j := by
      calc
        _ = V*G*P j*V := by rw [l,one_mul]
        _ = _ := by rw [mul_assoc V G,a j,mul_assoc,mul_assoc,r,mul_one]
    rw [mul_assoc,c,← mul_assoc,← z,mul_assoc]
  obtain ⟨z,hz⟩ := h _ m
  exact ⟨z,by calc
    R = G*(V*R) := by rw [← mul_assoc,r,one_mul]
    _ = _ := by rw [hz,mul_smul_comm,mul_one]⟩
end InsideClock
#print axioms InsideClock.overlap_scalar
#print axioms InsideClock.tangent
#print axioms InsideClock.separates
#print axioms InsideClock.cyclic
#print axioms InsideClock.lock
