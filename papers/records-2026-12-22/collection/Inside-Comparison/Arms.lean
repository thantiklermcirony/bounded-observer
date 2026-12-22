import Cycle
noncomputable section
open Matrix Motion NormedSpace
namespace Compare

variable {H K X : Type*}
abbrev Device (H K : Type*) := H ⊕ K ⊕ K

def gen (n m : ℕ) (B : Matrix H H ℂ) (A : Matrix K K ℂ) (J : Matrix K H ℂ) :
    Matrix (Device H K) (Device H K) ℂ :=
  fromBlocks B
    (fromCols ((n : ℂ)⁻¹ • Jᴴ) ((m : ℂ)⁻¹ • Jᴴ))
    (fromRows ((n : ℂ)⁻¹ • J) ((m : ℂ)⁻¹ • J))
    (fromBlocks A 0 0 A)

def dark (n m : ℕ) (H K : Type*) [DecidableEq K] :
    Matrix K (Device H K) ℂ :=
  fromCols 0 (fromCols ((n : ℂ) • (1 : Matrix K K ℂ)) ((-(m : ℂ)) • 1))

def blank (K : Type*) (Y : Matrix H X ℂ) : Matrix (Device H K) X ℂ :=
  fromRows Y (fromRows 0 0)

variable {n m : ℕ} (hn : 0 < n) (hm : 0 < m)
variable (B : Matrix H H ℂ) (A : Matrix K K ℂ) (J : Matrix K H ℂ)

theorem hermitian (n m : ℕ) (b : Bᴴ = B) (a : Aᴴ = A) :
    (gen n m B A J)ᴴ = gen n m B A J := by
  have f (i j : H) : star (B j i) = B i j := congrArg (fun R => R i j) b
  have g (i j : K) : star (A j i) = A i j := congrArg (fun R => R i j) a
  ext (i|i|i) (j|j|j) <;> simp [gen,conjTranspose_apply,f,g]

variable [Fintype H] [Fintype K] [DecidableEq K]

include hn hm in
theorem decouple :
    dark n m H K * gen n m B A J = A * dark n m H K := by
  have h : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  have k : (m : ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  simp [dark,gen,fromCols_mul_fromBlocks,fromCols_mul_fromRows,mul_fromCols,
    Matrix.smul_mul,Matrix.mul_smul,smul_smul,h,k]

include hn hm in
theorem silent [DecidableEq H] (z : ℂ) (Y : Matrix (Device H K) X ℂ)
    (e : dark n m H K * Y = 0) :
    dark n m H K * (exp (z • gen n m B A J) * Y) = 0 := by
  have r := Motion.propagate A _ _ (decouple hn hm B A J).symm z
  rw [← Matrix.mul_assoc,← r, Matrix.mul_assoc,e,Matrix.mul_zero]

theorem start (n m : ℕ) (Y : Matrix H X ℂ) :
    dark n m H K * blank K Y = 0 := by
  simp [blank,dark,fromCols_mul_fromRows]

theorem ratio (n m : ℕ) (U : Matrix H X ℂ) (L R : Matrix K X ℂ)
    (h : dark n m H K * fromRows U (fromRows L R) = 0) :
    (n : ℂ) • L = (m : ℂ) • R := by
  simpa [dark,fromCols_mul_fromRows,Matrix.smul_mul,neg_smul,← sub_eq_add_neg,
    sub_eq_zero] using h

end Compare

#print axioms Compare.hermitian
#print axioms Compare.decouple
#print axioms Compare.silent
#print axioms Compare.start
#print axioms Compare.ratio
