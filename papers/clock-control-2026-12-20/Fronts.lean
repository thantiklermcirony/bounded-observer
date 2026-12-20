import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Response differences in a basis of four conserved normals. There are
   twelve reference states. Each single row is measured across one face.
   Sums of adjacent rows use four further orientations around a cycle.
   G subtracts the common output at the zero state. -/
namespace Fronts
abbrev I := Fin 4
abbrev Row := I → ℝ
abbrev Table := I → Row
def Sym (X : Table) := ∀ a b, X a b = X b a
def Adj (i j : I) := i.val % 2 ≠ j.val % 2
instance (i j : I) : Decidable (Adj i j) := by unfold Adj; infer_instance
def unitRow (j : I) : Row := fun a => if a = j then 1 else 0
def eye : Table := unitRow
def cell (i j : I) : Table := fun a =>
  if a = i then unitRow j else if a = j then unitRow i else 0
def Basic (X : Table) : Prop := X = 0 ∨ X = eye ∨ ∃ i j, X = cell i j
def Tests (G : Table → Table) : Prop :=
  G 0 = 0 ∧ (∀ X, Basic X → Sym (G X)) ∧
  (∀ X Y, Basic X → Basic Y → ∀ i, X i = Y i → G X i = G Y i) ∧
  (∀ X Y, Basic X → Basic Y → ∀ i j, Adj i j →
    X i + X j = Y i + Y j → G X i + G X j = G Y i + G Y j)

/-- Off-diagonal tests with the same two indices are a single input. -/
theorem same_cell (i j : I) : cell i j = cell j i := by
  funext a
  by_cases hi : a = i <;> by_cases hj : a = j <;> simp [cell,hi,hj] <;> intro e <;> rw [e]

/-- Zero and twelve-state face comparisons fix all ten symmetric increments
    and the identity increment at the same rate. No continuity is assumed. -/
theorem one_rate (G : Table → Table) (test : Tests G) :
    ∃ κ : ℝ, ∀ X, Basic X → ∀ i j, G X i j = κ * X i j := by
  obtain ⟨g0,sy,single,pair⟩ := test
  have bz : Basic 0 := Or.inl rfl
  have be : Basic eye := Or.inr (Or.inl rfl)
  have bc : ∀ i j, Basic (cell i j) := fun i j => Or.inr (Or.inr ⟨i,j,rfl⟩)
  have off : ∀ i j a, a ≠ i → a ≠ j → G (cell i j) a = 0 := by
    intro i j a hi hj
    rw [single _ _ (bc i j) bz a (by simp [cell,hi,hj]),g0]
    rfl
  have move : ∀ i j k, Adj i j → i ≠ k → j ≠ k →
      G (cell i k) i = G (cell j k) j := by
    intro i j k e ik jk
    have ij : i ≠ j := fun he => e (by rw [he])
    have h := pair _ _ (bc i k) (bc j k) i j e (by simp [cell,ij,ij.symm,ik,jk])
    rwa [off i k j ij.symm jk,off j k i ij ik,add_zero,zero_add] at h
  have next : ∀ i k, ∃ j, Adj i j ∧ j ≠ k := by decide
  have vanish : ∀ i k, i ≠ k → G (cell i k) i i = 0 := by
    intro i k ik
    obtain ⟨j,e,jk⟩ := next i k
    have ij : i ≠ j := fun he => e (by rw [he])
    rw [move _ _ _ e ik jk,sy _ (bc j k) j i,off j k i ij ik]
    rfl
  let c := fun i j => G (cell i j) i j
  have flip : ∀ i j, c i j = c j i := by
    intro i j
    unfold c
    rw [same_cell i j,sy _ (bc j i) i j]
  have swap : ∀ i j k, Adj i j → i ≠ k → j ≠ k → c i k = c j k := by
    intro i j k e ik jk
    exact congrFun (move _ _ _ e ik jk) k
  let κ := c 0 2
  have all : ∀ i j, i ≠ j → c i j = κ := by
    have a := swap 0 1 2 (by decide) (by decide) (by decide)
    have b := swap 0 3 2 (by decide) (by decide) (by decide)
    have d := swap 2 1 0 (by decide) (by decide) (by decide)
    have f := swap 2 3 0 (by decide) (by decide) (by decide)
    have g := swap 1 0 3 (by decide) (by decide) (by decide)
    have f01 := flip 0 1
    have f02 := flip 0 2
    have f03 := flip 0 3
    have f12 := flip 1 2
    have f13 := flip 1 3
    have f23 := flip 2 3
    intro i j ne
    unfold κ
    have cases : ∀ p : I, p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 := by decide
    rcases cases i with (rfl|rfl|rfl|rfl) <;> rcases cases j with (rfl|rfl|rfl|rfl) <;>
      first | exact (ne rfl).elim | linarith only [a,b,d,f,g,f01,f02,f03,f12,f13,f23]
  have idrow : ∀ i, G eye i = G (cell i i) i := by
    intro i
    exact single _ _ be (bc i i) i (by simp [eye,cell])
  have idoff : ∀ i j, i ≠ j → G eye i j = 0 := by
    intro i j ne
    rw [idrow,sy _ (bc i i) i j,off i i j ne.symm ne.symm]
    rfl
  have diag : ∀ i, G eye i i = κ := by
    intro i
    obtain ⟨j,e,_⟩ := next i i
    have ij : i ≠ j := fun he => e (by rw [he])
    have h := congrFun (pair _ _ be (bc i j) i j e (by simp [cell,eye,ij.symm,add_comm])) i
    simp only [Pi.add_apply,idoff j i ij.symm,vanish i j ij,add_zero,zero_add] at h
    exact h.trans ((sy _ (bc i j) j i).trans (all i j ij))
  have id : ∀ a b, G eye a b = κ * eye a b := by
    intro a b
    by_cases h : a = b
    · subst b
      rw [diag]
      simp [eye,unitRow]
    · rw [idoff a b h]
      simp [eye,unitRow,Ne.symm h]
  have edge : ∀ i j b, G (cell i j) i b = κ * cell i j i b := by
    intro i j b
    by_cases ij : i = j
    · subst j
      rw [← idrow i,id]
      simp [cell,eye]
    by_cases ib : i = b
    · subst b
      simp [cell,unitRow,ij,vanish i j ij]
    by_cases jb : j = b
    · subst b
      rw [show G (cell i j) i j = κ from all i j ij]
      simp [cell,unitRow]
    rw [sy _ (bc i j) i b,off i j b (Ne.symm ib) (Ne.symm jb)]
    simp [cell,unitRow,Ne.symm jb]
  refine ⟨κ,?_⟩
  rintro X (rfl|rfl|⟨i,j,rfl⟩) a b
  · simp [g0]
  · exact id a b
  by_cases ai : a = i
  · subst a; exact edge i j b
  by_cases aj : a = j
  · subst a; rw [same_cell]; exact edge j i b
  rw [off i j a ai aj]
  simp [cell,ai,aj]

/-- Conservation of the normal flux on each layer fixes it across the strip. -/
theorem through_strip (flux : ℕ → Row)
    (balance : ∀ m, flux (m+1) - flux m = 0) (n : ℕ) :
    flux n = flux 0 := by
  induction n with
  | zero => rfl
  | succ n ih => exact (sub_eq_zero.mp (balance n)).trans ih

/-- A translated copy of the tests fixes the response increments. -/
theorem translated (F : Table → Table) (X : Table)
    (test : Tests (fun Y => F (X + Y) - F X)) :
    ∃ κ : ℝ, ∀ Y, Basic Y → ∀ i j, F (X + Y) i j - F X i j = κ * Y i j :=
  one_rate _ test

/-- Two orders of changing independent coordinates fix the local rates. -/
theorem square (A B : Table) (i j k l : I) (u v w : ℝ)
    (ha : A i j = 1) (hb : B i j = 0) (hc : A k l = 0) (hd : B k l = 1)
    (h : ∀ a b, u * A a b + v * B a b = u * B a b + w * A a b) :
    v = u ∧ w = u := by
  have h₁ := h i j
  have h₂ := h k l
  simp [ha,hb] at h₁
  simp [hc,hd] at h₂
  exact ⟨h₂,h₁.symm⟩

/-- Both candidate readings share one unknown clean channel. A matched
    reading has error at most the sum of the two acquisition budgets. -/
theorem paired_error (reference sample clean e : ℝ)
    (hr : |reference - clean| ≤ e) (hs : |sample - clean| ≤ e) :
    |sample - reference| ≤ 2 * e := by
  rw [abs_le] at hr hs ⊢
  constructor <;> linarith

/-- One pair of consecutive calibration values separates the hypotheses
    whenever their observed difference exceeds four times the error budget. -/
theorem separate_delays (r0 r1 y e : ℝ) (gap : 4 * e < |r0 - r1|) :
    ¬ (|y - r0| ≤ 2 * e ∧ |y - r1| ≤ 2 * e) := by
  rintro ⟨h0,h1⟩
  have h := paired_error r0 r1 y (2 * e)
    (by rw [abs_sub_comm]; exact h0) (by rw [abs_sub_comm]; exact h1)
  rw [abs_sub_comm] at h
  linarith

/-- At the boundary, sample zero can match either observed reference by
    putting the unknown clean channel midway in each candidate explanation. -/
theorem delay_tie (e : ℝ) (he : 0 ≤ e) :
    |2 * e - (-2 * e)| = 4 * e ∧
    |2 * e - e| ≤ e ∧ |0 - e| ≤ e ∧
    |-2 * e - (-e)| ≤ e ∧ |0 - (-e)| ≤ e := by
  rw [abs_of_nonneg (show 0 ≤ 2 * e - (-2 * e) by linarith)]
  simp only [abs_le]
  constructor
  · linarith
  refine ⟨⟨?_,?_⟩,⟨?_,?_⟩,⟨?_,?_⟩,⟨?_,?_⟩⟩ <;> linarith

end Fronts
