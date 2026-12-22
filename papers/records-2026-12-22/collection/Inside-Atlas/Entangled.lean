import ReachLaw
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit LocalCycle TwoCycles FarRead LagTest FiniteRange
open scoped ComplexOrder
namespace Entangled
variable {F : Type*} [Fintype F] [DecidableEq F] {C B : Prefix F}
  {W X Y P : Sq F} {o x u v : Vec F} {n s d : ℕ} {a b : ℝ}

/-- Unitarity restricts the coefficients of a two-term recurrence even
    when the return amplitudes are complex. -/
theorem coefficients (w : legal W) (norm : xᴴ*x=1) (t : repeats W x 2) :
    ∃ c e : ℂ, W^2*x = c • (W*x) + e • x ∧ star e * e = 1 ∧ star c * e = -c := by
  obtain ⟨m,h⟩ := t
  let c := m 1
  let e := m 0
  have eq : W^2*x = c • (W*x) + e • x := by
    simpa [Fin.sum_univ_two,c,e,add_comm] using h
  let z := (xᴴ*(W*x)) () ()
  have zz : ((W*x)ᴴ*x) () () = star z := by
    have j : (xᴴ*(W*x))ᴴ = (W*x)ᴴ*x := by
      rw [conjTranspose_mul,conjTranspose_conjTranspose]
    rw [← j,conjTranspose_apply]
  have n1 : (W*x)ᴴ*(W*x)=1 := by
    rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ,w.1,Matrix.one_mul,norm]
  have step : (W*x)ᴴ*(W^2*x)=xᴴ*(W*x) := by
    rw [sq,Matrix.mul_assoc W,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ,
      w.1,Matrix.one_mul]
  have crel : c = z - e * star z := by
    rw [eq,Matrix.mul_add,Matrix.mul_smul,Matrix.mul_smul,n1] at step
    have p := congrArg (fun M => M () ()) step
    simp only [Matrix.add_apply,Matrix.smul_apply,smul_eq_mul,Matrix.one_apply_eq,mul_one,zz] at p
    exact eq_sub_of_add_eq p
  have n2 : (W^2*x)ᴴ*(W^2*x)=1 := by
    rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (W^2)ᴴ,
        (power w 2).1,Matrix.one_mul,norm]
  have nsum : star c*c + star c*e*star z + star e*c*z + star e*e = 1 := by
    rw [eq,conjTranspose_add,conjTranspose_smul,conjTranspose_smul] at n2
    simp only [Matrix.add_mul,Matrix.mul_add,Matrix.smul_mul,Matrix.mul_smul,
      norm,n1] at n2
    have p := congrArg (fun M => M () ()) n2
    simp only [Matrix.add_apply,Matrix.smul_apply,smul_eq_mul,Matrix.one_apply_eq,mul_one,zz] at p
    unfold z at *
    linear_combination p
  have vanish : (star e * e - 1) * (1 - star z*z) = 0 := by
    rw [crel,star_sub,star_mul,star_star] at nsum
    linear_combination nsum
  rcases mul_eq_zero.mp vanish with k|k
  · have j := sub_eq_zero.mp k
    refine ⟨c,e,eq,j,?_⟩
    rw [crel,star_sub,star_mul,star_star]
    linear_combination -z*j
  · have j := (sub_eq_zero.mp k).symm
    have ident : W*x=z • x := by
      apply sub_eq_zero.mp
      apply Matrix.conjTranspose_mul_self_eq_zero.mp
      rw [conjTranspose_sub,conjTranspose_smul]
      simp only [Matrix.sub_mul,Matrix.mul_sub,Matrix.smul_mul,Matrix.mul_smul,norm,n1]
      ext i l
      cases i
      cases l
      simp only [Matrix.sub_apply,Matrix.smul_apply,smul_eq_mul,Matrix.one_apply_eq,mul_one,zz,
        Matrix.zero_apply]
      unfold z at *
      linear_combination -j
    refine ⟨0,z*z,?_,?_,by simp⟩
    · rw [sq,Matrix.mul_assoc,ident,Matrix.mul_smul,ident,smul_smul,zero_smul,zero_add]
    · rw [star_mul]
      linear_combination (star z*z+1)*j

omit [DecidableEq F] in
/-- A quadratic reading that agrees at the two middle positions also
    agrees at the two outside positions of this recurrence. -/
theorem reflect {c e : ℂ} (j : star e * e = 1) (p : star c * e = -c)
    (h : look P u = look P v) :
    look P (c • v + e • u) = look P (v - c • u) := by
  have r : star e * c = -star c := by
    have t := congrArg star p
    rwa [star_mul,star_star,star_neg] at t
  unfold look at *
  simp only [conjTranspose_add,conjTranspose_sub,conjTranspose_smul,
    Matrix.add_mul,Matrix.mul_add,Matrix.sub_mul,Matrix.mul_sub,Matrix.smul_mul,Matrix.mul_smul,
    Matrix.add_apply,Matrix.sub_apply,Matrix.smul_apply,smul_eq_mul]
  rw [h]
  linear_combination ((vᴴ*(P*u)) () ())*p + ((uᴴ*(P*v)) () ())*r + ((vᴴ*(P*v)) () ())*j

/-- On the cyclic subspace of rank at most two, three readings suffice. -/
theorem three (w : legal W) (norm : xᴴ*x=1) (t : repeats W x 2)
    (z : ℂ) (m : look P (Wᴴ*x)=z) (g : look P x=z) (j : look P (W*x)=z) (k : ℕ) :
    look P (W^k*x)=z := by
  obtain ⟨c,e,step,t1,t2⟩ := coefficients w norm t
  have advance (y : Vec F) (s : W^2*y = c • (W*y) + e • y)
      (q : look P (Wᴴ*y)=z) (a : look P y=z) (b : look P (W*y)=z) :
      look P (W*(W*y))=z := by
    have backstep : W*y - c • y = e • (Wᴴ*y) := by
      have d := congrArg (fun t : Vec F => Wᴴ*t) s
      rw [sq,Matrix.mul_assoc W,← Matrix.mul_assoc Wᴴ,w.1,Matrix.one_mul,Matrix.mul_add,
        Matrix.mul_smul,← Matrix.mul_assoc Wᴴ,w.1,Matrix.one_mul,Matrix.mul_smul] at d
      rw [d,add_sub_cancel_left]
    rw [← Matrix.mul_assoc,← sq,s,reflect t1 t2 (a.trans b.symm),backstep]
    unfold look at *
    rw [conjTranspose_smul,Matrix.mul_smul,Matrix.smul_mul,Matrix.mul_smul,
      smul_smul,t1,one_smul,q]
  have all (k : ℕ) : look P (Wᴴ*(W^k*x))=z ∧ look P (W^k*x)=z ∧ look P (W*(W^k*x))=z := by
    induction k with
    | zero => simpa using And.intro m (And.intro g j)
    | succ k ih =>
      have stepk : W^2*(W^k*x) = c • (W*(W^k*x)) + e • (W^k*x) := by
        have d := congrArg (fun t : Vec F => W^k*t) step
        rw [Matrix.mul_add,Matrix.mul_smul,Matrix.mul_smul,← Matrix.mul_assoc,← pow_add,
          ← Matrix.mul_assoc,← pow_succ] at d
        rw [← Matrix.mul_assoc,← pow_add,add_comm 2,d,pow_succ',Matrix.mul_assoc]
      rw [pow_succ',Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ,w.1,Matrix.one_mul]
      exact ⟨ih.2.1,ih.2.2,advance _ stepk ih.1 ih.2.1 ih.2.2⟩
  exact (all k).2.1

theorem untouched (l : legal X) (c : X*P=P*X) (o : Vec F) :
    look P (X*o) = look P o := by
  rw [look,conjTranspose_mul,← Matrix.mul_assoc P,← c,Matrix.mul_assoc,Matrix.mul_assoc,
    ← Matrix.mul_assoc Xᴴ,l.1,Matrix.one_mul]
  rfl

theorem isolated (f : Spread C n W) (g : apart C B d)
    (u : C.near 0 X) (l : legal X) (z : W*o=o) (norm : (X*o)ᴴ*(X*o)=1)
    (p : repeats W (X*o) 2) (b0 : B.near s P) (gap : n+s<d) (k : ℕ) :
    look P (W^k*(X*o)) = look P o := by
  have step {V : Sq F} (w : circuit C n V) (e : V*o=o) :
      look P (V*(X*o)) = look P o := by
    obtain ⟨j,r⟩ := rangeBound w u
    rw [zero_add] at r
    rw [← effect j e]
    exact untouched (combine (combine j l) (back j)) (g gap r b0) o
  have j := (rangeBound f.up u).1
  exact three j norm p _ (step f.down (undo j z)) (untouched l (g (by omega) u b0) o)
    (step f.up z) k

/-- A two-direction unitary input needs no product or cluster assumption.
    The receiver may have a different orbit size. -/
theorem silent (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (l : legal X) (norm : (X*o)ᴴ*(X*o)=1)
    (p : repeats W (X*o) 2) (q : repeats W (Y*o) s)
    (b0 : B.near (s/2*n) P) (gap : (2+s)/2*n < d) (k : ℕ) :
    look P (W^k*(X*(Y*o))) = look P (W^k*(Y*o)) := by
  obtain ⟨A,D,m,w,y,e,i⟩ := locked f h g u v z p q gap k
  have t : n+s/2*n < d := by
    rw [show (2+s)/2=1+s/2 by omega,add_mul,one_mul] at gap
    exact gap
  have comm := g (by simpa using t : 2/2*n+s/2*n < d) m w
  have pull (T : Sq F) (a : Vec F) : look P (T*a) = look (Tᴴ*(P*T)) a := by
    simp only [look,conjTranspose_mul,Matrix.mul_assoc]
  rw [← i,← e,← Matrix.mul_assoc A D,comm,Matrix.mul_assoc,pull,pull,y]
  exact isolated f g u l z norm p (B.close (B.dual w) (B.close b0 w)) t k

theorem distance (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (l : legal X) (norm : (X*o)ᴴ*(X*o)=1)
    (p : test (LagTest.read W (X*o)) 2) (q : test (LagTest.read W (Y*o)) s)
    (b0 : B.near 0 P)
    (signal : ∃ k : ℕ, look P (W^k*(X*(Y*o))) ≠ look P (W^k*(Y*o))) :
    d ≤ (2+s)/2*n := by
  have j := (rangeBound f.up u).1
  obtain ⟨k,bad⟩ := signal
  exact le_of_not_gt fun gap => bad (silent f h g u v z l norm
    ((iffRepeat j _ _).mp p) ((iffRepeat j _ _).mp q) (more b0 (Nat.zero_le _)) gap k)

theorem barrier (f : Spread C n W) (h : Spread B n W) (g : apart C B d)
    (u : C.near 0 X) (v : B.near 0 Y) (z : W*o=o)
    (p : clean W (X*o) a) (q : clean W x b) (c t : ℂ) (y : Y*o=c • o + t • x)
    (l : legal X) (b0 : B.near 0 P)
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
    exact FiniteRange.third j z q c t
  exact distance f h g u v z l e (certify p) r b0 signal

def distanceTest : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] (C B : Prefix I) (n d : ℕ)
    (V L R P : Sq I) (o : Vec I) (s : ℕ),
    Spread C n V → Spread B n V → apart C B d → legal L →
    C.near 0 L → B.near 0 R → B.near 0 P → V*o=o → (L*o)ᴴ*(L*o)=1 →
    test (LagTest.read V (L*o)) 2 → test (LagTest.read V (R*o)) s →
    (∃ k : ℕ, look P (V^k*(L*(R*o))) ≠ look P (V^k*(R*o))) →
    d ≤ ((2+s)/2)*n ∧ 2*d ≤ (2+s)*n

theorem cost : distanceTest := by
  intro I _ _ C B n d V L R P o s f h g l u v b z x p q a
  have t := distance f h g u v z l x p q b a
  refine ⟨t,?_⟩
  apply le_trans (Nat.mul_le_mul_left 2 t)
  rw [← Nat.mul_assoc]
  exact Nat.mul_le_mul_right _ (by omega)

end Entangled

#print axioms Entangled.coefficients
#print axioms Entangled.reflect
#print axioms Entangled.three
#print axioms Entangled.untouched
#print axioms Entangled.isolated
#print axioms Entangled.silent
#print axioms Entangled.distance
#print axioms Entangled.barrier
#print axioms Entangled.cost
