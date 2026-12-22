import Arms
noncomputable section
open Matrix Motion NormedSpace ContinuousPair Fresh
open scoped Kronecker
namespace Physical
variable {n m : ℕ}
abbrev Row (n : ℕ) := BasisRow n Unit
abbrev Sq (H : Type*) := Matrix H H ℂ

def gain (n : ℕ) := S n Unit * K n Unit

theorem legalGain (n : ℕ) : (gain n)ᴴ = gain n := by
  obtain ⟨e,l,r⟩ := clean n Unit
  rw [gain,conjTranspose_mul,e,r,K,Q,Matrix.sub_mul,Matrix.mul_sub,
    Matrix.add_mul,Matrix.mul_add,Matrix.one_mul,Matrix.mul_one,
    Matrix.mul_assoc (S n Unit * P n Unit),l,Matrix.mul_one,
    ← Matrix.mul_assoc (S n Unit) (S n Unit * P n Unit),
    ← Matrix.mul_assoc (S n Unit) (S n Unit),l,Matrix.one_mul,add_comm]

variable {I J : Type}

def place (U V : Reuse.In n Unit I) : Matrix (Row n) I ℂ :=
  Reuse.put U + Reuse.exchange (Reuse.put V)

theorem eigen (hn : 0 < n) (U V : Reuse.In n Unit I) :
    gain n * place U V = (n : ℂ)⁻¹ • place U V := by
  rw [gain,place,Matrix.mul_assoc,Matrix.mul_add,
    (ContinuousPair.reduce hn U).1,
    (ContinuousPair.reduce hn V).2, Matrix.mul_add,Matrix.mul_smul,Matrix.mul_smul,perm,perm,Reuse.back,smul_add]

variable {H K : Type}
open Compare
def idle (B : Sq H) (A : Sq K) : Sq (Device H K) :=
  fromBlocks B 0 0 (fromBlocks A 0 0 A)
def leftGate (D : Matrix K H ℂ) : Sq (Device H K) :=
  fromBlocks 0 (fromCols Dᴴ 0) (fromRows D 0) 0
def rightGate (D : Matrix K H ℂ) : Sq (Device H K) :=
  fromBlocks 0 (fromCols 0 Dᴴ) (fromRows 0 D) 0

def system (n m : ℕ) (B : Sq H) (A : Sq K) (D : Matrix K H ℂ) :=
  ((1 : Sq (Row n)) ⊗ₖ (1 : Sq (Row m))) ⊗ₖ idle B A +
  (gain n ⊗ₖ (1 : Sq (Row m))) ⊗ₖ leftGate D +
  ((1 : Sq (Row n)) ⊗ₖ gain m) ⊗ₖ rightGate D

theorem pieces (n m : ℕ) (B : Sq H) (A : Sq K) (D : Matrix K H ℂ) :
    idle B A + (n : ℂ)⁻¹ • leftGate D + (m : ℂ)⁻¹ • rightGate D = gen n m B A D := by
  ext (i|i|i) (j|j|j) <;> simp [idle,leftGate,rightGate,gen]

theorem legal (n m : ℕ) (B : Sq H) (A : Sq K) (D : Matrix K H ℂ)
    (b : Bᴴ = B) (a : Aᴴ = A) : (system n m B A D)ᴴ = system n m B A D := by
  have i : (idle B A)ᴴ = idle B A := by simp [idle,fromBlocks_conjTranspose,b,a]
  have l : (leftGate D)ᴴ = leftGate D := by
    ext (p|p|p) (q|q|q) <;> simp [leftGate,conjTranspose_apply]
  have r : (rightGate D)ᴴ = rightGate D := by
    ext (p|p|p) (q|q|q) <;> simp [rightGate,conjTranspose_apply]
  simp only [system,conjTranspose_add,conjTranspose_kronecker,conjTranspose_one,
    legalGain,i,l,r]

variable [Fintype H] [Fintype K] [DecidableEq H] [DecidableEq K]
variable (B : Sq H) (A : Sq K) (D : Matrix K H ℂ)
variable (U V : Reuse.In n Unit I) (W Y : Reuse.In m Unit J)

theorem reduce (hn : 0 < n) (hm : 0 < m) :
    let R := place U V ⊗ₖ place W Y
    system n m B A D * (R ⊗ₖ (1 : Sq (Device H K))) = R ⊗ₖ gen n m B A D := by
  dsimp only
  rw [← pieces]
  simp only [system,Matrix.add_mul,← mul_kronecker_mul,Matrix.mul_one,Matrix.one_mul,
    eigen hn,eigen hm,smul_kronecker,kronecker_add,kronecker_smul]

set_option synthInstance.maxSize 4096 in
set_option maxHeartbeats 800000 in
theorem run [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]
    (hn : 0 < n) (hm : 0 < m) (z : ℂ) :
    let R := place U V ⊗ₖ place W Y
    exp (z • system n m B A D) * (R ⊗ₖ (1 : Sq (Device H K))) =
      (R ⊗ₖ (1 : Sq (Device H K))) *
        exp (z • ((1 : Sq (I × J)) ⊗ₖ gen n m B A D)) := by
  dsimp only
  apply Motion.propagate
  rw [reduce B A D U V W Y hn hm,← mul_kronecker_mul,Matrix.mul_one,Matrix.one_mul]

end Physical

#print axioms Physical.legalGain
#print axioms Physical.eigen
#print axioms Physical.pieces
#print axioms Physical.legal
#print axioms Physical.reduce
#print axioms Physical.run
