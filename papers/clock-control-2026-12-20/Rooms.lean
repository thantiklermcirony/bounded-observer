import Locality
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max

/- Each pulse adds a basis vector at face r and its negative at r+1.
   This checks the nonnegative compensation and the algebra of the
   mean comparisons. The shared-face argument is in ROOMS.md. -/
namespace Rooms
open Locality Finset
abbrev Port := Fin 8
abbrev Sheet := Port → Row

def Closed (x : Sheet) : Prop := ∀ j, ∑ r, x r j = 0

def level (x : Sheet) (j : I) : Port → ℝ :=
  ![x 0 j,
    x 0 j+x 1 j,
    x 0 j+x 1 j+x 2 j,
    x 0 j+x 1 j+x 2 j+x 3 j,
    x 0 j+x 1 j+x 2 j+x 3 j+x 4 j,
    x 0 j+x 1 j+x 2 j+x 3 j+x 4 j+x 5 j,
    x 0 j+x 1 j+x 2 j+x 3 j+x 4 j+x 5 j+x 6 j, 0]

theorem increments (x : Sheet) (h : Closed x) (j : I) (r : Port) :
    level x j r - level x j (r-1) = x r j := by
  have hz := h j
  simp [Fin.sum_univ_succ] at hz
  fin_cases r <;> norm_num [level] at *
  linarith

theorem compensate (x : Sheet) (h : Closed x) :
    ∃ c : Sheet, (∀ r j, 0 ≤ c r j) ∧ (∀ j, ∃ r, c r j = 0) ∧
      (∀ r j, x r j + (c r j - c (r-1) j) = 0) := by
  have hmax (j : I) : ∃ r, ∀ t, level x j t ≤ level x j r := by
    obtain ⟨r,_,f⟩ := exists_max_image (univ : Finset Port) (level x j) univ_nonempty
    exact ⟨r,fun t => f t (mem_univ _)⟩
  choose m hm using hmax
  refine ⟨fun r j => level x j (m j) - level x j r, ?_,?_,?_⟩
  · exact fun r j => sub_nonneg.mpr (hm j r)
  · exact fun j => ⟨m j, sub_self _⟩
  · intro r j
    rw [← increments x h j r]
    ring

def pay (b : Table) (v : Row) (j : I) : ℝ := ∑ k, v k * b k j

/-- Equal mixtures of the eight pulses for a fixed column. -/
def Cycle (b : Port → Table) : Prop :=
  ∀ r i j, b r i j - b (r-1) i j = 0

theorem same (b : Port → Table) (h : Cycle b) (r : Port) : b r = b 0 := by
  have p (a d : Port) (hd : a-1 = d) : b a = b d := by
    subst d
    exact funext fun i => funext fun j => sub_eq_zero.mp (h a i j)
  have p1 := p 1 0 rfl
  have p2 := (p 2 1 rfl).trans p1
  have p3 := (p 3 2 rfl).trans p2
  have p4 := (p 4 3 rfl).trans p3
  have p5 := (p 5 4 rfl).trans p4
  have p6 := (p 6 5 rfl).trans p5
  have p7 := (p 7 6 rfl).trans p6
  fin_cases r <;> first | rfl | assumption

def Null (x y : Sheet) (b : Port → Table) : Prop :=
  ∀ c : Sheet, (∀ r j, 0 ≤ c r j) → (∀ j, ∃ r, c r j = 0) →
    (∀ r j, x r j + (c r j - c (r-1) j) = 0) →
    ∀ r j, y r j + (pay (b r) (c r) j - pay (b (r-1)) (c (r-1)) j) = 0

theorem reading (x y : Sheet) (b : Port → Table) (hx : Closed x)
    (hb : Cycle b) (test : Null x y b) :
    ∀ r j, y r j = pay (b 0) (x r) j := by
  obtain ⟨c,h1,h2,h3⟩ := compensate x hx
  intro r j
  have obs := test c h1 h2 h3 r j
  rw [same b hb r,same b hb (r-1)] at obs
  have net : pay (b 0) (c r) j - pay (b 0) (c (r-1)) j = -pay (b 0) (x r) j := by
    unfold pay
    rw [← sum_sub_distrib, ← sum_neg_distrib]
    apply sum_congr rfl
    intro k _
    rw [← sub_mul,eq_neg_of_add_eq_zero_right (h3 r k),neg_mul]
  rw [net, ← sub_eq_add_neg] at obs
  exact sub_eq_zero.mp obs

def basis (i j : I) : Table :=
  fun a b => if (a=i ∧ b=j) ∨ (a=j ∧ b=i) then 1 else 0

theorem scalar (b : Table)
    (tests : ∀ i j, Sym (fun a => pay b (basis i j a))) :
    ∃ k : ℝ, ∀ v j, pay b v j = k * v j := by
  have off (i j : I) (h : i ≠ j) : b i j = 0 := by
    simpa [basis,pay,h,Ne.symm h] using tests i i i j
  have diag (i : I) : b i i = b 0 0 := by
    by_cases h : i=0
    · rw [h]
    simpa [basis,pay,h,Ne.symm h] using tests 0 i 0 i
  refine ⟨b 0 0, ?_⟩
  intro v j
  unfold pay
  rw [sum_eq_single j]
  · rw [diag,mul_comm]
  · intro i _ h
    rw [off i j h,mul_zero]
  · simp

/-- Equality on four independent loads on the same physical face
    identifies the two candidate matrices. Also used after tiling. -/
theorem overlap (a b : Table)
    (agree : ∀ i j, pay a (axis i 1) j = pay b (axis i 1) j) : a = b := by
  funext i j
  simpa [pay,axis] using agree i j

/-- Along one tangent, subtract a shifted short interval from the
    longer one. Repeat in three directions to use eight rectangles. -/
theorem interval {A : Type} [AddCommGroup A] (v : ℕ → A) (n : ℕ) :
    (∑ k ∈ range (n+1), v k) - (∑ k ∈ range n, v (k+1)) = v 0 := by
  rw [sum_range_succ',add_sub_cancel_left]

theorem rectangles {A : Type} [AddCommGroup A] (v : ℕ → ℕ → ℕ → A) (n : ℕ) :
    let extract : (ℕ → A) → A := fun f =>
      (∑ k ∈ range (n+1), f k) - (∑ k ∈ range n, f (k+1))
    extract (fun i => extract (fun j => extract (v i j))) = v 0 0 0 := by
  dsimp only
  simp only [interval]

end Rooms
