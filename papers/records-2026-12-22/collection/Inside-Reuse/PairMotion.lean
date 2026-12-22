import SignalLaw
noncomputable section
open Matrix QuietLift PortMoment ReturnTest ReadBack
open scoped Kronecker ComplexOrder
namespace PairMotion

variable {X Y F G : Type*} [Fintype X] [Fintype Y] [Fintype F] [Fintype G]
  [DecidableEq X] [DecidableEq Y] [DecidableEq F] [DecidableEq G]

def twice (A : Sq X) := A^2 + A^2 - 1

theorem double (A : Sq X) : poly A 2 = twice A := by
  simp [poly,twice,sq,Matrix.add_mul]

theorem square (A : Sq X) (B : Sq Y) :
    (A ⊗ₖ B)^2 = ((A^2) ⊗ₖ (B^2)) := by rw [sq,sq,sq,mul_kronecker_mul]

theorem difference (A : Sq X) (B : Sq Y) :
    (twice A ⊗ₖ twice B) - twice (A ⊗ₖ B) =
    ((1-A^2) ⊗ₖ (1-B^2)) + ((1-A^2) ⊗ₖ (1-B^2)) := by
  unfold twice
  rw [square,← one_kronecker_one (m:=X) (n:=Y) (α:=ℂ)]
  ext ⟨i,j⟩ ⟨k,l⟩
  simp only [Matrix.sub_apply,Matrix.add_apply,kronecker_apply]
  ring

omit [Fintype X] [Fintype Y] [DecidableEq X] [DecidableEq Y] in
theorem vanish (A : Sq X) (B : Sq Y) :
    A ⊗ₖ B = 0 ↔ A = 0 ∨ B = 0 := by
  constructor
  · intro e
    by_cases h : A = 0
    · exact Or.inl h
    right
    have r : ∃ i j, A i j ≠ 0 := by
      by_contra! t
      exact h (Matrix.ext fun i j => t i j)
    obtain ⟨i,j,g⟩ := r
    ext k l
    have v := congrArg (fun M : Sq (X × Y) => M (i,k) (j,l)) e
    rw [kronecker_apply,Matrix.zero_apply] at v
    exact (mul_eq_zero.mp v).resolve_left g
  · rintro (rfl|rfl)
    · exact zero_kronecker _
    · exact kronecker_zero _

theorem independent (A : Sq X) (B : Sq Y) :
    (twice A ⊗ₖ twice B) = twice (A ⊗ₖ B) ↔ A^2 = 1 ∨ B^2 = 1 := by
  rw [← sub_eq_zero,difference,← two_smul ℂ,smul_eq_zero,
    or_iff_right (by norm_num : (2:ℂ) ≠ 0),vanish,sub_eq_zero,sub_eq_zero]
  exact or_congr eq_comm eq_comm

variable {J : Matrix F X ℂ} {W : Sq F} {L : Matrix G Y ℂ} {V : Sq G}

omit [Fintype X] [Fintype Y] [DecidableEq X] [DecidableEq Y] in
theorem parallel (J : Matrix F X ℂ) (W : Sq F) (L : Matrix G Y ℂ) (V : Sq G)
    (n : ℕ) : recordAt (J ⊗ₖ L) (W ⊗ₖ V) n =
    recordAt J W n ⊗ₖ recordAt L V n := by
  have e : (W ⊗ₖ V)^n = (W^n) ⊗ₖ (V^n) := by
    induction n with
    | zero => simp
    | succ n ih => rw [pow_succ,ih,pow_succ,pow_succ,mul_kronecker_mul]
  rw [recordAt,recordAt,recordAt,e,conjTranspose_kronecker,
    ← mul_kronecker_mul,← mul_kronecker_mul]

structure Returns (J : Matrix F X ℂ) (W : Sq F) : Prop where
  iso : Jᴴ*J = 1
  l : Wᴴ*W = 1
  r : W*Wᴴ = 1
  herm : (block J W)ᴴ = block J W
  fits : gap J W = 0

theorem second (s : Returns J W) : recordAt J W 2 = twice (block J W) := by
  rw [forecast s.iso s.l s.r s.fits,show 2=0+2 by rfl,sequenceOf,sequenceOf,sequenceOf,two,s.herm]
  simp [twice,sq,Matrix.mul_add]

theorem criterion (s : Returns J W) (t : Returns L V) :
    Returns (J ⊗ₖ L) (W ⊗ₖ V) ↔ (block J W)^2 = 1 ∨ (block L V)^2 = 1 := by
  have a : block (J ⊗ₖ L) (W ⊗ₖ V) = block J W ⊗ₖ block L V := by
    rw [← once,parallel,once,once]
  rw [← independent]
  constructor
  · intro h
    have f := second h
    rwa [parallel,second s,second t,a] at f
  · intro f
    refine ⟨?_,?_,?_,?_,?_⟩
    · rw [conjTranspose_kronecker,← mul_kronecker_mul,s.iso,t.iso,one_kronecker_one]
    · rw [conjTranspose_kronecker,← mul_kronecker_mul,s.l,t.l,one_kronecker_one]
    · rw [conjTranspose_kronecker,← mul_kronecker_mul,s.r,t.r,one_kronecker_one]
    · rw [a,conjTranspose_kronecker,s.herm,t.herm]
    · rw [gap,parallel,second s,second t,f,a]
      let B := block J W ⊗ₖ block L V
      have b : Bᴴ = B := by unfold B;rw [conjTranspose_kronecker,s.herm,t.herm]
      change trace (two (twice B) + 1 + 1) - trace (two B ^ 2) = 0
      suffices k : two (twice B) + 1 + 1 = two B ^ 2 by rw [k,sub_self]
      simp only [two,twice,conjTranspose_sub,conjTranspose_add,conjTranspose_one,
        conjTranspose_mul,b,sq,Matrix.mul_add,Matrix.add_mul]
      abel

end PairMotion
#print axioms PairMotion.double
#print axioms PairMotion.square
#print axioms PairMotion.difference
#print axioms PairMotion.vanish
#print axioms PairMotion.independent
#print axioms PairMotion.parallel
#print axioms PairMotion.second
#print axioms PairMotion.criterion
