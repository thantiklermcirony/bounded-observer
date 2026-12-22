import Diagrams
noncomputable section
open Matrix Fresh Reuse NormedSpace
namespace ContinuousPair

variable {n : ℕ} {Z X : Type*} [Fintype Z] [DecidableEq Z] [Fintype X] [DecidableEq X]
abbrev BasisRow (n : ℕ) (Z : Type*) := Pair n × (Fin n × Z)
abbrev Local (n : ℕ) (Z : Type*) := Matrix (BasisRow n Z) (BasisRow n Z) ℂ

def S (n : ℕ) (Z : Type*) [DecidableEq Z] : Local n Z :=
  Matrix.of fun r c => if ((r.2.1,r.1.2),r.1.1,r.2.2) = c then 1 else 0

def P (n : ℕ) (Z : Type*) [DecidableEq Z] : Local n Z :=
  Matrix.of fun r c => if r.1.2 = r.2.1 ∧ c.1.2 = c.2.1 ∧ r.1.1 = c.1.1 ∧ r.2.2 = c.2.2
    then (n : ℂ)⁻¹ else 0

omit [Fintype X] [DecidableEq X] in
theorem perm (B : Reuse.Out n Z X) : S n Z * B = exchange B := by
  ext i j
  simp [S,Matrix.mul_apply]
  rfl

omit [Fintype X] [DecidableEq X] in
theorem test (B : Reuse.Out n Z X) : P n Z * B = orig B := by
  ext ⟨⟨i,j⟩,l,z⟩ x
  change (P n Z * B) ((i,j),l,z) x =
    (SwapRead.join (singlet (amplitude n) (exchange B))) ((i,j),l,z) x
  have e (r t w : Fin n) (s : Z) : exchange B ((r,t),w,s) x = B ((w,t),r,s) x := rfl
  by_cases h : j = l
  · simp [P,Matrix.mul_apply,Fintype.sum_prod_type,h,ite_and,SwapRead.join,
      singlet,e,Finset.mul_sum,← mul_assoc]
    apply Finset.sum_congr rfl
    intro k _
    rw [mul_comm (amplitude n),show (starRingEnd ℂ) (amplitude n) * amplitude n =
      (n : ℂ)⁻¹ from scale n]
  · simp [P,Matrix.mul_apply,h,SwapRead.join]

def Q (n : ℕ) (Z : Type*) [DecidableEq Z] [Fintype Z] : Local n Z :=
  S n Z * P n Z * S n Z

omit [Fintype X] [DecidableEq X] in
theorem other (B : Reuse.Out n Z X) : Q n Z * B = cross B := by
  rw [Q,Matrix.mul_assoc,Matrix.mul_assoc,perm,test,perm]
  rfl

def K (n : ℕ) (Z : Type*) [Fintype Z] [DecidableEq Z] : Local n Z :=
  P n Z + Q n Z - 1

omit [Fintype X] [DecidableEq X] in
theorem reduce (hn : 0 < n) (A : Reuse.In n Z X) :
    K n Z * put A = (n : ℂ)⁻¹ • exchange (put A) ∧
    K n Z * exchange (put A) = (n : ℂ)⁻¹ • put A := by
  obtain ⟨u,v,c,f⟩ := blocks hn A
  simp only [K,Matrix.sub_mul,Matrix.add_mul,Matrix.one_mul,test,other,u,v,c,f]
  simp

theorem clean (n : ℕ) (Z : Type*) [Fintype Z] [DecidableEq Z] :
    (S n Z)ᴴ = S n Z ∧ S n Z * S n Z = 1 ∧ (K n Z)ᴴ = K n Z := by
  have s : (S n Z)ᴴ = S n Z := by
    ext ⟨⟨i,j⟩,l,z⟩ ⟨⟨u,v⟩,m,w⟩
    simp [S,eq_comm,and_comm,and_left_comm,and_assoc]
  have ss : S n Z * S n Z = 1 := by
    have d := perm (1 : Local n Z)
    rw [Matrix.mul_one] at d
    rw [perm, d,back]
  have p : (P n Z)ᴴ = P n Z := by
    ext ⟨⟨i,j⟩,l,z⟩ ⟨⟨u,v⟩,m,w⟩
    simp [P,eq_comm,and_comm,and_left_comm,and_assoc]
    split <;> simp
  refine ⟨s,ss,?_⟩
  simp [K,Q,conjTranspose_mul,p,s,Matrix.mul_assoc]

def drive (n : ℕ) (Z : Type*) [Fintype Z] [DecidableEq Z] :=
  fromBlocks (0 : Local n Z) (K n Z) (K n Z) (0 : Local n Z)
def control (n : ℕ) (Z : Type*) [DecidableEq Z] :=
  fromBlocks (1 : Local n Z) (0 : Local n Z) (0 : Local n Z) (S n Z)
def flip (X : Type*) [DecidableEq X] :=
  fromBlocks (0 : Matrix X X ℂ) (1 : Matrix X X ℂ) (1 : Matrix X X ℂ) (0 : Matrix X X ℂ)
def both (A : Reuse.In n Z X) :=
  fromBlocks (put A) (0 : Reuse.Out n Z X) (0 : Reuse.Out n Z X) (put A)

theorem legal (n : ℕ) (Z : Type*) [Fintype Z] [DecidableEq Z] :
    (drive n Z)ᴴ = drive n Z ∧ (control n Z)ᴴ = control n Z ∧
    control n Z * control n Z = 1 := by
  obtain ⟨s,t,h⟩ := clean n Z
  simp [drive,control,fromBlocks_conjTranspose,s,t,h,fromBlocks_multiply,fromBlocks_one]

theorem exact_drive (hn : 0 < n) (A : Reuse.In n Z X) :
    drive n Z * (control n Z * both A) =
      (control n Z * both A) * ((n : ℂ)⁻¹ • flip X) := by
  obtain ⟨u,v⟩ := reduce hn A
  simp [drive,control,both,flip,fromBlocks_multiply,perm,fromBlocks_smul,
    u,v,Matrix.mul_smul]

/-- For all times, the full drive and controlled exchange reduce to
the pointer flip scaled by the inverse size. The input is untouched. -/
theorem pointer (hn : 0 < n) (A : Reuse.In n Z X) (z : ℂ) :
    control n Z * (exp (z • drive n Z) * (control n Z * both A)) =
      both A * exp ((z/(n : ℂ)) • flip X) := by
  have u := (legal n Z).2.2
  rw [Motion.propagate _ _ _ (exact_drive hn A),← Matrix.mul_assoc,
      ← Matrix.mul_assoc,u,Matrix.one_mul,smul_smul,div_eq_mul_inv]

end ContinuousPair

#print axioms ContinuousPair.perm
#print axioms ContinuousPair.test
#print axioms ContinuousPair.other
#print axioms ContinuousPair.reduce
#print axioms ContinuousPair.clean
#print axioms ContinuousPair.legal
#print axioms ContinuousPair.exact_drive
#print axioms ContinuousPair.pointer
