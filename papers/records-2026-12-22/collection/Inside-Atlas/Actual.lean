import ReturnRoute
noncomputable section
open InsideKernel.Reconstruction (QuantumWeb)
open Matrix QuietLift LocalMeter PathTime ConeOrbit FarRead
open LoopMap WordBasis Tags CrossTest FreeTick Directed
namespace Actual
variable {M L I R : Type*} [Monoid M] [StarMul M]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {K : Kit M L I R} {w x y : M}
    {i j : I} {U X Y : Sq (Fin n)}

def changes (U X Y : Sq (Fin n)) :=
  ∃ o : Vec (Fin n), o ≠ 0 ∧ look Y (U*(X*o)) ≠ look Y (U*o)

theorem ext (A B : Sq (Fin n)) (e : ∀ o : Vec (Fin n), look A o = look B o) : A=B := by
  apply Matrix.ext_iff_dotProduct_mulVec_of_complex.mpr
  intro x
  let o : Vec (Fin n) := Matrix.of fun i _ => x i
  simpa [look,o,Matrix.mul_apply,dotProduct,Matrix.mulVec] using e o

theorem physical (u : legal U) (a : legal X) :
    changes U X Y ↔ act U X * Y ≠ Y * act U X := by
  let Z := act U X
  have t : legal Z := combine (combine u a) (back u)
  have actual (o : Vec (Fin n)) : look Y (U*(X*o)) = look (Zᴴ*(Y*Z)) (U*o) := by
    have q : U*(X*o)=Z*(U*o) := by
      unfold Z act
      rw [Matrix.mul_assoc (U*X),← Matrix.mul_assoc Uᴴ,u.1,Matrix.one_mul,Matrix.mul_assoc]
    rw [q]
    simp only [look,conjTranspose_mul,Matrix.mul_assoc]
  constructor
  · rintro ⟨o,_,p⟩ e
    apply p
    change Z*Y=Y*Z at e
    rw [actual,← e,← Matrix.mul_assoc,t.1,Matrix.one_mul]
  · intro z
    by_contra bad
    unfold changes at bad
    push Not at bad
    have e : Zᴴ*(Y*Z)=Y := by
      apply Actual.ext
      intro v
      by_cases l : Uᴴ*v=0
      · have r := congrArg (fun a : Vec (Fin n) => U*a) l
        change U*(Uᴴ*v)=U*(0 : Vec (Fin n)) at r
        rw [← Matrix.mul_assoc,u.2,Matrix.one_mul,Matrix.mul_zero] at r
        simp [r,look]
      · have p := bad (Uᴴ*v) l
        rw [actual,← Matrix.mul_assoc U Uᴴ,u.2,Matrix.one_mul] at p
        exact p
    have r := congrArg (fun a => Z*a) e
    change Z*(Zᴴ*(Y*Z))=Z*Y at r
    rw [← Matrix.mul_assoc,t.2,Matrix.one_mul] at r
    exact z r.symm

variable (h : Shows f Q) (l : turns f w)
include h l

theorem spontaneous (a : turns f x) (y : M) (k : ℕ) :
    changes (Q.act w ^ k) (Q.act x) (Q.act y) ↔ clash f (fly w x k) y := by
  rw [conflict h,evolve,physical (power (tick h l) k) (tick h a)]

theorem reply {r : ℕ} (a : turns f x) (c : turns f y) (q : ¬clash f x y)
    (p : LagTest.test (FreeTick.echo f w x) r)
    (z : ∃ k, changes (Q.act w ^ k) (Q.act x) (Q.act y)) :
    ∃ d e, 0<d ∧ 0<e ∧ d+e≤r ∧ changes (Q.act w ^ d) (Q.act x) (Q.act y) ∧
      changes (Q.act w ^ e) (Q.act y) (Q.act x) := by
  simp only [spontaneous h l a] at z
  simp only [spontaneous h l a,spontaneous h l c]
  exact RoundTrip.deadline h l p q z

end Actual

#print axioms Actual.ext
#print axioms Actual.physical
#print axioms Actual.spontaneous
#print axioms Actual.reply
