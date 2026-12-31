import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

namespace Span485
open Module Submodule
variable {K V W α : Type} [Field K] [AddCommGroup V] [Module K V]
   [AddCommGroup W] [Module K W]

def run (T : α → Module.End K V) (x : V) (w : List α) : V :=
  w.foldr (fun i y => T i y) x

def reach (T : α → Module.End K V) (x : V) (k : ℕ) : Submodule K V :=
  span K {y | ∃ w : List α, w.length ≤ k ∧ run T x w = y}

theorem seed (T : α → Module.End K V) (x : V) (k : ℕ) :
    x ∈ reach T x k :=
  subset_span ⟨[],Nat.zero_le _,rfl⟩

theorem larger (T : α → Module.End K V) (x : V) {k l : ℕ} (h : k ≤ l) :
    reach T x k ≤ reach T x l := by
  apply span_le.mpr
  rintro _ ⟨w,hw,rfl⟩
  exact subset_span ⟨w,hw.trans h,rfl⟩

theorem advance (T : α → Module.End K V) (x : V) (k : ℕ) (i : α) :
    reach T x k ≤ (reach T x (k+1)).comap (T i) := by
  apply span_le.mpr
  rintro _ ⟨w,hw,rfl⟩
  exact subset_span ⟨i::w,Nat.succ_le_succ hw,rfl⟩

theorem stable (T : α → Module.End K V) (x : V) (k : ℕ)
    (e : reach T x (k+1) ≤ reach T x k) (w : List α) :
    run T x w ∈ reach T x k := by
  induction w with
  | nil => exact seed _ _ _
  | cons i w ih => exact e (advance T x k i ih)

variable [FiniteDimensional K V]

theorem progression (T : α → Module.End K V) (x : V) (hx : x ≠ 0) (k : ℕ) :
    k < finrank K (reach T x k) ∨ ∀ w, run T x w ∈ reach T x k := by
  induction k with
  | zero =>
    left
    apply finrank_pos_iff.mpr
    exact ⟨⟨x, seed _ _ _⟩,0,fun e => hx (congrArg Subtype.val e)⟩
  | succ k prev =>
    have h := larger T x (Nat.le_succ k)
    rcases prev with prev|prev
    · by_cases e : finrank K (reach T x (k+1)) ≤ finrank K (reach T x k)
      · exact Or.inr (fun w => h (stable T x k (Submodule.eq_of_le_of_finrank_le h e).ge w))
      · left
        omega
    · exact Or.inr (fun w => h (prev w))

theorem propagate (T : α → Module.End K V) (x : V) (hx : x ≠ 0)
    (o : V →ₗ[K] K) (k : ℕ) (b : finrank K (reach T x (k+1)) ≤ k+1)
    (h : ∀ w : List α, w.length ≤ k → o (run T x w) = 0) :
    ∀ w, o (run T x w) = 0 := by
  have obs : reach T x k ≤ o.ker := by
    apply span_le.mpr
    rintro _ ⟨w,hw,rfl⟩
    exact h w hw
  rcases progression T x hx k with e|e
  · have t := Submodule.eq_of_le_of_finrank_le (larger T x (Nat.le_succ k)) (b.trans e)
    exact fun w => obs (stable T x k t.ge w)
  · exact fun w => obs (e w)

variable [FiniteDimensional K W]
def pair (T : α → Module.End K V) (U : α → Module.End K W) (i : α) :=
  (T i).prodMap (U i)

omit [FiniteDimensional K V] [FiniteDimensional K W] in
theorem together (T : α → Module.End K V) (U : α → Module.End K W) (x : V) (y : W)
    (w : List α) : run (pair T U) (x,y) w = (run T x w,run U y w) := by
  induction w with
  | nil => rfl
  | cons i w ih =>
    change pair T U i (run (pair T U) (x,y) w) = _
    rw [ih]
    rfl

theorem compare (T : α → Module.End K V) (U : α → Module.End K W)
    (x : V) (y : W) (hx : x ≠ 0) (o : V →ₗ[K] K) (p : W →ₗ[K] K)
    (k : ℕ) (b : finrank K V + finrank K W ≤ k+1)
    (h : ∀ w : List α, w.length ≤ k → o (run T x w) = p (run U y w)) :
    ∀ w, o (run T x w) = p (run U y w) := by
  have nz : (x,y) ≠ 0 := fun e => hx (congrArg Prod.fst e)
  have lim := (reach (pair T U) (x,y) (k+1)).finrank_le
  rw [Module.finrank_prod] at lim
  have z := propagate (pair T U) (x,y) nz (o.coprod (-p)) k (lim.trans b)
  simp only [together,LinearMap.coprod_apply,LinearMap.neg_apply,← sub_eq_add_neg,sub_eq_zero] at z
  exact z h

end Span485

#print axioms Span485.seed
#print axioms Span485.larger
#print axioms Span485.advance
#print axioms Span485.stable
#print axioms Span485.progression
#print axioms Span485.propagate
#print axioms Span485.together
#print axioms Span485.compare
