import TwoCycles
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit LocalCycle TwoCycles
namespace FarRead

variable {F : Type*} [Fintype F] [DecidableEq F] {C B : Prefix F}
  {W X Y P : Sq F} {o : Vec F} {n r s d i j : ℕ}

def look (P : Sq F) (x : Vec F) : ℂ := (xᴴ * (P*x)) () ()
def splitAt (C B : Prefix F) (o : Vec F) (i j : ℕ) :=
  ∀ {A H}, C.near i A → B.near j H → look (A*H) o = look A o * look H o

theorem separate {A D : Sq F} (g : apart C B d) (l : i+j < d) (m : splitAt C B o i j)
    (a : C.near i A) (b : B.near j D) (h : B.near j P) :
    look P (A*(D*o)) = look (Aᴴ*A) o * look P (D*o) := by
  have pull (T R : Sq F) (y : Vec F) : look T (R*y) = look (Rᴴ*(T*R)) y := by
    simp only [look,conjTranspose_mul,Matrix.mul_assoc]
  have r := B.close (B.dual b) (B.close h b)
  rw [← Matrix.mul_assoc A D,g l a b,Matrix.mul_assoc,pull,pull,← g l a r,
    ← Matrix.mul_assoc Aᴴ A,m (C.close (C.dual a) a) (B.close (B.dual b) (B.close h b))]
  rw [pull]

theorem silent (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (p : repeats W (X*o) r) (q : repeats W (Y*o) s)
    (l : (r+s)/2*n < d) (m : splitAt C B o (r/2*n) (s/2*n))
    (x : (X*o)ᴴ*(X*o)=1) (b : B.near (s/2*n) P) (k : ℕ) :
    look P (W^k*(X*(Y*o))) = look P (W^k*(Y*o)) := by
  obtain ⟨A,D,a,t,y,w,eq⟩ := locked f h g u v z p q l k
  have gap : r/2*n+s/2*n < d := by
    rw [← Nat.add_mul];exact lt_of_le_of_lt (Nat.mul_le_mul_right n (by omega)) l
  have e : look (Aᴴ*A) o = 1 := by
    have z1 : (A*o)ᴴ*(A*o)=1 := by
      rw [y,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (W^k)ᴴ,
        (power (rangeBound f.up u).1 k).1,Matrix.one_mul,x]
    rw [conjTranspose_mul,Matrix.mul_assoc] at z1
    rw [look,Matrix.mul_assoc Aᴴ,z1]
    simp
  rw [← eq,← w,separate g gap m a t b,e,one_mul]

theorem distance (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (p : repeats W (X*o) r) (q : repeats W (Y*o) s)
    (m : splitAt C B o (r/2*n) (s/2*n))
    (x : (X*o)ᴴ*(X*o)=1) (b : B.near 0 P)
    (signal : ∃ k : ℕ, look P (W^k*(X*(Y*o))) ≠ look P (W^k*(Y*o))) :
    d ≤ (r+s)/2*n := by
  obtain ⟨k,t⟩ := signal
  exact le_of_not_gt fun l => t (silent f h g u v z p q l m x (more b (Nat.zero_le _)) k)

end FarRead

#print axioms FarRead.separate
#print axioms FarRead.silent
#print axioms FarRead.distance
