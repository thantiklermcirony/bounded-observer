import PhaseTest
noncomputable section
open Matrix QuietLift LocalMeter TwoLabs PairMotion PhaseTest PathTime
namespace SignedRead

variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]
  {M : Matrix F Space ℂ} {W P : Sq F} {a b : ℝ} {C : Prefix F} {n d : ℕ}
  {J : Matrix F X ℂ} {D : Matrix X Space ℂ}

def prob (M : Matrix F Space ℂ) (V P : Sq F) (i j : Bool) :=
  let u := P * (V * (M * prep i j))
  dot u u / 2

omit [DecidableEq F] in
theorem polar (x y : Vec F) : dot (x+y) (x+y) / 2 - dot (x-y) (x-y) / 2 =
    dot x y + dot x y := by
  have h := LocalMeter.swap x y
  simp only [dot,conjTranspose_add,conjTranspose_sub,Matrix.add_mul,Matrix.sub_mul,
    Matrix.mul_add,Matrix.mul_sub,Matrix.sub_apply,Matrix.add_apply,Complex.add_re,
    Complex.sub_re] at *
  linarith

theorem effect (p : Meter P) (x y : Vec F) (z : dot x y = 0) :
    dot x (PhaseTest.sign P * y) = dot (P*x) (P*y) + dot (P*x) (P*y) := by
  have h : dot (P*x) (P*y) = dot x (P*y) := by
    rw [dot,dot,conjTranspose_mul,p.herm,Matrix.mul_assoc,← Matrix.mul_assoc P P,p.idem]
  rw [h,PhaseTest.sign,Matrix.sub_mul,Matrix.add_mul,Matrix.one_mul]
  simp only [dot,Matrix.mul_add,Matrix.mul_sub,Matrix.sub_apply,Matrix.add_apply,
    Complex.add_re,Complex.sub_re] at *
  rw [z,sub_zero]

theorem read (m : Mᴴ*M=1) (u : (W^n)ᴴ*W^n=1) (p : Meter P) (i : Bool) :
    q M W P i n = prob M (W^n) P i true - prob M (W^n) P i false := by
  have h : dot (W^n * PhaseTest.col M i false) (W^n * PhaseTest.col M i true) = 0 := by
    rw [LocalMeter.iso u,PhaseTest.col,PhaseTest.col,LocalMeter.iso m]
    cases i <;> norm_num [dot,ket,Matrix.mul_apply,Fintype.sum_prod_type]
  rw [q,effect p _ _ h]
  unfold prob PhaseTest.col
  simp only [(sides i).1,(sides i).2,Matrix.mul_add,Matrix.mul_sub,polar]

def sender (C : Prefix F) (M : Matrix F Space ℂ) : Prop :=
  ∃ A : Sq F, legal A ∧ C.near 0 A ∧ ∀ j, A * (M * prep false j) = M * prep true j

theorem silent (mm : Mᴴ*M=1) (h : circuit C n W) (s : sender C M) (g : far C d P)
    (dn : n < d) (p : Meter P) : diff M W P 1 = 0 := by
  obtain ⟨A,f,u,z⟩ := s
  have t := rangeBound h u
  have q := t.2
  rw [zero_add] at q
  let Z := W*A*Wᴴ
  have l : legal Z := combine (combine t.1 f) (by
    unfold legal
    rw [conjTranspose_conjTranspose]
    exact ⟨t.1.2,t.1.1⟩)
  have eq (j : Bool) : prob M W P false j = prob M W P true j := by
    have e : P*(W*(M*prep true j)) = Z*(P*(W*(M*prep false j))) := by
      rw [← z j,← Matrix.mul_assoc Z P,← g n dn Z q]
      unfold Z
      rw [Matrix.mul_assoc P,Matrix.mul_assoc (W*A),← Matrix.mul_assoc Wᴴ W,t.1.1,
        Matrix.one_mul,Matrix.mul_assoc]
    unfold prob
    simp only [e,LocalMeter.iso l.1]
  have m : ∀ i, PhaseTest.q M W P i 1 =
      prob M W P i true - prob M W P i false := by
    intro i
    simpa only [pow_one] using read (W:=W) (n:=1) mm (by rw [pow_one];exact t.1.1) p i
  rw [diff,m,m,eq,eq,sub_self]

theorem append (h : circuit C n W) {k : ℕ} {V : Sq F} (g : circuit C k V) :
    circuit C (n+k) (V*W) := by
  induction g with
  | idle => simpa using h
  | append _ e ih => rw [Matrix.mul_assoc];exact circuit.append ih e

def score (M : Matrix F Space ℂ) (W P : Sq F) (t : ℕ) :=
  ((1 - prob M (W^t) P false true) + prob M (W^t) P false false +
    prob M (W^t) P true true + (1 - prob M (W^t) P true false)) / 4

theorem value (m : Mᴴ*M=1) (u : (W^n)ᴴ*W^n=1) (p : Meter P) :
    score M W P n = 1/2 + diff M W P n / 4 := by
  rw [score,diff,read m u p,read m u p]
  ring

theorem exactScore (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P)
    (h : circuit C n W) (z : sender C (J*D)) (g : far C d P) (short : n<d) :
    score (J*D) W P 2 = (1+(1-a^2)*(1-b^2))/2 := by
  have i := PhaseTest.identity s e m
  rw [silent (band s e).1 h z g short m.1] at i
  have u : (W^2)ᴴ * W^2 = 1 := by
    rw [sq,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ W,s.l,Matrix.one_mul,s.l]
  rw [value (band s e).1 u m.1]
  linarith

theorem depth (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P)
    (h : circuit C n W) (z : sender C (J*D)) (g : far C d P)
    (x : a^2 < 1) (y : b^2 < 1) : d ≤ 2*n := by
  by_contra! t
  have i := PhaseTest.identity s e m
  have r := silent (band s e).1 (append h h) z g (by omega) m.1
  unfold diff PhaseTest.q at r
  simp only [pow_one] at r
  rw [silent (band s e).1 h z g (by omega) m.1,diff,PhaseTest.q,PhaseTest.q,sq,r] at i
  linarith [mul_pos (sub_pos.mpr x) (sub_pos.mpr y)]

end SignedRead

#print axioms SignedRead.polar
#print axioms SignedRead.effect
#print axioms SignedRead.read
#print axioms SignedRead.silent
#print axioms SignedRead.append
#print axioms SignedRead.value
#print axioms SignedRead.exactScore
#print axioms SignedRead.depth
