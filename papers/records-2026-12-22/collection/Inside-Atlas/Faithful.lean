import ReachLaw
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit LocalCycle TwoCycles FarRead LagTest
open scoped ComplexOrder
namespace Faithful
variable {F : Type*} [Fintype F] [DecidableEq F] {C B : Prefix F}
  {W X P : Sq F} {o : Vec F} {n r d : ℕ}

/-- The local action on this single reference distinguishes local operators. -/
def separating (C : Prefix F) (m : ℕ) (o : Vec F) : Prop :=
  ∀ {A H : Sq F}, C.near m A → C.near m H → A*o=H*o → A=H

/-- A recurrence observed on the reference implies a spatial support bound
    on the translated operator for every state of the receiver. -/
theorem stays (f : Spread C n W) (u : C.near 0 X) (z : W*o=o)
    (p : repeats W (X*o) r) (s : separating C ((r+1)/2*n) o) (k : ℕ) :
    C.near (r/2*n) (act (W^k) X) := by
  have j := (rangeBound f.up u).1
  choose A a e x using support f u z p
  have raise (i : ℕ) : C.near ((r+1)/2*n) (A i) :=
    more (a i) (Nat.mul_le_mul_right _ (by omega))
  have same (i : ℕ) : act (W^i) X = A i := by
    induction i with
    | zero =>
      rw [pow_zero]
      have clean : act (1 : Sq F) X = X := by simp [act]
      rw [clean]
      apply s (more u (Nat.zero_le _)) (raise 0)
      rw [x,pow_zero,Matrix.one_mul]
    | succ i ih =>
      rw [pow_succ',← compose,ih]
      apply s (e i) (raise (i+1))
      rw [effect j z,x,x,pow_succ',Matrix.mul_assoc]
  rw [same]
  exact a k

/-- The background certifies the support. The actual input can be arbitrary. -/
theorem silent (f : Spread C n W) (g : apart C B d)
    (u : C.near 0 X) (z : W*o=o) (l : legal X)
    (p : test (LagTest.read W (X*o)) r) (s : separating C ((r+1)/2*n) o)
    (b : B.near 0 P) (gap : r/2*n < d) (y : Vec F) (k : ℕ) :
    look P (W^k*(X*y)) = look P (W^k*y) := by
  have j := (rangeBound f.up u).1
  have a := stays f u z ((iffRepeat j _ _).mp p) s k
  let U := act (W^k) X
  have ok : legal U := combine (combine (power j k) l) (back (power j k))
  have comm : U*P=P*U := g (by simpa using gap : r/2*n+0<d) a b
  have t : W^k*(X*y) = U*(W^k*y) := by
    unfold U act
    rw [Matrix.mul_assoc (W^k*X),← Matrix.mul_assoc (W^k)ᴴ,(power j k).1,Matrix.one_mul,
      Matrix.mul_assoc]
  rw [t,look,conjTranspose_mul,← Matrix.mul_assoc P,← comm,Matrix.mul_assoc,Matrix.mul_assoc,
    ← Matrix.mul_assoc Uᴴ,ok.1,Matrix.one_mul]
  rfl

/-- A signal beyond the one-sided bound forces distinct local actions that
    cannot be distinguished on this reference. -/
theorem witness (f : Spread C n W) (g : apart C B d)
    (u : C.near 0 X) (z : W*o=o) (l : legal X)
    (p : test (LagTest.read W (X*o)) r)
    (b : B.near 0 P) (gap : r/2*n < d) (y : Vec F) (k : ℕ)
    (signal : look P (W^k*(X*y)) ≠ look P (W^k*y)) :
    ∃ A H, C.near ((r+1)/2*n) A ∧ C.near ((r+1)/2*n) H ∧ A*o=H*o ∧ A≠H := by
  by_contra! h
  have s : separating C ((r+1)/2*n) o := fun {_ _} a t eq => h _ _ a t eq
  exact signal (silent f g u z l p s b gap y k)

def distanceTest : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] (C B : Prefix I) (n d : ℕ)
    (V L P : Sq I) (o y : Vec I) (r : ℕ),
    Spread C n V → apart C B d → legal L →
    C.near 0 L → B.near 0 P → V*o=o →
    test (LagTest.read V (L*o)) r → separating C ((r+1)/2*n) o →
    (∃ k : ℕ, look P (V^k*(L*y)) ≠ look P (V^k*y)) →
    d ≤ r/2*n

theorem cost : distanceTest := by
  intro I _ _ C B n d V L P o y r f g l u b z p s a
  obtain ⟨k,t⟩ := a
  exact le_of_not_gt fun gap => t (silent f g u z l p s b gap y k)

/-- The matrix analogue. Giving all trace overlaps avoids any assumption
    that one particular laboratory reference separates local operators. -/
def orbitGram (W X : Sq F) (i j : ℕ) : ℂ :=
  ((act (W^i) X)ᴴ * act (W^j) X).trace

def gramTest (G : ℕ → ℕ → ℂ) (r : ℕ) : Prop :=
  ∃ c : Fin r → ℂ, ∀ k, k ≤ r → G k r = ∑ i, c i * G k i.val

theorem exactGram (t : gramTest (orbitGram W X) r) :
    ∃ c : Fin r → ℂ, act (W^r) X = ∑ i, c i • act (W^i.val) X := by
  obtain ⟨c,h⟩ := t
  let Z := act (W^r) X - ∑ i, c i • act (W^i.val) X
  have zero (i : ℕ) (hi : i ≤ r) : ((act (W^i) X)ᴴ * Z).trace = 0 := by
    have e := h i hi
    unfold orbitGram at e
    simp only [Z,Matrix.mul_sub,Matrix.mul_sum,Matrix.mul_smul,trace_sub,trace_sum,
      trace_smul,smul_eq_mul,e,sub_self]
  have norm : (Zᴴ*Z).trace = 0 := by
    conv_lhs => arg 1;lhs;unfold Z
    rw [conjTranspose_sub,conjTranspose_sum,Matrix.sub_mul,Matrix.sum_mul,trace_sub,trace_sum,
      zero r le_rfl]
    simp only [conjTranspose_smul,Matrix.smul_mul,trace_smul,zero _ (Fin.isLt _).le,
      smul_zero,Finset.sum_const_zero,sub_zero]
  rw [Matrix.trace_mul_comm] at norm
  exact ⟨c,sub_eq_zero.mp (Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp norm)⟩

omit [DecidableEq F] in
theorem linearAct (V : Sq F) (c : Fin r → ℂ) (Y : Fin r → Sq F) :
    act V (∑ i, c i • Y i) = ∑ i, c i • act V (Y i) := by
  simp only [act,Matrix.mul_sum,Matrix.sum_mul,Matrix.mul_smul,Matrix.smul_mul]

theorem reduceGram (t : gramTest (orbitGram W X) r) (k : ℕ) :
    ∃ c : Fin r → ℂ, act (W^k) X = ∑ i, c i • act (W^i.val) X := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    by_cases l : k < r
    · refine ⟨fun j => if j = ⟨k,l⟩ then 1 else 0,?_⟩
      simp [ite_smul]
    obtain ⟨b,h⟩ := exactGram t
    have f (i : Fin r) := ih (k-r+i.val) (by omega)
    choose d p using f
    refine ⟨fun i => ∑ j, b j * d j i,?_⟩
    conv_lhs => arg 1;rw [← Nat.sub_add_cancel (Nat.le_of_not_gt l),pow_add]
    rw [← compose,h,linearAct]
    simp only [compose,← pow_add,p,Finset.smul_sum,smul_smul,Finset.sum_smul]
    rw [Finset.sum_comm]

set_option maxHeartbeats 550000 in
theorem traced (f : Spread C n W) (u : C.near 0 X)
    (t : gramTest (orbitGram W X) r) (k : ℕ) :
    C.near (r/2*n) (act (W^k) X) := by
  let p := r/2
  have j := (rangeBound f.up u).1
  obtain ⟨c,e⟩ := reduceGram t (p+k)
  have a := congrArg (fun Z : Sq F => act ((Wᴴ)^p) Z) e
  have v : (Wᴴ)^p * W^(p+k) = W^k := by
    rw [pow_add,← Matrix.mul_assoc,← conjTranspose_pow,(power j p).1,Matrix.one_mul]
  rw [compose,v,linearAct] at a
  rw [a]
  refine f.linear (fun i : Fin r => act ((Wᴴ)^p) (act (W^i.val) X)) c ?_
  intro i
  rw [compose]
  exact shifted f u p i.val (r/2) (by unfold p;omega) (by unfold p;omega)

open InsideKernel.Reconstruction (QuantumWeb one_law_iff_quantum)
variable {M : Type*} [Monoid M] [StarMul M] {f : M → ℂ} {m : ℕ}

/-- Only closed loop values are needed to evaluate the matrix Gram test. -/
def loops (f : M → ℂ) (w x : M) (i j : ℕ) : ℂ :=
  f (star (w^i*x*star (w^i)) * (w^j*x*star (w^j)))

theorem readLoops (Q : QuantumWeb M m) (t : ∀ y, (Q.act y).trace=f y) (w x : M) :
    loops f w x = orbitGram (Q.act w) (Q.act x) := by
  funext i j
  unfold loops
  rw [← t]
  simp only [orbitGram,act,map_mul,map_pow,Q.echo]

def loopLimit (f : M → ℂ) (Q : QuantumWeb M m) : Prop :=
  ∀ (w x : M) (C B : Prefix (Fin m)) (n d r : ℕ) (P : Sq (Fin m)) (y : Vec (Fin m)),
    Spread C n (Q.act w) → apart C B d → legal (Q.act x) →
    C.near 0 (Q.act x) → B.near 0 P → gramTest (loops f w x) r →
    (∃ k : ℕ, look P (Q.act w^k*(Q.act x*y)) ≠ look P (Q.act w^k*y)) →
    d ≤ r/2*n

theorem byLoops (Q : QuantumWeb M m) (t : ∀ y, (Q.act y).trace=f y) : loopLimit f Q := by
  intro w x C B n d r P y f₁ g l u b p h
  rw [readLoops Q t w x] at p
  obtain ⟨k,bad⟩ := h
  have j := (rangeBound f₁.up u).1
  have a := traced f₁ u p k
  by_contra! gap
  let U := act (Q.act w^k) (Q.act x)
  have ok : legal U := combine (combine (power j k) l) (back (power j k))
  have comm : U*P=P*U := g (by simpa using gap : r/2*n+0<d) a b
  have e : Q.act w^k*(Q.act x*y) = U*(Q.act w^k*y) := by
    unfold U act
    rw [Matrix.mul_assoc (Q.act w^k*Q.act x),← Matrix.mul_assoc (Q.act w^k)ᴴ,
      (power j k).1,Matrix.one_mul,Matrix.mul_assoc]
  apply bad
  rw [e,look,conjTranspose_mul,← Matrix.mul_assoc P,← comm,Matrix.mul_assoc,Matrix.mul_assoc,
    ← Matrix.mul_assoc Uᴴ,ok.1,Matrix.one_mul]
  rfl

theorem fromLaw (h : InsideKernel.Reconstruction.Law f) :
    ∃ (m : ℕ) (Q : QuantumWeb M m), (∀ y, (Q.act y).trace=f y) ∧ loopLimit f Q := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum f).mp h
  exact ⟨n,Q,t,byLoops Q t⟩

end Faithful

#print axioms Faithful.stays
#print axioms Faithful.silent
#print axioms Faithful.witness
#print axioms Faithful.cost
#print axioms Faithful.exactGram
#print axioms Faithful.linearAct
#print axioms Faithful.reduceGram
#print axioms Faithful.traced
#print axioms Faithful.readLoops
#print axioms Faithful.byLoops
#print axioms Faithful.fromLaw
