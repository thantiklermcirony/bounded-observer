import OutsideWrite
noncomputable section
open Matrix
open scoped Kronecker
namespace ExchangeCut

abbrev Sq (I : Type*) := Matrix I I ℂ
abbrev Pair (A B : Type*) := (A × B) × (A × B)
variable {A B : Type*}

def flip (u : Pair A B) : Pair A B := ((u.2.1,u.1.2),(u.1.1,u.2.2))

def split (V : Sq (A × B)) := ∃ L : Sq A, ∃ R : Sq B, V = L ⊗ₖ R

variable [DecidableEq A] [DecidableEq B]

def exchange (A B : Type*) [DecidableEq A] [DecidableEq B] : Sq (Pair A B) :=
  Matrix.of fun i j => if flip i = j then 1 else 0

omit [DecidableEq A] [DecidableEq B] in
theorem reverse (i j : Pair A B) : flip i = j ↔ i = flip j := by
  constructor <;> intro h
  · rw [← h]
    rfl
  · rw [h]
    rfl

theorem herm : (exchange A B)ᴴ = exchange A B := by
  ext i j
  have e : flip j = i ↔ flip i = j := (reverse j i).trans eq_comm
  by_cases h : flip i = j
  · simp [exchange,h,e.mpr h]
  · simp [exchange,h,mt e.mp h]

variable [Fintype A] [Fintype B]

theorem left (X : Sq (Pair A B)) (i j : Pair A B) :
    (exchange A B * X) i j = X (flip i) j := by
  simp [Matrix.mul_apply,exchange,ite_mul]

theorem right (X : Sq (Pair A B)) (i j : Pair A B) :
    (X * exchange A B) i j = X i (flip j) := by
  simp [Matrix.mul_apply,exchange,reverse,mul_ite]

theorem twice : exchange A B * exchange A B = 1 := by
  ext i j
  rw [left,Matrix.one_apply]
  rfl

theorem cut (V : Sq (A × B)) :
    exchange A B * (V ⊗ₖ V) = (V ⊗ₖ V) * exchange A B ↔ split V := by
  constructor
  · intro e
    by_cases z : V = 0
    · exact ⟨0,0,by simp [z]⟩
    obtain ⟨⟨c,k⟩,⟨d,l⟩,v⟩ : ∃ i j, V i j ≠ 0 := by
      by_contra! h
      exact z (Matrix.ext h)
    refine ⟨Matrix.of fun a b => V (a,k) (b,l),
      Matrix.of fun i j => V (c,i) (d,j) / V (c,k) (d,l), ?_⟩
    ext ⟨a,i⟩ ⟨b,j⟩
    rw [Matrix.kronecker_apply,of_apply,of_apply,← mul_div_assoc,eq_div_iff v]
    have q := congrArg (fun M : Sq (Pair A B) => M ((c,i),(a,k)) ((b,j),(d,l))) e
    simp only [left,right,flip,Matrix.kronecker_apply] at q
    exact q.trans (mul_comm _ _)
  · rintro ⟨L,R,rfl⟩
    ext ⟨⟨a,i⟩,⟨c,k⟩⟩ ⟨⟨b,j⟩,⟨d,l⟩⟩
    simp only [left,right,flip,Matrix.kronecker_apply]
    ring

theorem factor (V : Sq (A × B)) (u : V ∈ unitaryGroup (A × B) ℂ) :
    (V ⊗ₖ V)ᴴ * exchange A B * (V ⊗ₖ V) = exchange A B ↔ split V := by
  have a : (V ⊗ₖ V)ᴴ * (V ⊗ₖ V) = 1 := by
    rw [conjTranspose_kronecker,← mul_kronecker_mul,← star_eq_conjTranspose,
      mem_unitaryGroup_iff'.mp u,one_kronecker_one]
  have b : (V ⊗ₖ V) * (V ⊗ₖ V)ᴴ = 1 := by
    rw [conjTranspose_kronecker,← mul_kronecker_mul,← star_eq_conjTranspose,
      mem_unitaryGroup_iff.mp u,one_kronecker_one]
  rw [← cut,Matrix.mul_assoc]
  constructor
  · intro h
    rw [← Matrix.one_mul (exchange A B * (V ⊗ₖ V)),← b,Matrix.mul_assoc,h]
  · intro h
    rw [h,← Matrix.mul_assoc,a,Matrix.one_mul]

end ExchangeCut

#print axioms ExchangeCut.reverse
#print axioms ExchangeCut.herm
#print axioms ExchangeCut.left
#print axioms ExchangeCut.right
#print axioms ExchangeCut.twice
#print axioms ExchangeCut.cut
#print axioms ExchangeCut.factor
