import ExchangeCut
noncomputable section
open Matrix ExchangeCut
open scoped Kronecker
namespace LocalSwap

variable {A B : Type*} [DecidableEq A] [DecidableEq B]

def part (B : Type*) [DecidableEq B] (a b : A) : Sq (A × B) :=
  (Matrix.single a b 1 : Sq A) ⊗ₖ (1 : Sq B)

variable [Fintype A] [Fintype B]

omit [Fintype B] in
theorem expand :
    exchange A B = ∑ a : A, ∑ b : A, part B a b ⊗ₖ part B b a := by
  ext ⟨⟨i,k⟩,⟨j,l⟩⟩ ⟨⟨u,s⟩,⟨v,t⟩⟩
  simp only [exchange,ExchangeCut.flip,of_apply,Prod.mk.injEq,Matrix.sum_apply,part,
    Matrix.kronecker_apply,Matrix.one_apply,Matrix.single_apply]
  simp [mul_ite,ite_and]
  split_ifs <;> simp_all

def read (ρ V : Sq (A × B)) (a b c d : A) :=
  trace (ρ * part B a b * Vᴴ * part B c d * V)

def singleCopy (ρ V : Sq (A × B)) :=
  ∑ a : A, ∑ b : A, ∑ c : A, ∑ d : A, read ρ V a b c d * read ρ V b a d c

def flow {I : Type*} [Fintype I] (U X : Sq I) := Uᴴ * X * U

theorem reconstruct (ρ V : Sq (A × B)) :
    trace ((ρ ⊗ₖ ρ) * (exchange A B * flow (V ⊗ₖ V) (exchange A B))) =
      singleCopy ρ V := by
  rw [flow,expand,conjTranspose_kronecker,singleCopy]
  simp only [← Matrix.mul_assoc,Matrix.mul_sum, ← mul_kronecker_mul]
  simp only [Matrix.sum_mul,Matrix.trace_sum, ← mul_kronecker_mul,trace_kronecker,read,Matrix.mul_assoc]
  conv_lhs =>
    arg 2; ext c; rw [Finset.sum_comm]
  rw [Finset.sum_comm]
  conv_rhs =>
    arg 2; ext a; rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro c _
  rw [Finset.sum_comm]

end LocalSwap

#print axioms LocalSwap.expand
#print axioms LocalSwap.reconstruct
