import TwoLabs
noncomputable section
open Matrix QuietLift PortMoment PairMotion LocalMeter TwoLabs
open scoped Kronecker
namespace RemoteRead
variable {F G X : Type*} [Fintype F] [Fintype G] [Fintype X]
  [DecidableEq F] [DecidableEq G] [DecidableEq X]

def plus : Sq Bool := fun _ _ => 1/2
theorem projection : Meter plus := by
  constructor
  · ext i j
    simp [plus]
  · ext i j
    norm_num [plus,Matrix.mul_apply]

theorem responses (i : Bool) :
    ((1 : Sq Bool) ⊗ₖ plus)*prep i true = prep i true ∧
    ((1 : Sq Bool) ⊗ₖ plus)*prep i false = 0 := by
  constructor <;> ext ⟨j,k⟩ u <;> cases i <;> cases j <;> cases k <;>
    norm_num [Matrix.mul_apply,Fintype.sum_prod_type,prep,plus,Matrix.one_apply]

def receiver (F : Type*) [DecidableEq F] (L : Matrix G Bool ℂ) : Sq (F × G) :=
  (1 : Sq F) ⊗ₖ ((L * plus)*Lᴴ)

variable {R : Matrix F Bool ℂ} {L : Matrix G Bool ℂ}

omit [DecidableEq G] in
theorem measure (R : Matrix F Bool ℂ) (l : Lᴴ * L = 1) :
    accepts (R ⊗ₖ L) (receiver F L) := by
  have b : ((L*plus)*Lᴴ)*L=L*plus := by rw [Matrix.mul_assoc,l,Matrix.mul_one]
  have u : receiver F L * (R ⊗ₖ L) =
      (R ⊗ₖ L)*((1 : Sq Bool) ⊗ₖ plus) := by
    rw [receiver,← mul_kronecker_mul,← mul_kronecker_mul,Matrix.one_mul,Matrix.mul_one,b]
  refine ⟨⟨?_,?_⟩,?_,?_⟩
  · rw [receiver,conjTranspose_kronecker,conjTranspose_one,conjTranspose_mul,
      conjTranspose_mul,conjTranspose_conjTranspose,projection.herm,Matrix.mul_assoc]
  · rw [receiver,← mul_kronecker_mul,Matrix.one_mul,← Matrix.mul_assoc,
      ← Matrix.mul_assoc _ L plus,b,Matrix.mul_assoc L plus,projection.idem]
  · intro i
    rw [← Matrix.mul_assoc,u,Matrix.mul_assoc,(responses i).1]
  · intro i
    rw [← Matrix.mul_assoc,u,Matrix.mul_assoc,(responses i).2,Matrix.mul_zero]

def pulled (W P : Sq X) := (W^2)ᴴ * P * W^2

theorem pull (W P : Sq X) (h : Meter P) (M : Matrix X Space ℂ) (i : Bool) :
    readout P W M i =
      dot (prep i true) ((Mᴴ * (pulled W P * M))*prep i true)/2 := by
  simp only [readout,dot,conjTranspose_mul,h.herm,pulled,Matrix.mul_assoc]
  rw [← Matrix.mul_assoc P P,h.idem]

theorem isolate (B : Sq Bool) :
    dot (prep false true) (((1:Sq Bool) ⊗ₖ B)*prep false true) =
    dot (prep true true) (((1:Sq Bool) ⊗ₖ B)*prep true true) := by
  simp [dot,Matrix.mul_apply,Fintype.sum_prod_type,prep,Matrix.one_apply]

theorem silent {W : Sq (F × G)} (r : Rᴴ*R=1) (l : Lᴴ*L=1)
    (h : ∃ B : Sq G, pulled W (receiver F L) = (1 : Sq F) ⊗ₖ B) :
    readout (receiver F L) W (R ⊗ₖ L) false =
    readout (receiver F L) W (R ⊗ₖ L) true := by
  obtain ⟨B,b⟩ := h
  have e := (measure R l).1
  rw [pull _ _ e,pull _ _ e,b,conjTranspose_kronecker,← mul_kronecker_mul,
    Matrix.one_mul,← mul_kronecker_mul,r,isolate]


def advantage (a b : ℝ) := low a b + high a b - 1
def contrast (M : Matrix X Space ℂ) (W P : Sq X) :=
  readout P W M true - readout P W M false

def outside {F G : Type*} [Fintype F] [Fintype G] [DecidableEq F] [DecidableEq G]
    (W : Sq (F × G)) (L : Matrix G Bool ℂ) : Prop :=
    ¬ ∃ B : Sq G, pulled W (receiver F L) = (1:Sq F) ⊗ₖ B

theorem loud {J : Matrix (F × G) X ℂ} {W : Sq (F × G)} {D : Matrix X Space ℂ}
    {a b : ℝ} (s : Returns J W) (e : Band (block J W) D a b)
    (r : Rᴴ*R=1) (l : Lᴴ*L=1) (shape : J*D = R ⊗ₖ L) (q : 0 < advantage a b) :
    advantage a b ≤ contrast (R ⊗ₖ L) W (receiver F L) ∧ outside W L := by
  have u : accepts (J*D) (receiver F L) := by rw [shape];exact measure R l
  have p := detect s e u
  rw [shape] at p
  have t : advantage a b ≤ contrast (R ⊗ₖ L) W (receiver F L) := by
    unfold advantage contrast
    linarith [p.1,p.2]
  refine ⟨t,fun h => ?_⟩
  unfold contrast at t
  rw [silent r l h,sub_self] at t
  exact (not_le_of_gt q) t

end RemoteRead
#print axioms RemoteRead.projection
#print axioms RemoteRead.responses
#print axioms RemoteRead.measure
#print axioms RemoteRead.pull
#print axioms RemoteRead.isolate
#print axioms RemoteRead.silent
#print axioms RemoteRead.loud
