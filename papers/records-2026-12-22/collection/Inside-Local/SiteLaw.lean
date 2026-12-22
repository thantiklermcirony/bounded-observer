import FiniteRange
noncomputable section
open Matrix QuietLift LocalMeter ReadBack PortMoment ReaderPair TwoLabs PairMotion PhaseTest
open PathTime ConeOrbit LocalCycle TwoCycles FarRead LagTest FiniteRange
namespace SiteLaw
variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]
  {W : Sq F} {J : Matrix F X ℂ} {D : Matrix X Space ℂ} {a b : ℝ}

theorem column (s : Returns J W) (e : Band (block J W) D a b) (i j : Bool) :
    clean W (PhaseTest.col (J*D) i j) (val a i * val b j) := by
  have z : (ket i j)ᴴ * ket i j = 1 := by
    ext u v
    cases i <;> cases j <;> norm_num [ket,Matrix.mul_apply,Fintype.sum_prod_type]
  have p := (PhaseTest.band s e)
  have r : (PhaseTest.col (J*D) i j)ᴴ * PhaseTest.col (J*D) i j = 1 := by
    rw [PhaseTest.col,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (J*D)ᴴ,
      p.1,Matrix.one_mul,z]
  have t : (PhaseTest.col (J*D) i j)ᴴ * (W * PhaseTest.col (J*D) i j) =
      ((val a i * val b j : ℝ):ℂ) • (1 : Sq Unit) := by
    rw [PhaseTest.col,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc W,
      ← Matrix.mul_assoc (J*D)ᴴ,p.2.1,PhaseTest.mode,Matrix.mul_smul,z]
  refine ⟨?_,?_,?_⟩
  · rw [LagTest.read,pow_zero,Matrix.one_mul,r]
    simp
  · rw [LagTest.read,pow_one,t]
    simp
  · rw [LagTest.read,PhaseTest.again s e,Matrix.mul_sub,Matrix.mul_smul,t,r]
    simp
    ring

def ceiling (a b : ℝ) : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] (C B : Prefix I) (n d : ℕ)
    (V L R P : Sq I) (o x : Vec I) (c t : ℂ),
    Spread C n V → Spread B n V → apart C B d → ready C B o d →
    C.near 0 L → B.near 0 R → B.near 0 P → V*o=o → R*o=c • o + t • x →
    clean V (L*o) a → clean V x b →
    2*n < d → ∀ k : ℕ, look P (V^k*(L*(R*o))) = look P (V^k*(R*o))

theorem forever (a b : ℝ) : ceiling a b := by
  intro I _ _ C B n d V L R P o x c t f h g m u v p z y l r e k
  by_contra ne
  exact (not_le_of_gt e) (barrier f h g u v z l r c t y m p ⟨k,ne⟩)

open scoped Kronecker
def checked (p q : Lab) : Prop :=
  let M := (p.J ⊗ₖ q.J)*(p.D ⊗ₖ q.D)
  clean (mix p q) (PhaseTest.col M true false) p.a ∧
  clean (mix p q) (PhaseTest.col M false true) q.a ∧
  ceiling p.a q.a

theorem meet (p q : Lab) : checked p q := by
  have s := globalStep p q
  refine ⟨?_,?_,forever _ _⟩
  · simpa only [val,ite_true,Bool.false_eq_true,ite_false,mul_one] using column s.1 s.2 true false
  · simpa only [val,ite_true,Bool.false_eq_true,ite_false,one_mul] using column s.1 s.2 false true

end SiteLaw

#print axioms SiteLaw.column
#print axioms SiteLaw.forever
#print axioms SiteLaw.meet
