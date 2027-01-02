import Mathlib

/- A finite test for whether a linear orbit stays in a fixed subspace. -/
namespace PortOrbit
open Module
variable {F V : Type*} [Field F] [AddCommGroup V] [Module F V]
variable (T : V →ₗ[F] V) (L : Submodule F V)

def safe : ℕ → Submodule F V
  | 0 => L
  | n+1 => L ⊓ (safe n).comap T

theorem decreasing (n : ℕ) : safe T L (n+1) ≤ safe T L n := by
  induction n with
  | zero => exact inf_le_left
  | succ n ih =>
    exact inf_le_inf_left _ (Submodule.comap_mono ih)

theorem member (v : V) (n : ℕ) :
    v ∈ safe T L n ↔ ∀ j ≤ n, T^[j] v ∈ L := by
  induction n generalizing v with
  | zero => simp [safe]
  | succ n ih =>
    change (v ∈ L ∧ T v ∈ safe T L n) ↔ _
    rw [ih]
    constructor
    · rintro ⟨h,k⟩ j hj
      cases j with
      | zero => exact h
      | succ j =>
        rw [Function.iterate_succ_apply]
        exact k j (by omega)
    · intro h
      refine ⟨h 0 (by omega), ?_⟩
      intro j hj
      rw [← Function.iterate_succ_apply]
      exact h (j+1) (by omega)

variable [FiniteDimensional F V]

theorem stable (n : ℕ) (size : finrank F L ≤ n) :
    safe T L (n+1) = safe T L n := by
  suffices h : safe T L (n+1) = safe T L n ∨
      finrank F (safe T L n) + n < finrank F L + 1 by
    rcases h with h|h
    · exact h
    · by_contra neq
      have ht := Submodule.finrank_lt_finrank_of_lt
        (lt_of_le_of_ne (decreasing T L n) neq)
      omega
  clear size
  induction n with
  | zero => right; simp [safe]; exact le_rfl
  | succ n ih =>
    rcases ih with eq | small
    · left
      change L ⊓ (safe T L (n+1)).comap T = L ⊓ (safe T L n).comap T
      rw [eq]
    · by_cases eq : safe T L (n+1) = safe T L n
      · left
        change L ⊓ (safe T L (n+1)).comap T = L ⊓ (safe T L n).comap T
        rw [eq]
      · right
        have h := Submodule.finrank_lt_finrank_of_lt
          (lt_of_le_of_ne (decreasing T L n) eq)
        omega

theorem forever (v : V) (n : ℕ) (size : finrank F L ≤ n)
    (test : ∀ j ≤ n, T^[j] v ∈ L) : ∀ j : ℕ, T^[j] v ∈ L := by
  have m : v ∈ safe T L n := (member T L v n).mpr test
  have preserved : ∀ x ∈ safe T L n, T x ∈ safe T L n := by
    intro x hx
    rw [← stable T L n size] at hx
    exact hx.2
  intro j
  have good : T^[j] v ∈ safe T L n := by
    induction j with
    | zero => exact m
    | succ j ih =>
      rw [Function.iterate_succ_apply']
      exact preserved _ ih
  exact (member T L _ n).mp good 0 (Nat.zero_le _)

end PortOrbit
#print axioms PortOrbit.decreasing
#print axioms PortOrbit.member
#print axioms PortOrbit.stable
#print axioms PortOrbit.forever
