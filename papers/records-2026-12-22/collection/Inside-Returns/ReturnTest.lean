import PortMoment
noncomputable section
open Matrix QuietLift ReadBack PortMoment
open scoped ComplexOrder
namespace ReturnTest
variable {X F : Type*} [Fintype X] [Fintype F] [DecidableEq X] [DecidableEq F]
  {J : Matrix F X ℂ} {W U : Sq F} {E : X → Sq F} {p : Matrix Unit X ℂ} {K : Sq X}

def two (B : Sq X) := B+Bᴴ
def gap (J : Matrix F X ℂ) (W : Sq F) :=
  trace (two (recordAt J W 2) + 1 + 1) - trace (two (block J W)^2)
def residue (J : Matrix F X ℂ) (W : Sq F) := two W * J - J * two (block J W)

omit [Fintype X] [DecidableEq X] in
theorem herm (B : Sq X) : (two B)ᴴ = two B := by simp [two,add_comm]

omit [Fintype X] [DecidableEq X] [DecidableEq F] in
theorem picked (J : Matrix F X ℂ) (W : Sq F) :
    Jᴴ * (two W * J) = two (block J W) := by
  simp only [two,block,conjTranspose_mul,conjTranspose_conjTranspose,Matrix.add_mul,
    Matrix.mul_add,Matrix.mul_assoc]

omit [Fintype X] in
theorem twice (iso : Jᴴ * J = 1) (l : Wᴴ*W = 1) (r : W*Wᴴ = 1) :
    Jᴴ * (two W ^ 2 * J) = two (recordAt J W 2) + 1 + 1 := by
  have a : two W ^ 2 = two (W^2) + 1 + 1 := by
    simp only [two,sq,conjTranspose_mul,Matrix.add_mul,Matrix.mul_add,l,r]
    abel
  rw [a,Matrix.add_mul,Matrix.add_mul,Matrix.one_mul,Matrix.mul_add,Matrix.mul_add,
    iso,picked]
  rfl

theorem witness (iso : Jᴴ * J = 1) (l : Wᴴ*W = 1) (r : W*Wᴴ = 1) :
    gap J W = trace ((residue J W)ᴴ * residue J W) := by
  let S := two (block J W)
  have a : (two W * J)ᴴ * (two W * J) = two (recordAt J W 2) + 1 + 1 := by
    rw [conjTranspose_mul,herm,Matrix.mul_assoc,← Matrix.mul_assoc (two W),← sq,twice iso l r]
  have b : (J * S)ᴴ * (two W * J) = S^2 := by
    rw [conjTranspose_mul,Matrix.mul_assoc,picked]
    unfold S
    rw [herm,sq]
  have c : (two W * J)ᴴ * (J * S) = S^2 := by
    have e := congrArg Matrix.conjTranspose b
    rw [conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_pow] at e
    unfold S at *
    rwa [herm] at e
  have d : (J*S)ᴴ * (J*S) = S^2 := by
    rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Jᴴ,iso,Matrix.one_mul]
    unfold S
    rw [herm,sq]
  unfold residue gap
  rw [conjTranspose_sub,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,a,b,c,d,sub_self,
    sub_zero,trace_sub]

theorem zero (iso : Jᴴ * J = 1) (l : Wᴴ*W = 1) (r : W*Wᴴ = 1) :
    gap J W = 0 ↔ two W * J = J * two (block J W) := by
  rw [witness iso l r,trace_conjTranspose_mul_self_eq_zero_iff,residue,sub_eq_zero]

def sequenceOf (B : Sq X) : ℕ → Sq X
  | 0 => 1
  | 1 => B
  | n+2 => sequenceOf B (n+1) * two B - sequenceOf B n

theorem forecast (iso : Jᴴ * J = 1) (l : Wᴴ*W = 1) (r : W*Wᴴ = 1)
    (g : gap J W = 0) (n : ℕ) : recordAt J W n = sequenceOf (block J W) n := by
  have h := (zero iso l r).mp g
  have eq : W * (W * J) = W * J * two (block J W) - J := by
    have a := congrArg (fun L : Matrix F X ℂ => W * L) h
    unfold two at a
    rw [Matrix.add_mul,Matrix.mul_add,← Matrix.mul_assoc W Wᴴ,r,Matrix.one_mul,
      ← Matrix.mul_assoc W J] at a
    exact eq_sub_of_add_eq a
  unfold recordAt
  induction n using Nat.twoStepInduction with
  | zero => simp [sequenceOf,iso]
  | one => rw [pow_one,sequenceOf,block]
  | more n ih il =>
    rw [pow_succ,pow_succ,Matrix.mul_assoc,Matrix.mul_assoc,eq,Matrix.mul_sub,Matrix.mul_sub,
      ← Matrix.mul_assoc (W ^ n),← Matrix.mul_assoc (Jᴴ) _ (two _),ih]
    rw [pow_succ,Matrix.mul_assoc (W ^ n)] at il
    rw [il,sequenceOf]

omit [Fintype X] [DecidableEq X] in
theorem once (J : Matrix F X ℂ) (W : Sq F) :
    recordAt J W 1 = block J W := by rw [recordAt,pow_one,block]

theorem exactWalk (s : Calibrated J U E p K) : gap J (step J U) = 0 := by
  rw [zero s.iso (unit s).1 (unit s).2,← once,recordAt,returnLaw s,poly,two,two,
    QuietLift.symmetric s]
  have a : (step J U)ᴴ * J = U * J := by
    rw [step,conjTranspose_mul,s.herm,show (mirror J)ᴴ = mirror J by simp [mirror],
      Matrix.mul_assoc,(ready s.iso).1]
  rw [Matrix.add_mul,a]
  simp only [step,mirror,block,Matrix.sub_mul,Matrix.add_mul,Matrix.one_mul,
    Matrix.mul_add,Matrix.mul_assoc]
  abel

def determined (J : Matrix F X ℂ) (U : Sq F) : Prop :=
  ∀ (Z : Type) [Fintype Z] [DecidableEq Z] (L : Matrix Z X ℂ) (V : Sq Z),
    Lᴴ * L = 1 → Vᴴ*V = 1 → V*Vᴴ = 1 →
    ((recordAt L V 1 = recordAt J (step J U) 1 ∧
      trace (two (recordAt L V 2)) = trace (two (recordAt J (step J U) 2))) ↔
     ∀ n, recordAt L V n = recordAt J (step J U) n)

theorem enough (s : Calibrated J U E p K) : determined J U := by
  intro Z _ _ L V iso l r
  constructor
  · rintro ⟨a,b⟩
    rw [once,once] at a
    have g : gap L V = 0 := by
      have e := exactWalk s
      unfold gap at *
      rw [trace_add,trace_add,a,b]
      rwa [trace_add,trace_add] at e
    intro k
    rw [forecast iso l r g,forecast s.iso (unit s).1 (unit s).2 (exactWalk s),a]
  · intro q
    exact ⟨q 1, by rw [q 2]⟩
end ReturnTest
#print axioms ReturnTest.herm
#print axioms ReturnTest.picked
#print axioms ReturnTest.twice
#print axioms ReturnTest.witness
#print axioms ReturnTest.zero
#print axioms ReturnTest.forecast
#print axioms ReturnTest.once
#print axioms ReturnTest.exactWalk
#print axioms ReturnTest.enough
