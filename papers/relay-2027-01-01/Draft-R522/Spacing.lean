import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside522.Spacing

/-- The clipped integer windows have a common output exactly up to the
stated distance. The witness is the smaller clipped right endpoint. -/
theorem collision (N T l b x y : ℕ) (cap : N ≤ T+l) (hx : x ≤ N) (hy : y ≤ N) :
    (∃ z : ℕ, z ≤ T ∧ x-l-b ≤ z ∧ z ≤ x+b ∧ y-l-b ≤ z ∧ z ≤ y+b) ↔
      ((x : ℤ) - y).natAbs ≤ l+2*b := by
  constructor
  · rintro ⟨z, _, xl, xu, yl, yu⟩
    omega
  · intro close
    refine ⟨min T (min (x+b) (y+b)), ?_⟩
    omega

/-- With increasing labels, distinct windows are disjoint precisely when
the next label is more than l + 2b above the preceding one. -/
theorem disjoint (N T l b x y : ℕ) (cap : N ≤ T+l) (hx : x ≤ N) (hy : y ≤ N)
    (order : x ≤ y) :
    (¬ ∃ z : ℕ, z ≤ T ∧ x-l-b ≤ z ∧ z ≤ x+b ∧ y-l-b ≤ z ∧ z ≤ y+b) ↔
      x + (l+2*b) < y := by
  rw [collision N T l b x y cap hx hy]
  omega

/-- Each successive label consumes at least e+1 places. -/
theorem ordered (N e n : ℕ) (f : Fin n → ℕ) (cap : ∀ i, f i ≤ N)
    (spacing : ∀ i j, i < j → f i + e < f j) :
    n ≤ N / (e+1) + 1 := by
  have lower (m : ℕ) (hm : m < n) : m*(e+1) ≤ f ⟨m, hm⟩ := by
    induction m with
    | zero => simp
    | succ m ih =>
      have lt : m < n := by omega
      have prev := ih lt
      have step := spacing ⟨m, lt⟩ ⟨m+1, hm⟩ (Nat.lt_succ_self m)
      rw [Nat.succ_mul]
      omega
  by_cases zero : n = 0
  · simp [zero]
  have last : n-1 < n := by omega
  have h : n-1 ≤ N/(e+1) :=
    (Nat.le_div_iff_mul_le (by omega)).mpr ((lower (n-1) last).trans (cap _))
  omega

/-- A finite set of labels does not have to be supplied in sorted order. -/
theorem unordered (N e : ℕ) (S : Finset ℕ) (cap : ∀ x ∈ S, x ≤ N)
    (spacing : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → e < ((x : ℤ) - y).natAbs) :
    S.card ≤ N / (e+1) + 1 := by
  let f := S.orderEmbOfFin (show S.card = S.card from rfl)
  have mem (i : Fin S.card) : f i ∈ S := S.orderEmbOfFin_mem rfl i
  apply ordered N e S.card f (fun i => cap _ (mem i))
  intro i j hij
  have lt := f.strictMono hij
  have h := spacing _ (mem i) _ (mem j) lt.ne
  omega

/-- The multiples of e+1 attain the bound, including both boundary cases
N = 0 and e = 0. -/
theorem grid (N e n : ℕ) (fit : n ≤ N / (e+1) + 1) :
    (∀ i : Fin n, i.val * (e+1) ≤ N) ∧
    (∀ i j : Fin n, i < j → i.val * (e+1) + e < j.val * (e+1)) := by
  constructor
  · intro i
    apply (Nat.le_div_iff_mul_le (show 0 < e+1 by omega)).mp
    omega
  · intro i j hij
    have h := Nat.mul_le_mul_right (e+1) (show i.val+1 ≤ j.val from hij)
    rw [Nat.succ_mul] at h
    omega

theorem feasible (N e n : ℕ) :
    (∃ f : Fin n → ℕ, (∀ i, f i ≤ N) ∧ (∀ i j, i < j → f i + e < f j)) ↔
    n ≤ N / (e+1) + 1 := by
  constructor
  · rintro ⟨f, cap, spacing⟩
    exact ordered N e n f cap spacing
  · intro fit
    exact ⟨fun i => i.val * (e+1), grid N e n fit⟩

/-- The exact maximum number of labels with mutually disjoint clipped
windows. The sequence in the maximizing witness is explicitly ordered. -/
theorem capacity (N T l b : ℕ) (cap : N ≤ T+l) :
    IsGreatest {n : ℕ | ∃ f : Fin n → ℕ, StrictMono f ∧ (∀ i, f i ≤ N) ∧
      ∀ i j, i < j → ¬ ∃ z : ℕ, z ≤ T ∧ f i-l-b ≤ z ∧ z ≤ f i+b ∧
        f j-l-b ≤ z ∧ z ≤ f j+b} (N / (l+2*b+1) + 1) := by
  constructor
  · obtain ⟨f, bound, step⟩ := (feasible N (l+2*b) _).mpr le_rfl
    have mono : StrictMono f := by
      intro i j h
      exact lt_of_le_of_lt (Nat.le_add_right _ _) (step i j h)
    refine ⟨f, mono, bound, ?_⟩
    intro i j h
    exact (disjoint N T l b _ _ cap (bound i) (bound j) (mono h).le).mpr (step i j h)
  · rintro n ⟨f, mono, bound, apart⟩
    apply ordered N (l+2*b) n f bound
    intro i j h
    exact (disjoint N T l b _ _ cap (bound i) (bound j) (mono h).le).mp (apart i j h)

end Inside522.Spacing

#print axioms Inside522.Spacing.collision
#print axioms Inside522.Spacing.disjoint
#print axioms Inside522.Spacing.ordered
#print axioms Inside522.Spacing.unordered
#print axioms Inside522.Spacing.grid
#print axioms Inside522.Spacing.feasible
#print axioms Inside522.Spacing.capacity
