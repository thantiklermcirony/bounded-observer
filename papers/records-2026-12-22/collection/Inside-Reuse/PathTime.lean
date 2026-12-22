import TwoRotors
noncomputable section
open Matrix QuietLift LocalMeter RemoteRead TwoLabs PairMotion
namespace PathTime
variable {F : Type*} [Fintype F] [DecidableEq F]

def legal (X : Sq F) := Xᴴ * X = 1 ∧ X * Xᴴ = 1

structure Prefix (F : Type*) [Fintype F] [DecidableEq F] where
  near : ℕ → Sq F → Prop
  grow : ∀ {m : ℕ} {A : Sq F}, near m A → near (m+1) A
  close : ∀ {m : ℕ} {A B : Sq F}, near m A → near m B → near m (A*B)
  dual : ∀ {m : ℕ} {A : Sq F}, near m A → near m Aᴴ

variable {C : Prefix F} {A B U V : Sq F}
def layer (C : Prefix F) (U : Sq F) : Prop :=
  legal U ∧ ∀ m, ∃ L R : Sq F, U=L*R ∧ C.near (m+1) L ∧ legal R ∧
    ∀ B : Sq F, C.near m B → R*B=B*R

inductive circuit (C : Prefix F) : ℕ → Sq F → Prop
  | idle : circuit C 0 1
  | append {n : ℕ} {U V : Sq F} : circuit C n U → layer C V → circuit C (n+1) (V*U)

theorem advance {m : ℕ} (h : layer C U) (b : C.near m B) :
    C.near (m+1) (U*B*Uᴴ) := by
  obtain ⟨L,R,rfl,e,k,p⟩ := h.2 m
  rw [conjTranspose_mul,Matrix.mul_assoc L R B,p B b,← Matrix.mul_assoc L B R,
    ← Matrix.mul_assoc,Matrix.mul_assoc (L*B) R,k.2,Matrix.mul_one]
  exact C.close (C.close e (C.grow b)) (C.dual e)

theorem combine (a : legal U) (b : legal V) : legal (U*V) := by
  unfold legal
  rw [conjTranspose_mul,← Matrix.mul_assoc,Matrix.mul_assoc Vᴴ Uᴴ,a.1,
    Matrix.mul_one,b.1,← Matrix.mul_assoc (U*V) Vᴴ Uᴴ,Matrix.mul_assoc U V Vᴴ,b.2,
    Matrix.mul_one,a.2]
  exact ⟨rfl,rfl⟩

theorem rangeBound {n m : ℕ} (h : circuit C n U) (b : C.near m B) :
    legal U ∧ C.near (m+n) (U*B*Uᴴ) := by
  induction h with
  | idle => simp [legal,b]
  | @append n U V _ h ih =>
    refine ⟨combine h.1 ih.1,?_⟩
    simpa only [conjTranspose_mul,Matrix.mul_assoc, Nat.add_assoc] using advance h ih.2

def far (C : Prefix F) (d : ℕ) (P : Sq F) :=
  ∀ k, k < d → ∀ X, C.near k X → P*X=X*P

def flip (M : Matrix F Space ℂ) (X : Sq F) :=
  legal X ∧ X * (M * prep false true) = M * prep true true

theorem commute {n d : ℕ} {M : Matrix F Space ℂ} (h : circuit C n U)
    (f : flip M A) (u : C.near 0 A) (g : far C d B) (dn : n+n<d) :
    contrast M U B = 0 := by
  have t := rangeBound h u
  have q : C.near (n+n) ((U^2)*A*(U^2)ᴴ) := by
    have b := (rangeBound h t.2).2
    rw [zero_add] at b
    rw [sq,conjTranspose_mul]
    simpa only [Matrix.mul_assoc] using b
  let Z := U^2*A*(U^2)ᴴ
  have p : legal (U^2) := by rw [sq];exact combine t.1 t.1
  have j : legal (U^2)ᴴ := by
    rw [legal,conjTranspose_conjTranspose]
    exact ⟨p.2,p.1⟩
  have z : legal Z := combine (combine p f.1) j
  have r : Z*U^2=U^2*A := by rw [show Z=U^2*A*(U^2)ᴴ from rfl,Matrix.mul_assoc,p.1,Matrix.mul_one]
  have e : B*(U^2*(M*prep true true)) = Z*(B*(U^2*(M*prep false true))) := by
    rw [← f.2,← Matrix.mul_assoc (U^2) A,← r,Matrix.mul_assoc Z,← Matrix.mul_assoc B Z,
      g _ dn _ q,Matrix.mul_assoc]
  simp only [contrast,readout,e,LocalMeter.iso z.1,sub_self]

theorem depth {n d : ℕ} {M : Matrix F Space ℂ} (h : circuit C n U)
    (f : flip M A) (u : C.near 0 A) (g : far C d B) (l : 0 < contrast M U B) :
    d ≤ 2*n := by
  by_contra! k
  rw [two_mul] at k
  rw [commute h f u g k] at l
  exact (lt_irrefl _) l

theorem tight (r : ℕ) : 4*r+3 ≤ 2*(2*r+2) ∧
    ∀ n, 4*r+3 ≤ 2*n → 2*r+2 ≤ n := by
  constructor
  · omega
  · intro n h;omega

end PathTime
#print axioms PathTime.advance
#print axioms PathTime.combine
#print axioms PathTime.rangeBound
#print axioms PathTime.commute
#print axioms PathTime.depth
#print axioms PathTime.tight
