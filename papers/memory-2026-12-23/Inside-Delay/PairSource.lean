import Mathlib
open Matrix
noncomputable section
namespace PairSource

abbrev Site := Fin 3
abbrev Word := Site × Site
abbrev Small := Matrix Site Site ℂ
abbrev Big := Matrix Word Word ℂ

def link (u v : Word) : Prop :=
  (u = (1,1) ∧ (v = (0,2) ∨ v = (2,0))) ∨
  (v = (1,1) ∧ (u = (0,2) ∨ u = (2,0)))
instance (u v : Word) : Decidable (link u v) := by unfold link; infer_instance
def C : Big := Matrix.of fun u v => if link u v then 1 else 0
def same (A : Small) : Big :=
  Matrix.of fun u v => (if u.2 = v.2 then A u.1 v.1 else 0) +
    (if u.1 = v.1 then A u.2 v.2 else 0)
def joint (A : Small) : Big := Matrix.of fun u v => A u.1 v.1 * A u.2 v.2
def clear (A : Small) := ∀ i j, i ≠ j → A i j = 0

variable {A : Small}

theorem clearOf (h : A.IsHermitian) (a : A 0 1 = 0) (b : A 2 1 = 0)
    (c : A 0 2 = 0) : clear A := by
  have e (i j : Site) (x : A i j = 0) : A j i = 0 := by
    rw [← h.eq,Matrix.conjTranspose_apply,x,star_zero]
  intro i j d
  fin_cases i <;> fin_cases j <;> first | exact (d rfl).elim | exact a | exact b | exact c | exact e 0 1 a | exact e 2 1 b | exact e 0 2 c

theorem inside (M : Big) (h : M*C=C*M) (i : Word)
    (a : i ≠ (0,2)) (b : i ≠ (2,0)) (c : i ≠ (1,1)) :
    M i (1,1) = 0 ∧ M i (0,2) + M i (2,0) = 0 := by
  have u := congrArg (fun U : Big => U i (0,2)) h
  have v := congrArg (fun U : Big => U i (1,1)) h
  simp [Matrix.mul_apply,Fintype.sum_prod_type,Fin.sum_univ_succ,C,link,a,b,c] at u v
  exact ⟨u,v⟩

theorem balance (M : Big) (h : M*C=C*M) :
    M (1,1) (1,1) = M (0,2) (0,2) + M (2,0) (0,2) := by
  have u := congrArg (fun U : Big => U (1,1) (0,2)) h
  simpa [Matrix.mul_apply,Fintype.sum_prod_type,Fin.sum_univ_succ,C,link] using u

theorem additive (h : A.IsHermitian) (inv : same A*C=C*same A) :
    clear A ∧ 2*A 1 1=A 0 0+A 2 2 := by
  have a := (inside _ inv (0,1) (by decide) (by decide) (by decide)).1
  have b := (inside _ inv (2,1) (by decide) (by decide) (by decide)).1
  have c := (inside _ inv (0,0) (by decide) (by decide) (by decide)).2
  have d := balance _ inv
  simp [same] at a b c d
  exact ⟨clearOf h a b c, by rw [two_mul]; exact d⟩

/-- The last hypothesis on a zero diagonal entry follows from positivity. -/
theorem product (h : A.IsHermitian) (z : A 0 0 = 0 → A 0 2 = 0)
    (inv : joint A*C=C*joint A) :
    clear A ∧ A 1 1*A 1 1=A 0 0*A 2 2 := by
  have a := (inside _ inv (0,0) (by decide) (by decide) (by decide)).1
  have b := (inside _ inv (2,2) (by decide) (by decide) (by decide)).1
  have c := (inside _ inv (0,0) (by decide) (by decide) (by decide)).2
  have d := balance _ inv
  simp only [joint,Matrix.of_apply] at a b c d
  have e : A 0 0 * A 0 2 = 0 := by linear_combination c/2
  have f : A 0 2 = 0 := (mul_eq_zero.mp e).elim z id
  rw [f,mul_zero,add_zero] at d
  exact ⟨clearOf h ((mul_eq_zero.mp a).elim id id) ((mul_eq_zero.mp b).elim id id) f,d⟩

theorem diagonal (f : Word → ℂ) (eq : f (1,1) = f (0,2)) (sym : f (2,0) = f (0,2)) :
    Matrix.diagonal f*C = C*Matrix.diagonal f := by
  ext i j
  rw [Matrix.diagonal_mul,Matrix.mul_diagonal]
  by_cases l : link i j
  · have a : f i = f j := by
      rcases l with ⟨rfl,rfl|rfl⟩|⟨rfl,rfl|rfl⟩ <;> simp [eq,sym]
    rw [a,mul_comm]
  · simp [C,l]

theorem canAdd (e : Site → ℂ) (h : 2*e 1=e 0+e 2) :
    same (Matrix.diagonal e)*C=C*same (Matrix.diagonal e) := by
  have t : same (Matrix.diagonal e) = Matrix.diagonal (fun v : Word => e v.1 + e v.2) := by
    ext ⟨i,j⟩ ⟨k,l⟩
    by_cases a : i=k <;> by_cases b : j=l <;> simp [same,Matrix.diagonal_apply,a,b]
  rw [t]
  exact diagonal _ (by simpa [two_mul] using h) (add_comm _ _)

theorem canMultiply (p : Site → ℂ) (h : p 1*p 1=p 0*p 2) :
    joint (Matrix.diagonal p)*C=C*joint (Matrix.diagonal p) := by
  have t : joint (Matrix.diagonal p) = Matrix.diagonal (fun v : Word => p v.1 * p v.2) := by
    ext ⟨i,j⟩ ⟨k,l⟩
    by_cases a : i=k <;> by_cases b : j=l <;> simp [joint,Matrix.diagonal_apply,a,b]
  rw [t]
  exact diagonal _ h (mul_comm _ _)

end PairSource

#print axioms PairSource.clearOf
#print axioms PairSource.inside
#print axioms PairSource.balance
#print axioms PairSource.additive
#print axioms PairSource.product
#print axioms PairSource.diagonal
#print axioms PairSource.canAdd
#print axioms PairSource.canMultiply
