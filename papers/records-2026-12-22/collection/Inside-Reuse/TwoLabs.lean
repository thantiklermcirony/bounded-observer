import PairMotion
import LocalMeter
noncomputable section
open Matrix QuietLift PortMoment PairMotion LocalMeter
open scoped Kronecker
namespace TwoLabs
abbrev Space := Bool × Bool

def level (a : ℝ) (i : Bool) : ℂ := if i then (a:ℂ) else 1
def modes (a : ℝ) : Sq Bool := diagonal (level a)
def chart (a b : ℝ) : Sq Space := modes a ⊗ₖ modes b
def prep (i s : Bool) : Vec Space := fun x _ =>
  if x.1 = i then (if x.2 && !s then -1 else 1) else 0

theorem norm (i s : Bool) : dot (prep i s) (prep i s) = 2 := by
  cases i <;> cases s <;>
    norm_num [dot,Matrix.mul_apply,Fintype.sum_prod_type,prep]

theorem diag (a b : ℝ) :
    chart a b = diagonal (fun x => level a x.1 * level b x.2) := by
  ext ⟨i,j⟩ ⟨k,l⟩
  by_cases e : i=k <;> by_cases f : j=l <;>
    simp [chart,modes,e,f]

theorem squareDiag (a b : ℝ) :
    twice (chart a b) =
    diagonal (fun x => (level a x.1 * level b x.2)^2 + (level a x.1 * level b x.2)^2 - 1) := by
  rw [twice,diag,sq,diagonal_mul_diagonal]
  ext i j
  by_cases e : i=j <;> simp [e,sq]

theorem remote (a b : ℝ) :
    dot (prep false false) (twice (chart a b)*prep false true) / 2 = 1-b^2 ∧
    dot (prep true true) (twice (chart a b)*prep true true) / 2 = a^2*(1+b^2)-1 := by
  rw [squareDiag]
  constructor <;>
    simp [dot,Matrix.mul_apply,Fintype.sum_prod_type,prep,level,diagonal_apply,
      Complex.mul_re,Complex.mul_im,sq] <;> ring

variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]
  {J : Matrix F X ℂ} {W : Sq F} {D : Matrix X Space ℂ} {P : Sq F} {a b : ℝ}

structure Band (A : Sq X) (D : Matrix X Space ℂ) (a b : ℝ) : Prop where
  iso : Dᴴ * D = 1
  action : A * D = D * chart a b

theorem within (s : Returns J W) (e : Band (block J W) D a b) :
    recordAt (J*D) W 2 = twice (chart a b) := by
  have f : recordAt J W 2 * D = D * twice (chart a b) := by
    rw [second s,twice,twice,Matrix.sub_mul,Matrix.add_mul,Matrix.one_mul,
      Matrix.mul_sub,Matrix.mul_add,Matrix.mul_one,sq,Matrix.mul_assoc,e.action,
      ← Matrix.mul_assoc,e.action,Matrix.mul_assoc,sq]
  rw [recordAt,conjTranspose_mul,← Matrix.mul_assoc (W ^ 2) J D,
    ← Matrix.mul_assoc _ _ D,Matrix.mul_assoc Dᴴ,Matrix.mul_assoc Dᴴ]
  change Dᴴ * (recordAt J W 2 * D) = _
  rw [f,← Matrix.mul_assoc,e.iso,Matrix.one_mul]


def readout (P : Sq F) (W : Sq F) (M : Matrix F Space ℂ) (i : Bool) :=
  let z := W^2*(M*prep i true)
  dot (P*z) (P*z)/2

def accepts (M : Matrix F Space ℂ) (P : Sq F) : Prop :=
  Meter P ∧ (∀ i, P*(M*prep i true) = M*prep i true) ∧
    (∀ i, P*(M*prep i false) = 0)

def low (_a b : ℝ) := (1-b^2)^2
def high (a b : ℝ) := (a^2*(1+b^2)-1)^2

theorem detect (s : Returns J W) (e : Band (block J W) D a b)
    (m : accepts (J*D) P) :
    low a b ≤ 1 - readout P W (J*D) false ∧ high a b ≤ readout P W (J*D) true := by
  let M := J * D
  have j : Mᴴ * M = 1 := by
    rw [show M=J*D from rfl,conjTranspose_mul,Matrix.mul_assoc,
      ← Matrix.mul_assoc Jᴴ J,s.iso,Matrix.one_mul,e.iso]
  have w : (W^2)ᴴ * W^2 = 1 := by
    rw [sq,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ W,s.l,Matrix.one_mul,s.l]
  have q (i k : Bool) : dot (M * prep i k) (M * prep i k) = 2 := by
    rw [LocalMeter.iso j,norm]
  have r (i k : Bool) :
      dot (M*prep i k) (W^2*(M*prep i true)) =
        dot (prep i k) (twice (chart a b)*prep i true) := by
    rw [← within s e,recordAt,dot,dot,conjTranspose_mul]
    simp only [Matrix.mul_assoc,M]
  obtain ⟨h,yes,no⟩ := m
  constructor
  · have g : (1-P)*(M * prep false false) = M * prep false false := by
      rw [Matrix.sub_mul,Matrix.one_mul,show P*(M * prep false false) = 0 from no _,sub_zero]
    have u := LocalMeter.catches (LocalMeter.other h) _ (W^2*(M*prep false true)) (q _ _) g
    rw [r,(remote a b).1,LocalMeter.split h,LocalMeter.iso w,q] at u
    change _ ≤ 1 - dot (P*(W^2*(M*prep false true))) (P*(W^2*(M*prep false true)))/2
    unfold low
    linarith
  · have u := LocalMeter.catches h _ (W^2*(M*prep true true)) (q true true) (yes _)
    rw [r,(remote a b).2] at u
    exact u

end TwoLabs
#print axioms TwoLabs.norm
#print axioms TwoLabs.diag
#print axioms TwoLabs.squareDiag
#print axioms TwoLabs.remote
#print axioms TwoLabs.within
#print axioms TwoLabs.detect
