import Motion
import Blind

noncomputable section
open Matrix Fresh InsideKernel.Reconstruction ObserverClosure
namespace Return

variable {I : Type*} [Fintype I] [DecidableEq I]

def amp (e : Matrix I Unit ℂ) (U : Matrix I I ℂ) : ℂ := (eᴴ * U * e) () ()

omit [DecidableEq I] in
theorem mid (e : Matrix I Unit ℂ) (U : Matrix I I ℂ) :
    amp e (U * (e * eᴴ) * U) = (amp e U)^2 := by
  have m : eᴴ * (U * (e * eᴴ) * U) * e = (eᴴ * U * e) * (eᴴ * U * e) := by
    simp only [Matrix.mul_assoc]
  rw [amp, m, Matrix.mul_apply, Fintype.sum_unique, amp, pow_two]

theorem missed (e : Matrix I Unit ℂ) (U : Matrix I I ℂ) :
    amp e (U * (1 - e * eᴴ) * U) = amp e (U^2) - (amp e U)^2 := by
  rw [← mid,Matrix.mul_sub, Matrix.mul_one, Matrix.sub_mul, pow_two]
  simp only [amp,Matrix.mul_sub,Matrix.sub_mul,Matrix.sub_apply]

def score (e : Matrix I Unit ℂ) (U : Matrix I I ℂ) : ℝ :=
  1 + 4*‖amp e U‖^2 - 8*‖amp e (U * (e * eᴴ) * U)‖^2 +
     3*‖amp e (U^2)‖^2 - 5*‖amp e (U * (1 - e * eᴴ) * U)‖^2

theorem identity (e : Matrix I Unit ℂ) (U : Matrix I I ℂ) :
    score e U = Blind.test (amp e U) (amp e (U^2)) := by
  rw [score,missed,mid,Blind.test]
  generalize amp e U = a
  generalize amp e (U^2) = b
  simp only [Complex.sq_norm]
  simp [Complex.normSq_apply,Complex.mul_re,Complex.mul_im,pow_two]
  ring

variable {n : ℕ}

def omega (n : ℕ) : Matrix (Pair n) Unit ℂ :=
  Matrix.of fun i _ => if i.1 = i.2 then amplitude n else 0

def turn (A : Mat n) : Matrix (Pair n) (Pair n) ℂ :=
  Matrix.of fun i j => if i.2 = j.2 then A i.1 j.1 else 0

theorem twice (A : Mat n) : (turn A)^2 = turn (A^2) := by
  ext ⟨i,j⟩ ⟨k,l⟩
  by_cases h : j = l <;>
    simp [turn,pow_two,Matrix.mul_apply,Fintype.sum_prod_type,h]

theorem trace_read (A : Mat n) : amp (omega n) (turn A) = A.trace / n := by
  simp [amp,omega,turn,Matrix.mul_apply,Fintype.sum_prod_type,trace,div_eq_mul_inv,
    Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  simp only [apply_ite (starRingEnd ℂ),map_zero,ite_mul,zero_mul,Finset.sum_ite_eq', Finset.mem_univ,ite_true]
  change star (amplitude n) * A i i * amplitude n = _
  rw [show star (amplitude n) * A i i * amplitude n =
    A i i * (star (amplitude n) * amplitude n) by ring,scale]

theorem from_loop (A : Mat n) :
    score (omega n) (turn A) = Blind.test (A.trace / n) ((A^2).trace / n) := by
  rw [identity, twice,trace_read,trace_read]

end Return

#print axioms Return.mid
#print axioms Return.missed
#print axioms Return.identity
#print axioms Return.twice
#print axioms Return.trace_read
#print axioms Return.from_loop
