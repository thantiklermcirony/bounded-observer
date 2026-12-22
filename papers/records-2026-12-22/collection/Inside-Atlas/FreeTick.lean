import Directed
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags CrossTest
open scoped ComplexOrder
namespace FreeTick

variable {M : Type*} [Monoid M] [StarMul M]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {w x y : M} {r : ℕ}

def fly (w x : M) : ℕ → M
  | 0 => x
  | k+1 => push w (fly w x k)

def echo (f : M → ℂ) (w x : M) (k : ℕ) := f (star x * fly w x k)

def recurs (Q : QuantumWeb M n) (w x : M) (r : ℕ) :=
  ∃ c : Fin r → ℂ, Q.act (fly w x r) = ∑ j, c j • Q.act (fly w x j.val)

theorem add (w x : M) (k l : ℕ) : fly w x (k+l) = fly w (fly w x k) l := by
  induction l with
  | zero => rfl
  | succ l ih => rw [← Nat.add_assoc,fly,ih,fly]

theorem evolve (Q : QuantumWeb M n) (w x : M) (k : ℕ) :
    Q.act (fly w x k) = act (Q.act w ^ k) (Q.act x) := by
  induction k with
  | zero => simp [fly,act]
  | succ k ih => rw [fly,image,ih,compose,pow_succ']

variable (h : Shows f Q) (l : turns f w)
include h l

theorem slide (x y : M) (k : ℕ) :
    clash f (fly w x k) (fly w y k) ↔ clash f x y := by
  have u := power (tick h l) k
  rw [conflict h,conflict h,evolve,evolve,ne_eq,moveAcross u,compose,u.1]
  simp [act]

theorem shifted (x y : M) (k : ℕ) :
    f (star (fly w x k) * fly w y k) = f (star x*y) := by
  have u := power (tick h l) k
  rw [← h,← h,map_mul,map_mul,Q.echo,Q.echo,evolve,evolve,act,act,
    conjTranspose_mul,conjTranspose_mul,conjTranspose_conjTranspose]
  simp only [Matrix.mul_assoc]
  rw [← Matrix.mul_assoc (Q.act w ^ k)ᴴ, u.1,Matrix.one_mul,Matrix.trace_mul_comm]
  simp only [Matrix.mul_assoc,u.1,Matrix.mul_one]

theorem entry (x : M) (k m : ℕ) :
    LagTest.gram (echo f w x) k m =
      trace ((Q.act (fly w x k))ᴴ * Q.act (fly w x m)) := by
  rw [LagTest.gram]
  split
  next a =>
    rw [← Q.echo,← map_mul,h]
    have t := shifted h l x (fly w x (m-k)) k
    rw [← FreeTick.add,Nat.sub_add_cancel a] at t
    exact t.symm
  next a =>
    have t := shifted h l x (fly w x (k-m)) m
    rw [← FreeTick.add,Nat.sub_add_cancel (by omega),← h,← h,map_mul,Q.echo] at t
    rw [echo,← h,← t,← trace_conjTranspose,conjTranspose_mul,conjTranspose_conjTranspose]

theorem criterion (x : M) (r : ℕ) :
    LagTest.test (echo f w x) r ↔ recurs Q w x r := by
  constructor
  · rintro ⟨c,e⟩
    let z := Q.act (fly w x r) - ∑ j, c j • Q.act (fly w x j.val)
    have a (k : ℕ) (u : k ≤ r) : trace ((Q.act (fly w x k))ᴴ*z) = 0 := by
      have g := e k u
      simp only [entry h l] at g
      simp only [z,Matrix.mul_sub,Matrix.mul_sum,Matrix.mul_smul,Matrix.trace_sub,
        Matrix.trace_sum,Matrix.trace_smul,smul_eq_mul]
      exact sub_eq_zero.mpr g
    have j : trace (zᴴ*z) = 0 := by
      conv_lhs => arg 1;lhs;arg 1;unfold z
      rw [conjTranspose_sub,Matrix.sub_mul,Matrix.trace_sub,a r le_rfl,
        conjTranspose_sum,Matrix.sum_mul,Matrix.trace_sum]
      simp only [conjTranspose_smul,Matrix.smul_mul,Matrix.trace_smul,a _ (Fin.isLt _).le,
        smul_zero,Finset.sum_const_zero,sub_zero]
    exact ⟨c,sub_eq_zero.mp (Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp j)⟩
  · rintro ⟨c,e⟩
    refine ⟨c,fun k _ => ?_⟩
    simp only [entry h l,e,Matrix.mul_sum,Matrix.mul_smul,Matrix.trace_sum,
      Matrix.trace_smul,smul_eq_mul]

end FreeTick

#print axioms FreeTick.add
#print axioms FreeTick.evolve
#print axioms FreeTick.slide
#print axioms FreeTick.shifted
#print axioms FreeTick.entry
#print axioms FreeTick.criterion
