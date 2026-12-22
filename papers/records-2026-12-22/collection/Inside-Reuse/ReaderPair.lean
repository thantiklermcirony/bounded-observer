import WholeSign
import PathTime
import Copies
noncomputable section
open Matrix QuietLift PortMoment LocalMeter PairMotion TwoLabs RemoteRead ReadBack ReturnTest
open scoped Kronecker
namespace ReaderPair

def same : Matrix Space Bool ℂ := fun i j => if i=(j,j) then 1 else 0

theorem united : sameᴴ * same = 1 := by
  ext i j
  cases i <;> cases j <;> norm_num [same,Matrix.mul_apply,Fintype.sum_prod_type]

theorem compress (a b : ℝ) : chart a b * same = same * modes (a*b) := by
  rw [TwoLabs.diag]
  ext ⟨i,j⟩ k
  rw [modes,Matrix.diagonal_mul,Matrix.mul_diagonal]
  cases i <;> cases j <;> cases k <;> simp [same,level]

structure Lab where
  X : Type
  F : Type
  [fx : Fintype X]
  [ff : Fintype F]
  [dx : DecidableEq X]
  [df : DecidableEq F]
  J : Matrix F X ℂ
  U : Sq F
  D : Matrix X Bool ℂ
  a : ℝ
  iso : Jᴴ * J = 1
  herm : Uᴴ = U
  invol : U * U = 1
  code : Dᴴ * D = 1
  band : block J U * D = D * modes a

attribute [instance] Lab.fx Lab.ff Lab.dx Lab.df

variable (p q : Lab)
def encode := p.J * p.D
def mix := step (p.J ⊗ₖ q.J) (p.U ⊗ₖ q.U)
def separate := step p.J p.U ⊗ₖ step q.J q.U

theorem encoded : (encode p)ᴴ * encode p = 1 := by
  rw [encode,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc p.Jᴴ p.J,p.iso,
    Matrix.one_mul,p.code]

theorem base : block (p.J ⊗ₖ q.J) (p.U ⊗ₖ q.U) = block p.J p.U ⊗ₖ block q.J q.U := by
  rw [← once,parallel,once,once]

theorem productBand : Band (block (p.J ⊗ₖ q.J) (p.U ⊗ₖ q.U)) (p.D ⊗ₖ q.D) p.a q.a := by
  constructor
  · rw [conjTranspose_kronecker,← mul_kronecker_mul,p.code,q.code,one_kronecker_one]
  · rw [base,← mul_kronecker_mul,p.band,q.band,mul_kronecker_mul,chart]

def join : Lab where
  X := p.X × q.X
  F := p.F × q.F
  J := p.J ⊗ₖ q.J
  U := p.U ⊗ₖ q.U
  D := (p.D ⊗ₖ q.D) * same
  a := p.a * q.a
  iso := by rw [conjTranspose_kronecker,← mul_kronecker_mul,p.iso,q.iso,one_kronecker_one]
  herm := by rw [conjTranspose_kronecker,p.herm,q.herm]
  invol := by rw [← mul_kronecker_mul,p.invol,q.invol,one_kronecker_one]
  code := by rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (p.D ⊗ₖ q.D)ᴴ,
    (productBand p q).iso,Matrix.one_mul,united]
  band := by rw [← Matrix.mul_assoc,(productBand p q).action,Matrix.mul_assoc,
    compress,Matrix.mul_assoc]

def copies : ℕ → Lab
  | 0 => p
  | n+1 => join (copies n) p

theorem powers (n : ℕ) : (copies p n).a = p.a^(n+1) := by
  induction n with
  | zero => simp [copies]
  | succ n ih =>
    rw [copies]
    change (copies p n).a * p.a = p.a^(n+1+1)
    rw [ih,pow_succ _ (n+1)]

theorem equalFirst :
    recordAt (p.J ⊗ₖ q.J) (separate p q) 1 = recordAt (p.J ⊗ₖ q.J) (mix p q) 1 := by
  have t := (TwoRotors.reflect (join p q).iso (join p q).herm (join p q).invol).2
  rw [separate,parallel,once,once,once,(TwoRotors.reflect p.iso p.herm p.invol).2,
    (TwoRotors.reflect q.iso q.herm q.invol).2,← base]
  exact t.symm

theorem globalStep : Returns (p.J ⊗ₖ q.J) (mix p q) ∧
    Band (block (p.J ⊗ₖ q.J) (mix p q)) (p.D ⊗ₖ q.D) p.a q.a := by
  have s := TwoRotors.reflect (join p q).iso (join p q).herm (join p q).invol
  change Returns (join p q).J (step (join p q).J (join p q).U) ∧
    Band (block (join p q).J (step (join p q).J (join p q).U)) _ _ _
  rw [s.2]
  exact ⟨s.1,productBand p q⟩

end ReaderPair
#print axioms ReaderPair.united
#print axioms ReaderPair.compress
#print axioms ReaderPair.encoded
#print axioms ReaderPair.base
#print axioms ReaderPair.productBand
#print axioms ReaderPair.powers
#print axioms ReaderPair.equalFirst
#print axioms ReaderPair.globalStep
