import Mathlib

/-! Local comparisons at three delays. -/
namespace RecordLabels
open Matrix
open scoped ComplexOrder
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

def compares (W : Mat) (P : Mat → Prop) : Prop :=
  ∀ X Y, P X → P Y → X = W*Y*W.conjTranspose → ∃ z : ℂ, X = z • (1:Mat)

theorem prod (S W K L R T : Mat) (u : S*S.conjTranspose=1)
    (h : K*S=W*L) (g : R*S=W*T) :
    K * R.conjTranspose = W*(L*T.conjTranspose)*W.conjTranspose := by
  calc
    _ = (K*S)*(R*S).conjTranspose := by
      rw [conjTranspose_mul, ← mul_assoc, mul_assoc K S, u, mul_one]
    _ = _ := by rw [h,g,conjTranspose_mul]; simp only [mul_assoc]

theorem scalar (S W K L R T : Mat) (P : Mat → Prop) (cmp : compares W P)
    (u : S*S.conjTranspose=1) (h : K*S=W*L) (g : R*S=W*T)
    (p : P (K*R.conjTranspose)) (q : P (L*T.conjTranspose)) :
    ∃ z : ℂ, K*R.conjTranspose=z • (1:Mat) :=
  cmp _ _ p q (prod S W K L R T u h g)

theorem parallel (A B : Mat) (a c : ℂ) (ne : a ≠ 0)
    (h : A*A.conjTranspose=a • (1:Mat)) (k : B*A.conjTranspose=c • (1:Mat)) :
    B=(c/a) • A := by
  have x : A*(a⁻¹ • A.conjTranspose)=1 := by
    rw [mul_smul_comm,h,inv_smul_smul₀ ne]
  have y : (a⁻¹ • A.conjTranspose)*A=1 := mul_eq_one_comm.mp x
  calc
    B = B*((a⁻¹ • A.conjTranspose)*A) := by rw [y,mul_one]
    _ = _ := by
      rw [← mul_assoc,mul_smul_comm,k,smul_smul,smul_mul_assoc,one_mul,
        div_eq_mul_inv,mul_comm c]

theorem three (S W A B C : Mat) (P : Mat → Prop) (cmp : compares W P)
    (u : S*S.conjTranspose=1) (h : A*S=W*B) (g : B*S=W*C)
    (n : A≠0) (p : P (A*A.conjTranspose)) (q : P (B*B.conjTranspose))
    (r : P (B*A.conjTranspose)) (t : P (C*B.conjTranspose)) :
    ∃ a z : ℂ, a ≠ 0 ∧ A*A.conjTranspose=a • (1:Mat) ∧
      B=z • A ∧ A*S=z • (W*A) := by
  obtain ⟨a,ha⟩ := scalar S W A B A B P cmp u h h p q
  obtain ⟨c,hc⟩ := scalar S W B C A B P cmp u g h r t
  have ne : a≠0 := by
    intro eq
    rw [eq,zero_smul] at ha
    apply n
    apply trace_conjTranspose_mul_self_eq_zero_iff.mp
    rw [trace_mul_comm, ha,trace_zero]
  have hb := parallel A B a c ne ha hc
  exact ⟨a,c/a,ne,ha,hb,by rw [h,hb,mul_smul_comm]⟩
end RecordLabels
#print axioms RecordLabels.prod
#print axioms RecordLabels.scalar
#print axioms RecordLabels.parallel
#print axioms RecordLabels.three
