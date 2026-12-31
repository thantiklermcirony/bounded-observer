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

namespace Inside520.Counts

/-- The larger parity can be assigned to either promise, but only the
loss parity must also fit the k available affine zeros. -/
theorem unrestricted (k a b n : ℕ) (hn : 0 < n) :
    (n ≤ 2*a ∧ n ≤ 2*b ∧ n ≤ a+b-1 ∧ n ≤ 2*k ∧ n ≤ k+b-1) ↔
    (((n+1)/2 ≤ a ∧ (n+1)/2 ≤ k ∧ (n+2)/2 ≤ b) ∨
     ((n+2)/2 ≤ a ∧ (n+2)/2 ≤ k ∧ (n+1)/2 ≤ b)) := by
  omega

/-- With the orientation promise the total number of edge factors is n
regardless of which parity is assigned to loss. -/
theorem oriented (k a b n : ℕ) (hn : 0 < n) :
    (n ≤ 2*a ∧ n ≤ 2*b ∧ n ≤ a+b-1 ∧ n ≤ k) ↔
    (n ≤ k ∧ (((n+1)/2 ≤ a ∧ (n+2)/2 ≤ b) ∨
               ((n+2)/2 ≤ a ∧ (n+1)/2 ≤ b))) := by
  omega

/-- The two support sizes are the actual counts on the inclusive grid. -/
theorem parity (n : ℕ) :
    ((Finset.range (n+1)).filter Odd).card = (n+1)/2 ∧
    ((Finset.range (n+1)).filter Even).card = (n+2)/2 := by
  have even (m : ℕ) : ((Finset.range m).filter Even).card = (m+1)/2 := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Finset.range_add_one, Finset.filter_insert]
      by_cases h : Even m
      · rw [ite_eq_left h, Finset.card_insert_of_notMem (by simp), ih]
        rw [Nat.even_iff] at h
        omega
      · rw [ite_eq_right h, ih]
        rw [Nat.even_iff] at h
        omega
  have h := Finset.card_filter_add_card_filter_not (s := Finset.range (n+1)) Even
  have oddEq : (Finset.range (n+1)).filter (fun j => ¬Even j) =
      (Finset.range (n+1)).filter Odd := by
    ext j
    simp [Nat.not_even_iff_odd]
  rw [oddEq, Finset.card_range, even] at h
  exact ⟨by omega, even (n+1)⟩

/-- Exact feasibility for the unrestricted construction, expressed using
the actual two supports and the minimum of the five degree bounds. -/
theorem support (k a b n : ℕ) (hn : 0 < n) :
    let q := ((Finset.range (n+1)).filter Odd).card
    let r := ((Finset.range (n+1)).filter Even).card
    n ≤ min (min (min (2*a) (2*b)) (a+b-1)) (min (2*k) (k+b-1)) ↔
      ((q ≤ a ∧ q ≤ k ∧ r ≤ b) ∨ (r ≤ a ∧ r ≤ k ∧ q ≤ b)) := by
  dsimp
  rw [(parity n).1, (parity n).2, ← unrestricted k a b n hn]
  simp only [le_min_iff, and_assoc]

theorem orientedSupport (k a b n : ℕ) (hn : 0 < n) :
    let q := ((Finset.range (n+1)).filter Odd).card
    let r := ((Finset.range (n+1)).filter Even).card
    n ≤ min (min (min (2*a) (2*b)) (a+b-1)) k ↔
      (n ≤ k ∧ ((q ≤ a ∧ r ≤ b) ∨ (r ≤ a ∧ q ≤ b))) := by
  dsimp
  rw [(parity n).1, (parity n).2, ← oriented k a b n hn]
  simp only [le_min_iff, and_assoc]

/-- Count one factor for each incident edge at a selected grid vertex.
Every edge has exactly one selected endpoint under any alternating label. -/
theorem edgeFactors (n : ℕ) (P : ℕ → Prop) [DecidablePred P]
    (alternate : ∀ j, P (j+1) ↔ ¬ P j) :
    (∑ j ∈ (Finset.range (n+1)).filter P,
      ((if j < n then 1 else 0) + (if 0 < j then 1 else 0))) = n := by
  rw [Finset.sum_add_distrib, Finset.sum_filter, Finset.sum_filter, Finset.sum_range_succ]
  conv_lhs => rhs; rw [Finset.sum_range_succ']
  simp only [lt_self_iff_false, ite_false, ite_self, add_zero, Nat.zero_lt_succ, ite_true]
  rw [← Finset.sum_add_distrib]
  calc
    _ = ∑ _j ∈ Finset.range n, (1 : ℕ) := by
      apply Finset.sum_congr rfl
      intro j hj
      rw [ite_eq_left (Finset.mem_range.mp hj)]
      by_cases h : P j <;> simp [alternate, h]
    _ = n := by simp

theorem parityFactors (n : ℕ) :
    (∑ j ∈ (Finset.range (n+1)).filter Even,
      ((if j < n then 1 else 0) + (if 0 < j then 1 else 0))) = n ∧
    (∑ j ∈ (Finset.range (n+1)).filter Odd,
      ((if j < n then 1 else 0) + (if 0 < j then 1 else 0))) = n := by
  exact ⟨edgeFactors n Even (fun _ => Nat.even_add_one),
    edgeFactors n Odd (fun _ => Nat.odd_add_one)⟩

end Inside520.Counts

#print axioms Inside520.Counts.unrestricted
#print axioms Inside520.Counts.oriented
#print axioms Inside520.Counts.parity
#print axioms Inside520.Counts.support
#print axioms Inside520.Counts.orientedSupport
#print axioms Inside520.Counts.edgeFactors
#print axioms Inside520.Counts.parityFactors
