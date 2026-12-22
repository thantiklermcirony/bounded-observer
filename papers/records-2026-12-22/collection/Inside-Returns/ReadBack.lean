import QuietLift
noncomputable section
open Matrix QuietLift
namespace ReadBack
variable {X F : Type*} [Fintype X] [Fintype F] [DecidableEq X] [DecidableEq F]

def mirror (J : Matrix F X ℂ) := J*Jᴴ + J*Jᴴ - 1
def step (J : Matrix F X ℂ) (U : Sq F) := mirror J * U
def poly (A : Sq X) : ℕ → Sq X
| 0 => 1
| 1 => A
| n+2 => (poly A (n+1) + poly A (n+1))*A - poly A n

variable {J : Matrix F X ℂ} {U : Sq F} {E : X → Sq F} {p : Matrix Unit X ℂ} {K : Sq X}

theorem ready (h : Jᴴ*J = 1) :
    mirror J * J = J ∧ Jᴴ * mirror J = Jᴴ ∧ mirror J * mirror J = 1 := by
  have idp : J*Jᴴ * (J*Jᴴ) = J*Jᴴ := by
    rw [← Matrix.mul_assoc,Matrix.mul_assoc J Jᴴ,h,Matrix.mul_one]
  refine ⟨?_,?_,?_⟩
  · simp [mirror,Matrix.sub_mul,Matrix.add_mul,Matrix.mul_assoc,h]
  · simp [mirror,Matrix.mul_sub,Matrix.mul_add,← Matrix.mul_assoc,h]
  · simp only [mirror,Matrix.sub_mul,Matrix.add_mul,Matrix.mul_add,Matrix.mul_sub,Matrix.one_mul,Matrix.mul_one,idp]
    abel

theorem unit (s : Calibrated J U E p K) :
    (step J U)ᴴ * step J U = 1 ∧ step J U * (step J U)ᴴ = 1 := by
  have mr : (mirror J)ᴴ = mirror J := by simp [mirror]
  have q := (ready s.iso).2.2
  simp only [step,conjTranspose_mul,mr,s.herm]
  constructor
  · rw [← Matrix.mul_assoc,Matrix.mul_assoc U _ _,q,Matrix.mul_one,s.invol]
  · rw [← Matrix.mul_assoc,Matrix.mul_assoc _ U U,s.invol,Matrix.mul_one,q]

theorem relation (s : Calibrated J U E p K) :
    step J U * (step J U * J) = step J U * J * (block J U + block J U) - J := by
  have d : step J U * (U * J) = J := by
    rw [step,← Matrix.mul_assoc,Matrix.mul_assoc _ U U,s.invol,Matrix.mul_one,(ready s.iso).1]
  have a : step J U * J = J * (block J U + block J U) - U*J := by
    simp only [step,mirror,block,Matrix.sub_mul,Matrix.add_mul,Matrix.one_mul,Matrix.mul_add,Matrix.mul_assoc]
  calc
    _ = step J U * (J * (block J U + block J U) - U*J) := congrArg (step J U * ·) a
    _ = _ := by rw [Matrix.mul_sub,d,Matrix.mul_assoc]

theorem returnLaw (s : Calibrated J U E p K) (k : ℕ) :
    Jᴴ * (step J U ^ k * J) = poly (block J U) k := by
  induction k using Nat.twoStepInduction with
  | zero => simp [poly,s.iso]
  | one =>
    rw [pow_one,step,← Matrix.mul_assoc Jᴴ,← Matrix.mul_assoc Jᴴ,(ready s.iso).2.1]
    rw [Matrix.mul_assoc,poly,block]
  | more n ih il =>
    rw [pow_succ,pow_succ,Matrix.mul_assoc,Matrix.mul_assoc,relation s,Matrix.mul_sub,Matrix.mul_sub,
      ← Matrix.mul_assoc (step J U ^ n),← Matrix.mul_assoc (Jᴴ) _ (block J U + _),ih]
    rw [pow_succ,Matrix.mul_assoc (step J U ^ n)] at il
    rw [il,poly,Matrix.add_mul,Matrix.mul_add]

theorem transport {A B D : Sq X} (h : D*A = B*D) (k : ℕ) :
    D * poly A k = poly B k * D := by
  induction k using Nat.twoStepInduction with
  | zero => simp [poly]
  | one => exact h
  | more n ih il =>
    rw [poly,poly,Matrix.mul_sub,Matrix.sub_mul,← Matrix.mul_assoc,Matrix.mul_add,il,ih,← Matrix.add_mul,
      Matrix.mul_assoc, h,Matrix.mul_assoc]

theorem predict (s : Calibrated J U E p K) (k : ℕ) :
    amplitudes p * (Jᴴ * (step J U ^ k * J)) = poly K k * amplitudes p := by
  rw [returnLaw s]
  exact transport (intertwine s) k
end ReadBack

#print axioms ReadBack.ready
#print axioms ReadBack.unit
#print axioms ReadBack.relation
#print axioms ReadBack.returnLaw
#print axioms ReadBack.transport
#print axioms ReadBack.predict
