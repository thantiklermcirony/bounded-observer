import ReadBack
noncomputable section
open Matrix QuietLift ReadBack
namespace FixedFlow
variable {X F : Type*} [Fintype X] [Fintype F] [DecidableEq X] [DecidableEq F]
variable {J : Matrix F X ℂ} {U : Sq F} {E : X → Sq F} {p : Matrix Unit X ℂ} {K : Sq X}

def driver (J : Matrix F X ℂ) (U : Sq F) := mirror J - U
def loss (A : Sq X) := (1-A)+(1-A)

theorem legal (s : Calibrated J U E p K) :
    (driver J U)ᴴ = driver J U ∧ driver J U * (J*pᴴ) = 0 := by
  constructor
  · simp [driver,mirror,s.herm]
  · rw [driver,Matrix.sub_mul,← Matrix.mul_assoc,← Matrix.mul_assoc U,
      (ready s.iso).1,s.quiet,sub_self]

theorem anchor (s : Calibrated J U E p K) :
    driver J U * J = J - U * J ∧
    Jᴴ * (driver J U * J) = 1 - block J U := by
  simp only [driver,Matrix.sub_mul,Matrix.mul_sub,(ready s.iso).1,s.iso,block,and_self]

theorem square (s : Calibrated J U E p K) :
    driver J U ^ 2 * J = J * loss (block J U) := by
  rw [sq,Matrix.mul_assoc,(anchor s).1,Matrix.mul_sub,(anchor s).1]
  rw [driver,Matrix.sub_mul,← Matrix.mul_assoc U,s.invol,Matrix.one_mul]
  simp only [mirror,block,loss,Matrix.sub_mul,Matrix.add_mul,Matrix.mul_sub,Matrix.mul_add,
    Matrix.mul_assoc,Matrix.one_mul,Matrix.mul_one]
  abel

theorem evolve (s : Calibrated J U E p K) (n : ℕ) :
    driver J U ^ (2*n) * J = J * (loss (block J U))^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.mul_succ,pow_add,Matrix.mul_assoc,square s,← Matrix.mul_assoc,ih,
      Matrix.mul_assoc,pow_succ]

theorem force (s : Calibrated J U E p K) (n : ℕ) :
    amplitudes p * (Jᴴ * (driver J U ^ (2*n) * J)) = (loss K)^n * amplitudes p := by
  rw [evolve s,← Matrix.mul_assoc Jᴴ,s.iso,Matrix.one_mul]
  have eq : amplitudes p * loss (block J U) = loss K * amplitudes p := by
    simp only [loss,Matrix.mul_add,Matrix.add_mul,Matrix.mul_sub,Matrix.sub_mul,
      Matrix.mul_one,Matrix.one_mul,intertwine s]
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,← Matrix.mul_assoc,ih,Matrix.mul_assoc,eq,← Matrix.mul_assoc,pow_succ]

def tailPart (J : Matrix F X ℂ) (U : Sq F) := U*J - J*block J U
def tune (J : Matrix F X ℂ) (U : Sq F) (z : ℂ) :=
  driver J U + z • (1-mirror J)

theorem shift (s : Calibrated J U E p K) (z : ℂ) :
    tune J U z * J = driver J U * J ∧
    tune J U z ^ 2 * J = J * loss (block J U) - z • (tailPart J U + tailPart J U) := by
  have one : tune J U z * J = driver J U * J := by
    simp [tune,Matrix.add_mul,Matrix.smul_mul,Matrix.sub_mul,(ready s.iso).1]
  refine ⟨one,?_⟩
  rw [sq,Matrix.mul_assoc,one,tune,Matrix.add_mul,← Matrix.mul_assoc,← sq,
    square s,Matrix.smul_mul,(anchor s).1,Matrix.mul_sub,Matrix.sub_mul,
    Matrix.one_mul,(ready s.iso).1,sub_self]
  have t : (1-mirror J) * (U*J) = tailPart J U + tailPart J U := by
    simp only [mirror,tailPart,block,Matrix.sub_mul,Matrix.add_mul,Matrix.one_mul,Matrix.mul_assoc]
    abel
  rw [t,zero_sub,smul_neg,sub_eq_add_neg]

theorem chosen (s : Calibrated J U E p K) (h : tailPart J U ≠ 0) (z : ℂ) :
    tune J U z ^ 2 * J = J * loss (block J U) ↔ z = 0 := by
  rw [(shift s z).2,sub_eq_self,smul_eq_zero]
  have n : tailPart J U + tailPart J U ≠ 0 := by
    rw [← two_smul ℂ]
    exact smul_ne_zero (by norm_num) h
  exact or_iff_left n

end FixedFlow

#print axioms FixedFlow.legal
#print axioms FixedFlow.anchor
#print axioms FixedFlow.square
#print axioms FixedFlow.evolve
#print axioms FixedFlow.force
#print axioms FixedFlow.shift
#print axioms FixedFlow.chosen
