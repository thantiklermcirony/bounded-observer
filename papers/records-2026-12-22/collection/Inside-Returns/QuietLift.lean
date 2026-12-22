import BranchLaw
noncomputable section
open Matrix
namespace QuietLift

variable {X F : Type*} [Fintype X] [Fintype F]
abbrev Sq (I : Type*) := Matrix I I ℂ
def block (J : Matrix F X ℂ) (U : Sq F) : Sq X := Jᴴ * (U*J)
def pick [DecidableEq X] (i : X) : Sq X := diagonal (fun j => if i=j then 1 else 0)
def amplitudes [DecidableEq X] (p : Matrix Unit X ℂ) := diagonal (p ())

variable [DecidableEq X] [DecidableEq F]
structure Calibrated (J : Matrix F X ℂ) (U : Sq F) (E : X → Sq F)
    (p : Matrix Unit X ℂ) (K : Sq X) : Prop where
  iso : Jᴴ * J = 1
  invol : U * U = 1
  herm : Uᴴ = U
  read : ∀ i, Jᴴ * E i = pick i * Jᴴ
  allInputs : ∀ i, (U*J)ᴴ * E i * (U*J) = diagonal (K i)
  quiet : U * J * pᴴ = J * pᴴ

variable {J : Matrix F X ℂ} {U : Sq F} {E : X → Sq F} {p : Matrix Unit X ℂ} {K : Sq X}

theorem projected (s : Calibrated J U E p K) (i : X) :
    p * (pick i * block J U) = p * diagonal (K i) := by
  have b : p * (U*J)ᴴ = p*Jᴴ := by
    simpa only [conjTranspose_mul,conjTranspose_conjTranspose] using
      congrArg Matrix.conjTranspose s.quiet
  rw [← s.allInputs i,← Matrix.mul_assoc p _ (U*J),← Matrix.mul_assoc p (U*J)ᴴ,
    b,Matrix.mul_assoc p Jᴴ,s.read]
  simp only [block,Matrix.mul_assoc]

theorem intertwine (s : Calibrated J U E p K) :
    amplitudes p * block J U = K * amplitudes p := by
  ext i j
  have t := congrArg (fun L => L () j) (projected s i)
  simp only [amplitudes,diagonal_mul,mul_diagonal]
  simp [pick,Matrix.mul_apply,diagonal_apply] at t
  exact t.trans (mul_comm _ _)

theorem symmetric (s : Calibrated J U E p K) : (block J U)ᴴ = block J U := by
  simp only [block,conjTranspose_mul,s.herm,conjTranspose_conjTranspose,Matrix.mul_assoc]

theorem alone (s : Calibrated J U E p K) (hp : ∀ i, p () i ≠ 0)
    (L : Sq X) (r : amplitudes p * L = K * amplitudes p) : L = block J U := by
  rw [← intertwine s] at r
  ext i j
  have w := congrArg (fun M => M i j) r
  simp only [amplitudes,diagonal_mul] at w
  exact mul_left_cancel₀ (hp i) w

theorem detailed (s : Calibrated J U E p K) (hp : (amplitudes p)ᴴ = amplitudes p) :
    K * (amplitudes p)^2 = (amplitudes p)^2 * Kᴴ := by
  have t := congrArg Matrix.conjTranspose (intertwine s)
  simp only [conjTranspose_mul,hp,symmetric s] at t
  rw [sq,← Matrix.mul_assoc,← intertwine s,Matrix.mul_assoc,t,Matrix.mul_assoc]

end QuietLift

#print axioms QuietLift.projected
#print axioms QuietLift.intertwine
#print axioms QuietLift.symmetric
#print axioms QuietLift.alone
#print axioms QuietLift.detailed
