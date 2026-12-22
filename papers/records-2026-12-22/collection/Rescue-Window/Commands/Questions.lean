import SharedRecord
import Delayed

namespace TwoQuestions
open InsideKernel Reconstruction FromTheLaw Matrix SameRoom
open scoped ComplexOrder
noncomputable section

variable {d : ℕ}
abbrev Op (d : ℕ) := Matrix (Fin d) (Fin d) ℂ

/-- The middle observation is a nonselective sharp Lüders question.
The left side below is twice the raw trace correlation. -/
theorem erased_iff (A B : Op d) (a : A*A = 1) (b : B*B = 1)
    (ha : Aᴴ = A) (hb : Bᴴ = B) :
    trace (B*(B+A*B*A)) = 0 ↔ A*B+B*A = 0 := by
  have t : trace (A*B*(A*B)) = trace (B*A*(B*A)) := by
    calc
      _ = trace (A*(B*(A*B))) := by rw [mul_assoc]
      _ = trace (B*(A*B)*A) := trace_mul_comm _ _
      _ = _ := by simp only [mul_assoc]
  have eq : trace ((A*B+B*A)ᴴ * (A*B+B*A)) =
      2*trace (B*(B+A*B*A)) := by
    rw [conjTranspose_add,conjTranspose_mul,conjTranspose_mul,ha,hb,
        add_mul,mul_add,mul_add]
    have u : B*A*(A*B) = 1 := by rw [← mul_assoc,mul_assoc B,a,mul_one,b]
    have v : A*B*(B*A) = 1 := by rw [← mul_assoc,mul_assoc A,b,mul_one,a]
    rw [u,v,mul_add,b,← mul_assoc B (A*B) A,
      show B*(A*B)*A = B*A*(B*A) by simp only [mul_assoc]]
    simp only [trace_add,t]
    ring
  rw [← Matrix.trace_conjTranspose_mul_self_eq_zero_iff (A := A*B+B*A),eq]
  simp

theorem perpendicular (A B : Op d) (a : A*A=1) (h : A*B+B*A=0) :
    trace B = 0 := by
  have swap : A*B = -(B*A) := eq_neg_of_add_eq_zero_left h
  have tt : trace B = -trace B := by
    calc
      _ = trace (A*A*B) := by rw [a,one_mul]
      _ = trace (A*B*A) := by rw [trace_mul_cycle A B A]
      _ = _ := by rw [swap,neg_mul,mul_assoc,a,mul_one,trace_neg]
  linear_combination tt/2

theorem third (A B : Op d) (a : A*A=1) (b : B*B=1)
    (h : A*B+B*A=0) (ha : Aᴴ=A) (hb : Bᴴ=B) :
    let Y := Complex.I • (A*B)
    Yᴴ = Y ∧ Y*Y = 1 ∧ A*Y+Y*A=0 ∧ Y*B+B*Y=0 := by
  have swap : B*A = -(A*B) := eq_neg_of_add_eq_zero_right h
  have l : A*(A*B) = B := by rw [← mul_assoc,a,one_mul]
  have r : A*B*B = A := by rw [mul_assoc,b,mul_one]
  have s : A*B*A = -B := by rw [mul_assoc,swap,mul_neg,l]
  have t : B*(A*B) = -A := by rw [← mul_assoc,swap,neg_mul,r]
  have q : A*B*(A*B) = -1 := by rw [← mul_assoc,s,neg_mul,b]
  dsimp
  refine ⟨?_,?_,?_,?_⟩
  · simp [conjTranspose_smul,ha,hb,swap]
  · rw [smul_mul_assoc,mul_smul_comm,smul_smul,Complex.I_mul_I,q]
    simp
  · rw [mul_smul_comm,smul_mul_assoc,l,s,smul_neg,add_neg_cancel]
  · rw [mul_smul_comm,smul_mul_assoc,r,t,smul_neg,add_neg_cancel]

/-- An ideal pair of commands acting on the entire matrix room. -/
def K : Q := !![1,1;-1,1]
def push (s : Q) : Q := (1/2 : ℂ) • (K*s*Kᴴ)
def now (s : Q) := W (s*Z)
def later (s : Q) := W (s*X)

theorem conjugations : Hᴴ*H = (2 : ℂ) • (1 : Q) ∧ Kᴴ*K = (2 : ℂ) • (1 : Q) := by
  constructor <;> ext i j : 1 <;> fin_cases i <;> fin_cases j <;>
    simp only [Matrix.mul_apply,Fin.sum_univ_two,conjTranspose_apply] <;>
    norm_num [H,K]

theorem both_commands : Delayed.Action later now jump push := by
  intro s
  have e : trace (jump s*Z) = trace (s*X) ∧
      trace (push s*Z) = trace (s*X) ∧
      trace (jump s*X) = trace (s*Z) ∧
      trace (push s*X) = -trace (s*Z) := by
    simp only [jump,push,smul_mul_assoc,trace_smul,smul_eq_mul,trace_fin_two,
      Matrix.mul_apply,Fin.sum_univ_two,conjTranspose_apply]
    simp [H,K,X,Z]
    refine ⟨?_,?_,?_,?_⟩ <;> ring
  obtain ⟨p,q,r,u⟩ := e
  unfold later now
  change (trace (jump s*Z)).re = (trace (s*X)).re ∧
    (trace (push s*Z)).re = (trace (s*X)).re ∧
    (trace (jump s*X)).re = (trace (s*Z)).re ∧
    (trace (push s*X)).re = -(trace (s*Z)).re
  simp [p,q,r,u]

theorem joint :
    (∀ F : Finset Unit, Law (anyStep (L := (rooms n).sub F) fun x w => left n x w)) ∧
    Delayed.Action later now jump push ∧
    trace (Z*(Z+X*Z*X)) = 0 ∧
    (∀ i j, both (four i) (four j) = (Balls.g i j : ℂ)) := by
  refine ⟨rooms_are_lawful n,both_commands,?_,four_interval⟩
  norm_num [X,Z,trace_fin_two]

#print axioms erased_iff
#print axioms perpendicular
#print axioms third
#print axioms conjugations
#print axioms both_commands
#print axioms joint
end
end TwoQuestions
