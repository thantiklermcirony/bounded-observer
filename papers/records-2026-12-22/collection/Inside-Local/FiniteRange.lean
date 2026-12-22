import LagTest
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit LocalCycle TwoCycles FarRead LagTest
open scoped ComplexOrder
namespace FiniteRange
variable {F : Type*} [Fintype F] [DecidableEq F] {C B : Prefix F}
  {W X Y P : Sq F} {o x : Vec F} {n d : ℕ} {a b : ℝ}

def clean (W : Sq F) (x : Vec F) (a : ℝ) : Prop :=
  LagTest.read W x 0 = 1 ∧ LagTest.read W x 1 = a ∧ LagTest.read W x 2 = 2*(a:ℂ)^2-1

theorem certify (h : clean W x a) : test (LagTest.read W x) 2 := by
  refine ⟨![-1,2*(a:ℂ)],?_⟩
  intro k l
  obtain ⟨u,v,w⟩ := h
  have two : (starRingEnd ℂ) 2=2 := by rw [map_ofNat]
  interval_cases k <;>
    norm_num [LagTest.gram,Fin.sum_univ_two,u,v,w,Complex.star_def,two] <;> ring

theorem second (l : legal W) (h : clean W x a) :
    W^2*x = (2*(a:ℂ)) • (W*x) - x := by
  let y := W^2*x - ((2*(a:ℂ)) • (W*x) - x)
  have f (k : ℕ) (p : k ≤ 2) : (W^k*x)ᴴ*y=0 := by
    ext i j
    cases i
    cases j
    simp only [y,Matrix.mul_sub,Matrix.mul_smul,Matrix.sub_apply,Matrix.smul_apply,
      smul_eq_mul,Matrix.zero_apply]
    have g (t : ℕ) := entry l x k t
    have u := g 0
    have v := g 1
    have w := g 2
    rw [pow_zero,Matrix.one_mul] at u
    rw [pow_one] at v
    rw [← u,← v,← w]
    obtain ⟨e,r,t⟩ := h
    interval_cases k <;> norm_num [LagTest.gram,e,r,t,Complex.star_def] <;> ring
  have q := f 0 (by decide)
  have t := f 1 (by decide)
  have w := f 2 (by decide)
  rw [pow_zero,Matrix.one_mul] at q
  rw [pow_one] at t
  have z : yᴴ*y=0 := by
    conv_lhs => lhs;unfold y
    rw [conjTranspose_sub,conjTranspose_sub,conjTranspose_smul,Matrix.sub_mul,
      Matrix.sub_mul,Matrix.smul_mul,q,t,w,smul_zero,sub_self,sub_zero]
  exact sub_eq_zero.mp (Matrix.conjTranspose_mul_self_eq_zero.mp z)

theorem third (l : legal W) (z : W*o=o) (h : clean W x a) (c t : ℂ) :
    repeats W (c • o + t • x) 3 := by
  let v : ℂ := 2*(a:ℂ)
  have y : W^2*x = v • (W*x)-x := second l h
  have e : W^3*x = v • (W^2*x) - W*x := by
    rw [show 3=2+1 by rfl,pow_succ',Matrix.mul_assoc,y,Matrix.mul_sub,
      Matrix.mul_smul,← Matrix.mul_assoc W W,← sq,y]
  refine ⟨![1,-(v+1),v+1],?_⟩
  simp only [Fin.sum_univ_succ,Fin.val_zero,Fin.val_succ,Finset.univ_eq_empty,
    Finset.sum_empty,Matrix.cons_val_zero,Matrix.cons_val_succ,Fin.val_eq_zero]
  norm_num [Matrix.mul_add,Matrix.mul_smul,fixed z,z,e,y,add_smul,sub_smul,
    smul_sub,smul_add,smul_smul]
  module

theorem barrier (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (p : clean W (X*o) a) (q : clean W x b) (c t : ℂ) (y : Y*o=c • o + t • x)
    (m : ready C B o d) (b0 : B.near 0 P)
    (signal : ∃ k : ℕ, look P (W^k*(X*(Y*o))) ≠ look P (W^k*(Y*o))) :
    d ≤ 2*n := by
  have j := (rangeBound f.up u).1
  have e : (X*o)ᴴ*(X*o) = 1 := by
    have p0 := p.1
    rw [LagTest.read,pow_zero,Matrix.one_mul] at p0
    ext i k
    cases i
    cases k
    rw [p0]
    simp
  have r : test (LagTest.read W (Y*o)) 3 := by
    rw [y,iffRepeat j]
    exact third j z q c t
  exact LagTest.bound f h g u v z (certify p) r m e b0 signal

end FiniteRange

#print axioms FiniteRange.certify
#print axioms FiniteRange.second
#print axioms FiniteRange.third
#print axioms FiniteRange.barrier
