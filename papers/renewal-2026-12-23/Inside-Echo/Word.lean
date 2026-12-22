import Mathlib

/-! Products are unphased here. Multiplication by -i turns each pair into a sign. -/
namespace Word
variable {R : Type*} [Ring R]

theorem pairSquare (A B : R) (a : A*A=1) (b : B*B=1) (p : B*A= -(A*B)) :
    A*B*(A*B) = -1 := by
  calc
    _ = A*(B*A)*B := by simp only [mul_assoc]
    _ = -1 := by rw [p, mul_neg, neg_mul, ← mul_assoc, a, one_mul, b]

theorem flipOwn (A B : R) (a : A*A=1) (p : B*A= -(A*B)) :
    A*(A*B)*A = -(A*B) := by
  rw [← mul_assoc,a,one_mul,p]

theorem passOther (A B C : R) (p : C*A= -(A*C)) (q : C*B= -(B*C)) :
    C*(A*B) = A*B*C := by
  rw [← mul_assoc,p,neg_mul,mul_assoc,q,mul_neg,neg_neg,mul_assoc]

theorem twoSlots (A B C D : R) (p : C*A= -(A*C)) (q : C*B= -(B*C))
    (s : D*A= -(A*D)) (t : D*B= -(B*D)) :
    C*D*(A*B) = A*B*(C*D) := by
  rw [mul_assoc,passOther A B D s t,←mul_assoc,passOther A B C p q,mul_assoc (A*B)]

theorem wrap (A B C D : R) (S : R →+* R) (p : B*A= -(A*B)) (u : S C=B) (v : S D= -A) :
    S (C*D) = A*B := by
  rw [map_mul,u,v,mul_neg,p,neg_neg]

theorem dimension {ι V : Type*} [Fintype ι] [Fintype V]
    (word : V → (ι → Bool))
    (flips : ∀ x y : ι → Bool, Nonempty ({v // word v = x} ≃ {v // word v = y})) :
    2 ^ Fintype.card ι ∣ Fintype.card V := by
  classical
  let w : ι → Bool := fun _ => false
  let d := Fintype.card {v // word v = w}
  have eq : ∀ x, Fintype.card {v // word v = x} = d :=
    fun x => Fintype.card_congr (Classical.choice (flips x w))
  have e := Fintype.card_congr (Equiv.sigmaFiberEquiv word)
  refine ⟨d, ?_⟩
  rw [← e, Fintype.card_sigma]
  simp [eq]

theorem conditionalProjection (A B : R) (a : A*A=1) (c : R)
    (p : A*B+B*A = c+c) :
    (1+A)*B*(1+A) = (c+c)*(1+A) := by
  calc
    _ = (A*B+B*A)*(1+A) + B - B*(A*A) := by noncomm_ring
    _ = _ := by rw [p,a,mul_one,add_sub_cancel_right]

theorem selectiveErase (A B : R) (a : A*A=1) (p : A*B= -(B*A)) :
    (1+A)*B*(1+A) = 0 := by
  rw [conditionalProjection A B a 0 (by rw [p,neg_add_cancel,add_zero]),zero_add,zero_mul]

end Word

#print axioms Word.pairSquare
#print axioms Word.flipOwn
#print axioms Word.passOther
#print axioms Word.twoSlots
#print axioms Word.wrap
#print axioms Word.dimension
#print axioms Word.conditionalProjection
#print axioms Word.selectiveErase
