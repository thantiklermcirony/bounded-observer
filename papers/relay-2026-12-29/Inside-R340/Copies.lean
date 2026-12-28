import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/-!
R340. How many Hamiltonian factors can connect two perfectly recorded labels?

The reader set and term set are finite. Each term is known to commute
with every reader outside a declared support of size at most k. The
proof expands a power one factor at a time. The Hilbert-space corollary
transports the resulting zero matrix elements back through an isometry
commuting with the Hamiltonian.
-/

namespace Copies340
noncomputable section
open Finset

variable {I S : Type*} [Fintype I] [Fintype S] {k n : ℕ}

section Algebra
variable {R Z : Type*} [Semiring R] [AddCommMonoid Z]
variable {P : S → R} {h : I → R} {touch : I → Finset S} {f : R →+ Z}

/-- A prefix X has used only the readers in u. If even n more terms
cannot reach them all, the cross functional still vanishes. -/
theorem prefix_zero
    (left : ∀ s T, f (P s * T) = f T)
    (right : ∀ s T, f (T * P s) = 0)
    (size : ∀ i, (touch i).card ≤ k)
    (away : ∀ i s, s ∉ touch i → P s * h i = h i * P s)
    (X : R) (u : Finset S)
    (hx : ∀ s, s ∉ u → P s * X = X * P s)
    (small : u.card + n*k < Fintype.card S) :
    f (X * (∑ i, h i)^n) = 0 := by
  classical
  induction n generalizing X u with
  | zero =>
    have hs : u.card < (univ : Finset S).card := by simpa using small
    obtain ⟨s, _, hu⟩ := exists_mem_notMem_of_card_lt_card hs
    rw [pow_zero, mul_one, ← left s X, hx s hu, right]
  | succ n ih =>
    rw [pow_succ', ← mul_assoc, Finset.mul_sum, Finset.sum_mul, map_sum]
    refine sum_eq_zero fun i _ => ih (X * h i) (u ∪ touch i) ?_ ?_
    · intro s hs
      have hu : s ∉ u := fun hu => hs (mem_union_left _ hu)
      have hi : s ∉ touch i := fun hi => hs (mem_union_right _ hi)
      rw [← mul_assoc, hx s hu, mul_assoc, away i s hi, mul_assoc]
    · have hcard := card_union_le u (touch i)
      have hi := size i
      rw [Nat.succ_mul] at small
      omega

theorem power_zero
    (left : ∀ s T, f (P s * T) = f T)
    (right : ∀ s T, f (T * P s) = 0)
    (size : ∀ i, (touch i).card ≤ k)
    (away : ∀ i s, s ∉ touch i → P s * h i = h i * P s)
    (small : n*k < Fintype.card S) :
    f ((∑ i, h i)^n) = 0 := by
  simpa using prefix_zero (n := n) left right size away 1 ∅
    (by intro s _; simp) (by simpa using small)

end Algebra

section Hilbert
open scoped InnerProductSpace

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

def cross (x y : H) : (H →ₗ[ℂ] H) →+ ℂ where
  toFun T := ⟪x, T y⟫_ℂ
  map_zero' := by simp
  map_add' T Q := by simp [inner_add_right]

variable {P : S → H →ₗ[ℂ] H} {h : I → H →ₗ[ℂ] H} {touch : I → Finset S}

/-- Each reader distinguishes x from y with certainty. Symmetry and
the two eigenvalue equations suffice, even without global idempotence. -/
theorem recorded {x y : H}
    (symmetric : ∀ s a b, ⟪a, P s b⟫_ℂ = ⟪P s a, b⟫_ℂ)
    (yes : ∀ s, P s x = x) (no : ∀ s, P s y = 0)
    (size : ∀ i, (touch i).card ≤ k)
    (away : ∀ i s, s ∉ touch i → P s * h i = h i * P s)
    (small : n*k < Fintype.card S) :
    ⟪x, ((∑ i, h i)^n) y⟫_ℂ = 0 := by
  apply power_zero (f := cross x y) _ _ size away small
  · intro s T
    change ⟪x, P s (T y)⟫_ℂ = ⟪x, T y⟫_ℂ
    rw [symmetric, yes]
  · intro s T
    change ⟪x, T (P s y)⟫_ℂ = 0
    rw [no, map_zero, inner_zero_right]

theorem transport (U : H →ₗᵢ[ℂ] H) (A : H →ₗ[ℂ] H)
    (hu : ∀ z, A (U z) = U (A z)) (n : ℕ) (x y : H) :
    ⟪U x, (A^n) (U y)⟫_ℂ = ⟪x, (A^n) y⟫_ℂ := by
  have he : (A^n) (U y) = U ((A^n) y) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ']
      change A ((A^n) (U y)) = U (A ((A^n) y))
      rw [ih, hu]
  rw [he, U.inner_map_map]

/-- The two initial branches have vanishing cross moments below the
support threshold if a common energy-preserving evolution sends them
to perfectly distinguished branches. -/
theorem initial (U : H →ₗᵢ[ℂ] H) (x y : H)
    (hu : ∀ z, (∑ i, h i) (U z) = U ((∑ i, h i) z))
    (symmetric : ∀ s a b, ⟪a, P s b⟫_ℂ = ⟪P s a, b⟫_ℂ)
    (yes : ∀ s, P s (U x) = U x) (no : ∀ s, P s (U y) = 0)
    (size : ∀ i, (touch i).card ≤ k)
    (away : ∀ i s, s ∉ touch i → P s * h i = h i * P s)
    (small : n*k < Fintype.card S) :
    ⟪x, ((∑ i, h i)^n) y⟫_ℂ = 0 := by
  rw [← transport U _ hu n x y]
  exact recorded symmetric yes no size away small

end Hilbert
end

#print axioms prefix_zero
#print axioms power_zero
#print axioms recorded
#print axioms transport
#print axioms initial

end Copies340
