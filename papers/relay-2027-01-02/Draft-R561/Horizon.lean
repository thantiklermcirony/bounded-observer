import Mathlib.Tactic.Linarith

/-!
The finite stopping argument only. A is the type of operator spaces,
F is the one-step domain recursion, r counts diagonal blocks along a
successful prefix. The identification of these spaces is a written proof.
-/
namespace Horizon
variable {A : Type*} {F : A → A} {L : ℕ → A}

theorem stationary (step : ∀ n, L (n+1) = F (L n))
    {n : ℕ} (eq : L n = L (n+1)) (k : ℕ) : L (n+k) = L n := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [← Nat.add_assoc, step, ih, ← step n, ← eq]

theorem hit {q : ℕ} (r : ℕ → ℕ) (first : r 0 = 1) (last : r q ≤ q)
    (strict : ∀ n < q, L n ≠ L (n+1) → r n < r (n+1)) :
    ∃ n < q, L n = L (n+1) := by
  by_contra bad
  have grow : ∀ n ≤ q, n+1 ≤ r n := by
    intro n
    induction n with
    | zero => intro _; rw [first]
    | succ n ih =>
      intro bound
      have lt : n < q := bound
      have inc := strict n lt (fun e => bad ⟨n, lt, e⟩)
      have prev := ih (Nat.le_of_lt lt)
      omega
  have endBound := grow q le_rfl
  omega

theorem cutoff (step : ∀ n, L (n+1) = F (L n))
    {q : ℕ} (r : ℕ → ℕ) (first : r 0 = 1) (last : r q ≤ q)
    (strict : ∀ n < q, L n ≠ L (n+1) → r n < r (n+1)) (k : ℕ) :
    L (q+k) = L q := by
  obtain ⟨n, hn, eq⟩ := hit r first last strict
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt hn)
  rw [Nat.add_assoc, stationary step eq (m+k), stationary step eq m]

end Horizon
#print axioms Horizon.stationary
#print axioms Horizon.hit
#print axioms Horizon.cutoff
