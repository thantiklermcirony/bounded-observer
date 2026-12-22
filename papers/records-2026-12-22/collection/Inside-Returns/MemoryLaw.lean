import ReturnTest
noncomputable section
open Matrix QuietLift PortMoment ReturnTest ReadBack
open scoped ComplexOrder
namespace MemoryLaw
variable {X F : Type*} [Fintype X] [Fintype F] [DecidableEq X] [DecidableEq F]
  {J : Matrix F X ℂ} {W U : Sq F} {E : X → Sq F} {p : Matrix Unit X ℂ} {K : Sq X}

def minimal (J : Matrix F X ℂ) (W : Sq F) : Prop :=
  ∃ S T : Sq X, Wᴴ * J = J * S + (W * J) * T
def reset (J : Matrix F X ℂ) (W : Sq F) : Prop :=
  ∀ Z : Matrix F X ℂ, W * Z = Z → block J W * (Jᴴ * Z) = Jᴴ * Z
def conditions (J : Matrix F X ℂ) (W : Sq F) : Prop :=
  minimal J W ∧ (recordAt J W 2)ᴴ = recordAt J W 2 ∧ reset J W

omit [Fintype X] [DecidableEq X] [DecidableEq F] in
theorem opposite (J : Matrix F X ℂ) (W : Sq F) :
    Jᴴ * (Wᴴ * J) = (block J W)ᴴ := by
  simp only [block,conjTranspose_mul,conjTranspose_conjTranspose,Matrix.mul_assoc]

omit [Fintype X] [DecidableEq X] [DecidableEq F] in
theorem tight {P Q : Matrix F X ℂ}
    (g : Pᴴ*P = Qᴴ*Q) (e : Pᴴ*Q = Qᴴ*Q) : P = Q := by
  have a := congrArg Matrix.conjTranspose e
  simp only [conjTranspose_mul,conjTranspose_conjTranspose] at a
  apply sub_eq_zero.mp
  rw [← Matrix.conjTranspose_mul_self_eq_zero,conjTranspose_sub,
    Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,g,e,a,sub_self]

theorem paired (iso : Jᴴ * J = 1) (l : Wᴴ*W = 1)
    (r : W*Wᴴ = 1) (b : (block J W)ᴴ = block J W)
    (f : (recordAt J W 2)ᴴ = recordAt J W 2) {S T : Sq X}
    (a : Wᴴ * J = J * S + (W * J) * T) :
    recordAt J W 2 * (1+T) = 1+T := by
  have u : 1 = block J W * S + recordAt J W 2 * T := by
    calc
      _ = Jᴴ * (W * (Wᴴ * J)) := by rw [← Matrix.mul_assoc W,r,Matrix.one_mul,iso]
      _ = _ := by
        rw [a,Matrix.mul_add,Matrix.mul_add,recordAt,sq,block]
        simp only [Matrix.mul_assoc]
  have v : recordAt J W 2 = block J W * S + T := by
    calc
      _ = Jᴴ * (Wᴴ * (Wᴴ * J)) := by
        rw [← f,recordAt,sq]
        simp only [conjTranspose_mul,conjTranspose_conjTranspose,Matrix.mul_assoc]
      _ = _ := by
        rw [a,Matrix.mul_add,Matrix.mul_add,← Matrix.mul_assoc Wᴴ J S,
          ← Matrix.mul_assoc Jᴴ,opposite,b,← Matrix.mul_assoc Wᴴ (W*J) T,
          ← Matrix.mul_assoc Wᴴ W J,l,Matrix.one_mul,← Matrix.mul_assoc Jᴴ J,iso,Matrix.one_mul]
  rw [Matrix.mul_add,Matrix.mul_one,add_comm (recordAt J W 2)]
  calc
    _ = recordAt J W 2 * T + (block J W * S + T) := by rw [v]
    _ = block J W * S + recordAt J W 2 * T + T := by abel
    _ = _ := by rw [← u]

theorem period (iso : Jᴴ * J = 1) (l : Wᴴ * W = 1) {Y : Sq X}
    (m : recordAt J W 2 * Y = Y) : W * (W * (J * Y)) = J * Y := by
  symm
  refine tight ?_ ?_
  · simp only [conjTranspose_mul,Matrix.mul_assoc]
    rw [← Matrix.mul_assoc Wᴴ W,l,Matrix.one_mul,← Matrix.mul_assoc Wᴴ W,l,Matrix.one_mul]
  · have a : Jᴴ * (W * (W * (J * Y))) = Y := by
      simpa only [recordAt,sq,Matrix.mul_assoc] using m
    rw [conjTranspose_mul,Matrix.mul_assoc,a,conjTranspose_mul,conjTranspose_mul,
      conjTranspose_mul]
    simp only [Matrix.mul_assoc]
    rw [← Matrix.mul_assoc Wᴴ W,l,Matrix.one_mul,← Matrix.mul_assoc Wᴴ W,l,Matrix.one_mul,
      ← Matrix.mul_assoc Jᴴ J,iso,Matrix.one_mul]


theorem keep (iso : Jᴴ * J = 1) (l : Wᴴ * W = 1) (b : (block J W)ᴴ = block J W)
    {Y : Sq X} (m : W * (W * (J * Y)) = J * Y) (z : reset J W) :
    W * (J * Y) = J * (block J W * Y) := by
  have e := z (J*Y+W*(J*Y)) (by rw [Matrix.mul_add,m,add_comm])
  have a : Jᴴ * (W * (J * Y)) = block J W * Y := by simp [block,Matrix.mul_assoc]
  rw [Matrix.mul_add,← Matrix.mul_assoc Jᴴ J,iso,Matrix.one_mul,a,Matrix.mul_add,
    add_comm Y] at e
  have f := add_left_cancel e
  have h : (J * (block J W * Y))ᴴ * (J * (block J W * Y)) = Yᴴ * Y := by
    rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Jᴴ J,iso,Matrix.one_mul,
      conjTranspose_mul,b,Matrix.mul_assoc,f]
  refine tight ?_ ?_
  · rw [h,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ W,l,Matrix.one_mul,
      conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Jᴴ J,iso,Matrix.one_mul]
  · have t := congrArg Matrix.conjTranspose a
    rw [conjTranspose_mul,conjTranspose_conjTranspose] at t
    rw [← Matrix.mul_assoc,t,h,conjTranspose_mul,b,Matrix.mul_assoc,f]

theorem select (iso : Jᴴ * J = 1) (l : Wᴴ * W = 1) (r : W * Wᴴ = 1)
    (b : (block J W)ᴴ = block J W) (c : conditions J W) : gap J W = 0 := by
  obtain ⟨⟨S,T,a⟩,f,z⟩ := c
  have g := keep iso l b (period iso l (paired iso l r b f a)) z
  have h := opposite J W
  rw [a,Matrix.mul_add,← Matrix.mul_assoc Jᴴ J,iso,Matrix.one_mul,
    ← Matrix.mul_assoc Jᴴ (W*J),b] at h
  change S + block J W * T = block J W at h
  rw [← Matrix.mul_assoc W J,Matrix.mul_add,Matrix.mul_one,Matrix.mul_add,Matrix.mul_one,
    Matrix.mul_add] at g
  rw [zero iso l r,two,two,b,Matrix.add_mul,a,Matrix.mul_add,eq_sub_of_add_eq h,Matrix.mul_sub]
  nth_rw 1 [eq_sub_of_add_eq g]
  abel

theorem required (iso : Jᴴ * J = 1) (l : Wᴴ * W = 1) (r : W * Wᴴ = 1)
    (b : (block J W)ᴴ = block J W) (g : gap J W = 0) : conditions J W := by
  have a := (zero iso l r).mp g
  rw [two,two,b,Matrix.add_mul] at a
  refine ⟨⟨block J W + block J W,-1,?_⟩,?_,?_⟩
  · rw [Matrix.mul_neg,Matrix.mul_one,← a]
    abel
  · rw [ReturnTest.forecast iso l r g 2,show 2=0+2 by rfl,sequenceOf,sequenceOf,sequenceOf,two,b]
    simp [conjTranspose_mul,b,Matrix.mul_add]
  · intro Z e
    have h := congrArg Matrix.conjTranspose a
    simp only [conjTranspose_mul,conjTranspose_add,conjTranspose_conjTranspose,b] at h
    have d : Wᴴ * Z = Z := by
      calc
        _ = Wᴴ * (W * Z) := by rw [e]
        _ = _ := by rw [← Matrix.mul_assoc,l,Matrix.one_mul]
    have t := congrArg (fun v : Matrix X F ℂ => v*Z) h
    simp only [Matrix.add_mul,Matrix.mul_assoc,e,d] at t
    ext i j
    have q := congrArg (fun A : Sq X => A i j) t
    simp only [Matrix.add_apply] at q
    linear_combination -q/2

theorem iff_zero (iso : Jᴴ * J = 1) (l : Wᴴ * W = 1) (r : W * Wᴴ = 1)
    (b : (block J W)ᴴ = block J W) : conditions J W ↔ gap J W = 0 :=
  ⟨select iso l r b,required iso l r b⟩

def choice (J : Matrix F X ℂ) (U : Sq F) : Prop :=
  conditions J (step J U) ∧
  ∀ (Z : Type) [Fintype Z] [DecidableEq Z] (L : Matrix Z X ℂ) (V : Sq Z),
    Lᴴ*L = 1 → Vᴴ*V = 1 → V*Vᴴ = 1 → block L V = block J U →
    (conditions L V ↔ ∀ n, recordAt L V n = recordAt J (step J U) n)

theorem choose (s : Calibrated J U E p K) : choice J U := by
  have a : block J (step J U) = block J U := by
    rw [← once,recordAt,returnLaw s,poly]
  have b := QuietLift.symmetric s
  refine ⟨required s.iso (unit s).1 (unit s).2 (by rw [a,b]) (exactWalk s),?_⟩
  intro Z _ _ L V i l r h
  rw [iff_zero i l r (by rw [h,b])]
  constructor
  · intro g n
    rw [ReturnTest.forecast i l r g,
      ReturnTest.forecast s.iso (unit s).1 (unit s).2 (exactWalk s),a,h]
  · intro f
    have d := exactWalk s
    unfold gap at *
    rw [f 2,h,← a]
    exact d
end MemoryLaw
#print axioms MemoryLaw.opposite
#print axioms MemoryLaw.tight
#print axioms MemoryLaw.paired
#print axioms MemoryLaw.period
#print axioms MemoryLaw.keep
#print axioms MemoryLaw.select
#print axioms MemoryLaw.required
#print axioms MemoryLaw.iff_zero
#print axioms MemoryLaw.choose
