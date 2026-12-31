import Mathlib.FieldTheory.KummerExtension
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Push

namespace Inside523.Sparse

open Polynomial

variable {K : Type*} [Field K]

theorem units (q : ℕ) (P : K[X]) (h : IsUnit P) :
    ∃ f : K[X], expand K q f = P := by
  obtain ⟨a, _, e⟩ := Polynomial.isUnit_iff.mp h
  exact ⟨C a, by rw [expand_C, e]⟩

theorem product (q : ℕ) (A B : K[X])
    (left : ∀ P : K[X], P ∣ A → ∃ f, expand K q f = P)
    (right : ∀ P : K[X], P ∣ B → ∃ f, expand K q f = P) :
    ∀ P : K[X], P ∣ A * B → ∃ f, expand K q f = P := by
  intro P h
  obtain ⟨a,b,ha,hb,rfl⟩ := exists_dvd_and_dvd_of_dvd_mul h
  obtain ⟨x,hx⟩ := left a ha
  obtain ⟨y,hy⟩ := right b hb
  exact ⟨x*y, by rw [map_mul,hx,hy]⟩

theorem power (q : ℕ) (A : K[X])
    (base : ∀ P : K[X], P ∣ A → ∃ f, expand K q f = P) (k : ℕ) :
    ∀ P : K[X], P ∣ A^k → ∃ f, expand K q f = P := by
  induction k with
  | zero =>
    simp only [pow_zero]
    exact fun P h => units q P (isUnit_of_dvd_one h)
  | succ k ih =>
    rw [pow_succ]
    exact product _ _ _ ih base

theorem indivisible (t s : ℕ) (a : K) (h : ∀ b : K, b^3 ≠ a) :
    ∀ P : K[X], P ∣ X^(3^t * 3^s) - C a → ∃ f, expand K (3^t) f = P := by
  have hi : Irreducible (X^(3^t * 3^s) - C a) := by
    rw [← pow_add]
    exact irreducible_X_pow_sub_C_of_prime_pow_of_ne_two (by decide) (by decide) _ h
  intro P hp
  rcases hi.dvd_iff.mp hp with unit | ⟨u,hu⟩
  · exact units _ P unit
  obtain ⟨b,_,hb⟩ := Polynomial.isUnit_iff.mp u.isUnit
  refine ⟨(X^(3^s) - C a)*C b, ?_⟩
  rw [map_mul,map_sub,map_pow,expand_X,expand_C,expand_C,hb,← pow_mul,hu]

theorem split (x z w : K[X]) (rel : w^2 + w + 1 = 0) (cube : w^3 = 1) :
    x^3 - z^3 = (x-z) * (x-w*z) * (x-w^2*z) := by
  linear_combination (x^2*z - x*z^2) * rel + (z^3-x*z^2) * cube

/-- A missing scalar root forces all divisor exponents to be multiples of 3^t. -/
theorem factors (t : ℕ) (w : K) (rel : w^2 + w + 1 = 0) (cube : w^3 = 1)
    (s : ℕ) (a : K) (bad : ∀ b : K, b^(3^(s+1)) ≠ a) :
    ∀ P : K[X], P ∣ X^(3^t * 3^s) - C a → ∃ f, expand K (3^t) f = P := by
  induction s generalizing a with
  | zero => exact indivisible _ _ _ (by simpa using bad)
  | succ s ih =>
    by_cases h : ∀ b : K, b^3 ≠ a
    · exact indivisible _ _ _ h
    push Not at h
    obtain ⟨z,hz⟩ := h
    have small (u : K) (hu : u^3 = a) : ∀ b : K, b^(3^(s+1)) ≠ u := by
      intro b hb
      apply bad b
      rw [pow_succ (3:ℕ) (s+1),pow_mul,hb,hu]
    have hw : (w*z)^3 = a := by rw [mul_pow,cube,one_mul,hz]
    have hv : (w^2*z)^3 = a := by rw [mul_pow, ← pow_mul, Nat.mul_comm, pow_mul,cube,one_pow,one_mul,hz]
    have rel' : (C w)^2 + C w + 1 = 0 := by simpa using congrArg C rel
    have cube' : (C w)^3 = 1 := by simpa using congrArg C cube
    rw [pow_succ (3:ℕ) s,← Nat.mul_assoc, pow_mul, ← hz, map_pow, split _ _ _ rel' cube',
      ← map_pow, ← map_mul, ← map_mul]
    exact product _ _ _ (product _ _ _ (ih z (small z hz)) (ih _ (small _ hw))) (ih _ (small _ hv))

end Inside523.Sparse

#print axioms Inside523.Sparse.units
#print axioms Inside523.Sparse.product
#print axioms Inside523.Sparse.power
#print axioms Inside523.Sparse.indivisible
#print axioms Inside523.Sparse.split
#print axioms Inside523.Sparse.factors
