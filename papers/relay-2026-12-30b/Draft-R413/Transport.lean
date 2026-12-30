import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Short records and long returns. The local bounds are inputs.
    All hypotheses on paths stop at the last requested step. -/
namespace Transport413

open scoped InnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable (T S : ℕ → H →ₗ[ℂ] H) (X x y : ℕ → H)

theorem stateError (δ : ℝ) (start : X 0 = x 0) (n : ℕ)
    (evolve : ∀ i, i < n → X (i+1) = T i (X i))
    (contract : ∀ i, i < n → ∀ v, ‖T i v‖ ≤ ‖v‖)
    (forward : ∀ i, i < n → ‖T i (x i) - x (i+1)‖ ≤ δ) :
    ‖X n - x n‖ ≤ (n : ℝ) * δ := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    have prev := ih (fun i h => evolve i (Nat.lt_succ_of_lt h))
      (fun i h => contract i (Nat.lt_succ_of_lt h))
      (fun i h => forward i (Nat.lt_succ_of_lt h))
    rw [evolve n (Nat.lt_succ_self n)]
    have split : T n (X n) - x (n+1) =
        T n (X n - x n) + (T n (x n) - x (n+1)) := by
      rw [map_sub, ← add_sub_assoc, sub_add_cancel]
    rw [split, Nat.cast_succ, add_mul, one_mul]
    exact (norm_add_le _ _).trans (add_le_add
      ((contract n (Nat.lt_succ_self n) _).trans prev) (forward n (Nat.lt_succ_self n)))

theorem pairStep (a : ℂ) (i : ℕ) (ev : X (i+1) = T i (X i))
    (adj : ∀ u v, ⟪u, T i v⟫_ℂ = ⟪S i u, v⟫_ℂ) :
    ⟪y (i+1), X (i+1)⟫_ℂ - a = (⟪y i, X i⟫_ℂ - a) +
      ((⟪y (i+1), T i (x i)⟫_ℂ - a) - (⟪y i, x i⟫_ℂ - a)) +
      ⟪S i (y (i+1)) - y i, X i - x i⟫_ℂ := by
  rw [ev, adj, adj (y (i+1)) (x i), inner_sub_left, inner_sub_right, inner_sub_right]
  ring

theorem returnError (δ η : ℝ) (a : ℂ) (start : X 0 = x 0) (n : ℕ)
    (evolve : ∀ i, i ≤ n → X (i+1) = T i (X i))
    (contract : ∀ i, i ≤ n → ∀ v, ‖T i v‖ ≤ ‖v‖)
    (adj : ∀ i, i ≤ n → ∀ u v, ⟪u, T i v⟫_ℂ = ⟪S i u, v⟫_ℂ)
    (forward : ∀ i, i ≤ n → ‖T i (x i) - x (i+1)‖ ≤ δ)
    (backward : ∀ i, i ≤ n → ‖S i (y (i+1)) - y i‖ ≤ δ)
    (joint : ∀ i, i ≤ n → ‖⟪y i, x i⟫_ℂ - a‖ ≤ η)
    (localStep : ∀ i, i ≤ n → ‖⟪y (i+1), T i (x i)⟫_ℂ - a‖ ≤ η) :
    ‖⟪y (n+1), X (n+1)⟫_ℂ - a‖ ≤
      (2*(n:ℝ)+1)*η + ((n:ℝ)+1)*n/2*δ^2 := by
  induction n with
  | zero =>
    rw [evolve 0 le_rfl, start]
    simpa using localStep 0 le_rfl
  | succ n ih =>
    have prev := ih (fun i h => evolve i (Nat.le_succ_of_le h))
      (fun i h => contract i (Nat.le_succ_of_le h))
      (fun i h => adj i (Nat.le_succ_of_le h))
      (fun i h => forward i (Nat.le_succ_of_le h))
      (fun i h => backward i (Nat.le_succ_of_le h))
      (fun i h => joint i (Nat.le_succ_of_le h))
      (fun i h => localStep i (Nat.le_succ_of_le h))
    have dn := stateError T X x δ start (n+1) (fun i h => evolve i (Nat.le_of_lt h))
      (fun i h => contract i (Nat.le_of_lt h)) (fun i h => forward i (Nat.le_of_lt h))
    have rem := (norm_inner_le_norm (𝕜 := ℂ) (S (n+1) (y (n+1+1)) - y (n+1))
      (X (n+1) - x (n+1))).trans (mul_le_mul (backward (n+1) le_rfl) dn
        (norm_nonneg _) ((norm_nonneg _).trans (backward (n+1) le_rfl)))
    have mid := (norm_sub_le _ _).trans
      (add_le_add (localStep (n+1) le_rfl) (joint (n+1) le_rfl))
    rw [pairStep T S X x y a (n+1) (evolve _ le_rfl) (adj _ le_rfl)]
    refine (norm_add_le _ _).trans ((add_le_add
      ((norm_add_le _ _).trans (add_le_add prev mid)) rem).trans ?_)
    rw [Nat.cast_succ]
    exact le_of_eq (by ring)

end Transport413

#print axioms Transport413.stateError
#print axioms Transport413.pairStep
#print axioms Transport413.returnError
