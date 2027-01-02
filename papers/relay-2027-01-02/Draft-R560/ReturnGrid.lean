import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith

/-! The annihilator of a return grid can merge only one extremal pair.
The input is the one- and two-coordinate budget implied by a return radius.
Each elementary return adds at most one and subtracts at most one on any subset. -/
namespace ReturnGrid
abbrev Word := Fin 4 → ℤ

def Budget (R : ℤ) (x : Word) : Prop :=
  (∀ i, -R ≤ x i ∧ x i ≤ R) ∧
  (∀ i, i ≠ 0 → -R ≤ x 0 + x i ∧ x 0 + x i ≤ R)

def Axis (R : ℤ) (x y : Word) : Prop :=
  x 0 = R ∧ y 0 = -R ∧ ∀ i, i ≠ 0 → x i = 0 ∧ y i = 0

def Match (R : ℤ) (x y : Word) : Prop :=
  (2*R ∣ x 0 - y 0) ∧
  (∀ i, i ≠ 0 → 2*R+1 ∣ x i - y i)

theorem small {a m : ℤ} (lo : -m < a) (hi : a < m) (h : m ∣ a) :
    a = 0 := by
  obtain ⟨k, rfl⟩ := h
  have p : 0 ≤ m := by omega
  by_cases z : k = 0
  · simp [z]
  by_cases pos : 1 ≤ k
  · nlinarith
  · have : k ≤ -1 := by omega
    nlinarith

theorem extreme {R : ℤ} {x y : Word}
    (hx : Budget R x) (hy : Budget R y)
    (same : ∀ i, i ≠ 0 → x i = y i) (d : x 0 - y 0 = 2*R) :
    Axis R x y := by
  have a := hx.1 0
  have b := hy.1 0
  refine ⟨by omega, by omega, ?_⟩
  intro i hi
  have c := hx.2 i hi
  have f := hy.2 i hi
  have e := same i hi
  omega

theorem only_pair {R : ℤ} {x y : Word}
    (hx : Budget R x) (hy : Budget R y) (h : Match R x y) :
    x = y ∨ Axis R x y ∨ Axis R y x := by
  have same : ∀ i, i ≠ 0 → x i = y i := by
    intro i hi
    have a := hx.1 i
    have b := hy.1 i
    have := small (by omega) (by omega) (h.2 i hi)
    omega
  have a := hx.1 0
  have b := hy.1 0
  by_cases e : x 0 - y 0 = 2*R
  · exact Or.inr (Or.inl (extreme hx hy same e))
  by_cases f : y 0 - x 0 = 2*R
  · exact Or.inr (Or.inr (extreme hy hx (fun i hi => (same i hi).symm) f))
  have := small (by omega) (by omega) h.1
  left
  funext i
  by_cases u : i = 0
  · subst i; omega
  exact same i u

theorem shorter {R : ℤ} {x y : Word}
    (hx : Budget (R-1) x) (hy : Budget (R-1) y) (h : Match R x y) :
    x = y := by
  funext i
  have a := hx.1 i
  have b := hy.1 i
  by_cases u : i = 0
  · subst i
    have := small (by omega) (by omega) h.1
    omega
  have := small (by omega) (by omega) (h.2 i u)
  omega

end ReturnGrid
#print axioms ReturnGrid.small
#print axioms ReturnGrid.extreme
#print axioms ReturnGrid.only_pair
#print axioms ReturnGrid.shorter
