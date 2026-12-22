import Mathlib
namespace Sectors

variable {A : Type} {E : A → ℤ} {s : A → ℤ}

def Safe (E s : A → ℤ) : Prop := ∀ x y, E x = E y → s x = s y

def Stationary (E : A → ℤ) (R : A → A → ℂ) : Prop :=
  ∀ x y, E x ≠ E y → R x y = 0

theorem endpoint [Fintype A] (binary : ∀ i, s i = 1 ∨ s i = -1)
    (ok : Safe E s) (R : A → A → ℂ) (h : Stationary E R) :
    (∑ x, ∑ y, (s x : ℂ)*R x y*(s y : ℂ)) = ∑ x, ∑ y, R x y := by
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  by_cases he : E i = E j
  · rw [ok i j he]
    rcases binary j with hj|hj <;> simp [hj]
  · simp [h i j he]

def Opposite (E s : A → ℤ) : Prop :=
  ∃ i j, E i = E j ∧ s i = 1 ∧ s j = -1

theorem criterion (binary : ∀ i, s i = 1 ∨ s i = -1) :
    Safe E s ↔ ¬ Opposite E s := by
  constructor
  · rintro ok ⟨i,j,he,hi,hj⟩
    have := ok i j he
    omega
  · intro no i j he
    rcases binary i with hi|hi <;> rcases binary j with hj|hj
    · exact hi.trans hj.symm
    · exact False.elim (no ⟨i,j,he,hi,hj⟩)
    · exact False.elim (no ⟨j,i,he.symm,hj,hi⟩)
    · exact hi.trans hj.symm

/-- Unnormalised outer product of the sum (q=1) or difference (q=-1). -/
noncomputable def pair [DecidableEq A] (i j : A) (q : ℂ) (x y : A) : ℂ :=
  (if x=i then 1 else if x=j then q else 0) *
  (if y=i then 1 else if y=j then q else 0)

theorem still [DecidableEq A] {i j : A} (he : E i = E j) (q : ℂ) :
    Stationary E (pair i j q) := by
  intro x y h
  unfold pair
  split_ifs <;> grind

theorem contrast [DecidableEq A] [Fintype A] {i j : A} (ne : i ≠ j)
    (w : A → ℂ) (q : ℂ) :
    (∑ x, ∑ y, w x * pair i j q x y * w y) = (w i + q*w j)^2 := by
  have f : (∑ x, w x * (if x=i then 1 else if x=j then q else 0)) = w i + q*w j := by
    have g (x : A) : w x * (if x=i then 1 else if x=j then q else 0) =
        (if x=i then w i else 0) + (if x=j then q*w j else 0) := by
      split_ifs <;> grind
    simp_rw [g]
    simp [Finset.sum_add_distrib]
  conv_rhs => rw [← f, sq, Finset.sum_mul_sum]
  apply Finset.sum_congr rfl
  intro x _
  apply Finset.sum_congr rfl
  intro y _
  unfold pair
  ring

theorem witness [DecidableEq A] [Fintype A] (bad : Opposite E s) :
    ∃ i j, i ≠ j ∧ Stationary E (pair i j 1) ∧ Stationary E (pair i j (-1)) ∧
      (∑ x, ∑ y, pair i j 1 x y) = 4 ∧ (∑ x, ∑ y, pair i j (-1) x y) = 0 ∧
      (∑ x, ∑ y, (s x : ℂ)*pair i j 1 x y*(s y : ℂ)) = 0 ∧
      (∑ x, ∑ y, (s x : ℂ)*pair i j (-1) x y*(s y : ℂ)) = 4 := by
  obtain ⟨i,j,h,hi,hj⟩ := bad
  have ne : i ≠ j := by rintro rfl; omega
  refine ⟨i,j,ne,still h 1,still h (-1),?_,?_,?_,?_⟩
  · simpa using (show (∑ x, ∑ y, (1:ℂ)*pair i j 1 x y*1) = 4 by
      rw [contrast ne (fun _ => 1)]; norm_num)
  · simpa using (show (∑ x, ∑ y, (1:ℂ)*pair i j (-1) x y*1) = 0 by
      rw [contrast ne (fun _ => 1)]; norm_num)
  · rw [contrast ne (fun i => (s i : ℂ))]
    norm_num [hi,hj]
  · rw [contrast ne (fun i => (s i : ℂ))]
    norm_num [hi,hj]

end Sectors

#print axioms Sectors.endpoint
#print axioms Sectors.criterion
#print axioms Sectors.still
#print axioms Sectors.contrast
#print axioms Sectors.witness
