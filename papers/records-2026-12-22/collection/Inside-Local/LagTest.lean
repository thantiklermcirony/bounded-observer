import FarRead
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit LocalCycle TwoCycles FarRead
open scoped ComplexOrder
namespace LagTest

variable {F : Type*} [Fintype F] [DecidableEq F] {C B : Prefix F}
  {W X Y P : Sq F} {o x : Vec F} {n r s d : ℕ}

def read (W : Sq F) (x : Vec F) (k : ℕ) : ℂ := (xᴴ*(W^k*x)) () ()

def gram (g : ℕ → ℂ) (k l : ℕ) :=
  if k ≤ l then g (l-k) else star (g (k-l))

def test (g : ℕ → ℂ) (r : ℕ) : Prop :=
  ∃ c : Fin r → ℂ, ∀ k, k ≤ r →
    gram g k r = ∑ i, c i * gram g k i.val

theorem entry (w : legal W) (x : Vec F) (k l : ℕ) :
    gram (read W x) k l = ((W^k*x)ᴴ*(W^l*x)) () () := by
  rw [gram,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (W^k)ᴴ,
    conjTranspose_pow,cancel w]
  split
  · rfl
  · have p : (xᴴ*(W^(k-l)*x))ᴴ = xᴴ*((Wᴴ)^(k-l)*x) := by
      rw [conjTranspose_mul,conjTranspose_mul,conjTranspose_pow,
        conjTranspose_conjTranspose,Matrix.mul_assoc]
    rw [← p,conjTranspose_apply]
    rfl

theorem iffRepeat (w : legal W) (x : Vec F) (r : ℕ) :
    test (read W x) r ↔ repeats W x r := by
  constructor
  · rintro ⟨c,t⟩
    let z := W^r*x - ∑ i, c i • (W^i.val*x)
    have ortho (k : ℕ) (a : k ≤ r) : (W^k*x)ᴴ*z=0 := by
      ext y v
      cases y
      cases v
      have g := t k a
      simp only [entry w] at g
      simp only [z,Matrix.mul_sub,Matrix.mul_sum,Matrix.mul_smul,Matrix.sub_apply,
        Matrix.sum_apply,Matrix.smul_apply,smul_eq_mul,Matrix.zero_apply]
      exact sub_eq_zero.mpr g
    have p : zᴴ*z=0 := by
      unfold z at *
      rw [conjTranspose_sub,Matrix.sub_mul,ortho r le_rfl,conjTranspose_sum,Matrix.sum_mul]
      simp only [conjTranspose_smul,Matrix.smul_mul,ortho _ (Fin.isLt _).le,smul_zero,
        Finset.sum_const_zero,sub_zero]
    exact ⟨c,sub_eq_zero.mp (Matrix.conjTranspose_mul_self_eq_zero.mp p)⟩
  · rintro ⟨c,t⟩
    refine ⟨c,fun k _ => ?_⟩
    simp only [entry w,t,Matrix.mul_sum,Matrix.mul_smul,Matrix.sum_apply,Matrix.smul_apply,
      smul_eq_mul]

def ready (C B : Prefix F) (o : Vec F) (d : ℕ) :=
  ∀ {i j}, i+j<d → splitAt C B o i j

theorem bound (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (p : test (read W (X*o)) r) (q : test (read W (Y*o)) s)
    (m : ready C B o d) (a : (X*o)ᴴ*(X*o)=1) (b : B.near 0 P)
    (signal : ∃ k : ℕ, look P (W^k*(X*(Y*o))) ≠ look P (W^k*(Y*o))) :
    d ≤ (r+s)/2*n := by
  by_contra! l
  have gap : r/2*n+s/2*n < d := by
    rw [← Nat.add_mul];exact lt_of_le_of_lt (Nat.mul_le_mul_right n (by omega)) l
  have e := (rangeBound f.up u).1
  exact (not_le_of_gt l) (distance f h g u v z ((iffRepeat e _ _).mp p)
    ((iffRepeat e _ _).mp q) (m gap) a b signal)

end LagTest

#print axioms LagTest.entry
#print axioms LagTest.iffRepeat
#print axioms LagTest.bound
