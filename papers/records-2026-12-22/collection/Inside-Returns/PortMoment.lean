import FixedFlow
noncomputable section
open scoped ComplexOrder
open Matrix QuietLift ReadBack FixedFlow
namespace PortMoment
variable {X F : Type*} [Fintype X] [Fintype F] [DecidableEq X] [DecidableEq F]
  {J : Matrix F X ℂ} {H U : Sq F} {Q : Sq X} {E : X → Sq F} {p : Matrix Unit X ℂ} {K : Sq X}

def recordAt (J : Matrix F X ℂ) (H : Sq F) (n : ℕ) := Jᴴ * (H^n * J)
def discrepancy (J : Matrix F X ℂ) (H : Sq F) (Q : Sq X) :=
  trace (recordAt J H 4) - trace (recordAt J H 2 * Q) -
    trace (recordAt J H 2 * Q) + trace (Q^2)

theorem identity (iso : Jᴴ * J = 1) (h : Hᴴ = H) (q : Qᴴ = Q) :
    discrepancy J H Q = trace ((H^2*J - J*Q)ᴴ * (H^2*J - J*Q)) := by
  rw [conjTranspose_sub,conjTranspose_mul,conjTranspose_mul,
    conjTranspose_pow,h,q,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub]
  have a : (Jᴴ * H ^ 2) * (H ^ 2 * J) = recordAt J H 4 := by
    rw [Matrix.mul_assoc,← Matrix.mul_assoc (H^2),← pow_add]
    rfl
  have b : (Jᴴ * H ^ 2) * (J * Q) = recordAt J H 2 * Q := by
    rw [← Matrix.mul_assoc,Matrix.mul_assoc Jᴴ];rfl
  have c : (Q * Jᴴ) * (H ^ 2 * J) = Q * recordAt J H 2 := Matrix.mul_assoc _ _ _
  have d : (Q * Jᴴ) * (J * Q) = Q^2 := by
    rw [Matrix.mul_assoc,← Matrix.mul_assoc Jᴴ,iso,Matrix.one_mul,sq]
  rw [a,b,c,d,trace_sub,trace_sub,trace_sub,trace_mul_comm Q]
  unfold discrepancy
  abel

theorem certify (iso : Jᴴ * J = 1) (h : Hᴴ = H) (q : Qᴴ = Q) :
    discrepancy J H Q = 0 ↔ H^2 * J = J * Q := by
  rw [identity iso h q,trace_conjTranspose_mul_self_eq_zero_iff,sub_eq_zero]

theorem even (f : H^2 * J = J * Q) (n : ℕ) :
    H^(2*n) * J = J * Q^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.mul_succ,pow_add,Matrix.mul_assoc,f,← Matrix.mul_assoc,ih,
      Matrix.mul_assoc,pow_succ]

theorem all (iso : Jᴴ * J = 1) (h : Hᴴ = H) (q : Qᴴ = Q) (d : discrepancy J H Q = 0)
    (n : ℕ) :
    recordAt J H (2*n) = Q^n ∧ recordAt J H (2*n+1) = (Jᴴ * (H * J))*Q^n := by
  have b := even ((certify iso h q).mp d) n
  constructor
  · rw [recordAt,b,← Matrix.mul_assoc,iso,Matrix.one_mul]
  · rw [recordAt,pow_succ',Matrix.mul_assoc H,b,Matrix.mul_assoc,Matrix.mul_assoc]

def fixed (J : Matrix F X ℂ) (U : Sq F) :=
  let Q := loss (block J U)
  discrepancy J (driver J U) Q = 0 ∧
  ∀ H : Sq F, Hᴴ = H →
    ((discrepancy J H Q = 0 ↔ H^2 * J = J * Q) ∧
     (discrepancy J H Q = 0 → ∀ n, recordAt J H (2*n) = Q^n ∧
        recordAt J H (2*n+1) = (Jᴴ * (H * J))*Q^n))

theorem result (s : Calibrated J U E p K) : fixed J U := by
  have q : (loss (block J U))ᴴ = loss (block J U) := by
    simp [loss,QuietLift.symmetric s]
  exact ⟨(certify s.iso (legal s).1 q).mpr (square s),
    fun H h => ⟨certify s.iso h q,fun d => all s.iso h q d⟩⟩
end PortMoment
#print axioms PortMoment.identity
#print axioms PortMoment.certify
#print axioms PortMoment.even
#print axioms PortMoment.all
#print axioms PortMoment.result
