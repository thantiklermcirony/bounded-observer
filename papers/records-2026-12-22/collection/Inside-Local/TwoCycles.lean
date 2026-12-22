import LocalCycle
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit LocalCycle
namespace TwoCycles
variable {F : Type*} [Fintype F] [DecidableEq F] {C B : Prefix F}
  {W X Y : Sq F} {o : Vec F} {n r s d : ℕ}

def apart (C B : Prefix F) (d : ℕ) :=
  ∀ {k l : ℕ} {A H : Sq F}, k+l<d → C.near k A → B.near l H → A*H=H*A

def pair (C B : Prefix F) (o u v w : Vec F) (i j : ℕ) :=
  ∃ A D, C.near i A ∧ B.near j D ∧ A*o=u ∧ D*o=v ∧ A*(D*o)=w

theorem reverse (g : apart C B d) : apart B C d := by
  intro k l A H h a b
  exact (g (by omega) b a).symm

omit [DecidableEq F] in
theorem replace {A D T : Sq F} (a : A*T=T*A) (b : D*T=T*D)
    (e : A*o=D*o) : A*(T*o) = D*(T*o) := by
  rw [← Matrix.mul_assoc,a,Matrix.mul_assoc,e,← Matrix.mul_assoc,← b,Matrix.mul_assoc]

theorem all (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (p : repeats W (X*o) r) (q : repeats W (Y*o) s)
    (l : (r+1)/2*n + s/2*n < d) (k : ℕ) :
    pair C B o (W^k*(X*o)) (W^k*(Y*o)) (W^k*(X*(Y*o))) (r/2*n) (s/2*n) := by
  have t : r/2*n + s/2*n < d :=
    lt_of_le_of_lt (Nat.add_le_add_right (Nat.mul_le_mul_right n (by omega : r/2 ≤ (r+1)/2)) _) l
  have j := (rangeBound f.up u).1
  choose A a e x using support f u z p
  choose D b _ y using support h v z q
  refine ⟨A k,D k,a k,b k,x k,y k,?_⟩
  induction k with
  | zero =>
    rw [y,pow_zero,Matrix.one_mul,Matrix.one_mul]
    have w : A 0 * o = X * o := by simpa using x 0
    exact replace (g (by omega) (a 0) v) (g (by omega) u v) w
  | succ k ih =>
    have w : A (k+1) * o = act W (A k) * o := by
      rw [x,effect j z,x,pow_succ',Matrix.mul_assoc]
    have m := replace (g t (a (k+1)) (b (k+1))) (g l (e k) (b (k+1))) w
    rw [m,y,pow_succ',Matrix.mul_assoc,← y,← Matrix.mul_assoc,act,
      Matrix.mul_assoc (W*A k),j.1,Matrix.mul_one,Matrix.mul_assoc W (A k),ih,
      Matrix.mul_assoc]

theorem locked (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (p : repeats W (X*o) r) (q : repeats W (Y*o) s)
    (l : (r+s)/2*n < d) (k : ℕ) :
    pair C B o (W^k*(X*o)) (W^k*(Y*o)) (W^k*(X*(Y*o))) (r/2*n) (s/2*n) := by
  have t : r/2*n + s/2*n < d := by
    rw [← Nat.add_mul];exact lt_of_le_of_lt (Nat.mul_le_mul_right n (by omega)) l
  have side : (r+1)/2 + s/2 ≤ (r+s)/2 ∨ (s+1)/2 + r/2 ≤ (r+s)/2 := by omega
  rcases side with i|i
  · exact all f h g u v z p q (by rw [← Nat.add_mul]; exact lt_of_le_of_lt (Nat.mul_le_mul_right n i) l) k
  obtain ⟨D,A,b,a,y,x,w⟩ := all h f (reverse g) v u z q p
    (by rw [← Nat.add_mul];exact lt_of_le_of_lt (Nat.mul_le_mul_right n i) l) k
  refine ⟨A,D,a,b,x,y,?_⟩
  rw [← Matrix.mul_assoc,g t a b,Matrix.mul_assoc,w,← Matrix.mul_assoc X Y,g (by omega) u v,
    Matrix.mul_assoc Y X]

end TwoCycles

#print axioms TwoCycles.reverse
#print axioms TwoCycles.replace
#print axioms TwoCycles.all
#print axioms TwoCycles.locked
