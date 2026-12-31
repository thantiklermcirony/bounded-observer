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

namespace Inside522.Poles

section Orders

variable (p q r N : ℕ) (low : 2 ≤ p) (pq : p ≤ q) (qr : q ≤ r)
    (size : 0 < N)
    (count : 2*p*q*r + N*p*q*r = N*(p*q+p*r+q*r))

include low pq qr count

/-- In the (2,2,r) case all poles with an order-three rotation in their
stabilizer must lie in the last orbit. Eight such poles would need 8r ≤ N. -/
theorem nonDihedral (poles : p = 2 → q = 2 → 8*r ≤ N) :
    ¬ (p = 2 ∧ q = 2) := by
  rintro ⟨hp, hq⟩
  have h := poles hp hq
  subst p q
  have order : N = 2*r := by linarith only [count]
  omega

include size

/-- The reciprocal sum exceeds one. -/
theorem strict : p*q*r < p*q+p*r+q*r := by
  have positive : 0 < 2*p*q*r := by
    have hp : 0 < p := by omega
    have hq : 0 < q := by omega
    have hr : 0 < r := by omega
    positivity
  apply lt_of_mul_lt_mul_left _ size.le
  linarith only [count, positive]

/-- The three non-dihedral signatures and their group orders, from
the pole equation alone after excluding the first two orders both two. -/
theorem classify (nd : ¬ (p = 2 ∧ q = 2)) :
    p = 2 ∧ q = 3 ∧ ((r = 3 ∧ N = 12) ∨ (r = 4 ∧ N = 24) ∨ (r = 5 ∧ N = 60)) := by
  have gap := strict p q r N low pq qr size count
  have hp : p = 2 := by
    by_contra ne
    have a := Nat.mul_le_mul_right (q*r) (show 3 ≤ p by omega)
    have b := Nat.mul_le_mul_right (p*r) (show 3 ≤ q by omega)
    have c := Nat.mul_le_mul_right (p*q) (show 3 ≤ r by omega)
    linarith only [gap, a, b, c]
  subst p
  have hq : q = 3 := by
    by_contra ne
    have a := Nat.mul_le_mul_right r (show 4 ≤ q by omega)
    have b := Nat.mul_le_mul_right q (show 4 ≤ r by omega)
    linarith only [gap, a, b]
  subst q
  refine ⟨rfl, rfl, ?_⟩
  have hr : r = 3 ∨ r = 4 ∨ r = 5 := by omega
  rcases hr with h | h | h
  · exact Or.inl ⟨h, by rw [h] at count; linarith only [count]⟩
  · exact Or.inr (Or.inl ⟨h, by rw [h] at count; linarith only [count]⟩)
  · exact Or.inr (Or.inr ⟨h, by rw [h] at count; linarith only [count]⟩)

theorem sizeBound (poles : p = 2 → q = 2 → 8*r ≤ N) : N ≤ 60 := by
  have h := classify p q r N low pq qr size count
    (nonDihedral p q r N low pq qr count poles)
  omega

end Orders

/-- The trace of an involution with m negative eigenvalues in dimension
seven is 7-2m. Its squared contribution is at least one. -/
theorem oddSquare (m : ℕ) : 1 ≤ (7 - 2*(m : ℝ))^2 := by
  rcases le_or_gt m 3 with small | large
  · have h : (m : ℝ) ≤ 3 := by exact_mod_cast small
    have a : 1 ≤ 7 - 2*(m : ℝ) := by linarith
    simpa using pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1) a 2
  · have h : (4 : ℝ) ≤ m := by exact_mod_cast (show 4 ≤ m by omega)
    have a : 1 ≤ -(7 - 2*(m : ℝ)) := by linarith
    simpa only [one_pow, neg_sq] using pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1) a 2

/-- An order-two pole orbit supplies N/2 directed poles. Allowing two
poles per involution gives N ≤ 4c, enough even for the largest case. -/
theorem excess (N c : ℕ) (cap : N ≤ 60) (poles : N ≤ 4*c) : N < 49+c := by
  omega

variable {G : Type*} [Group G] [Fintype G] [DecidableEq G] (χ : G → ℝ)
    (identity : χ 1 = 7)
    (trace : ∀ g : G, g ≠ 1 → g^2 = 1 → ∃ m : ℕ, χ g = 7 - 2*(m : ℝ))

include identity trace

/-- The identity and involutions alone force this lower bound on the
sum of squares of a real-valued character. -/
theorem character :
    49 + ((Finset.univ.filter (fun g : G => g ≠ 1 ∧ g^2 = 1)).card : ℝ) ≤
      ∑ g, (χ g)^2 := by
  let S := Finset.univ.filter (fun g : G => g ≠ 1 ∧ g^2 = 1)
  have absent : (1 : G) ∉ S := by simp [S]
  have terms : (∑ _g ∈ S, (1 : ℝ)) ≤ ∑ g ∈ S, (χ g)^2 := by
    apply Finset.sum_le_sum
    intro g hg
    obtain ⟨ne, order⟩ := (Finset.mem_filter.mp hg).2
    obtain ⟨m, hm⟩ := trace g ne order
    rw [hm]
    exact oddSquare m
  have lower : (∑ g ∈ insert 1 S, (χ g)^2) ≤ ∑ g, (χ g)^2 :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun _ _ _ => sq_nonneg _)
  apply le_trans _ lower
  rw [Finset.sum_insert absent, identity]
  rw [Finset.sum_const, nsmul_eq_mul, mul_one] at terms
  change 49 + (S.card : ℝ) ≤ _
  linarith only [terms]

/-- The arithmetic obstruction to the normalized square sum being one.
The pole budget and involution trace formula remain explicit inputs. -/
theorem exclusion (cap : Fintype.card G ≤ 60)
    (poles : Fintype.card G ≤ 4*(Finset.univ.filter (fun g : G => g ≠ 1 ∧ g^2 = 1)).card) :
    (Fintype.card G : ℝ) < ∑ g, (χ g)^2 := by
  apply lt_of_lt_of_le _ (character χ identity trace)
  exact_mod_cast excess _ _ cap poles

end Inside522.Poles

#print axioms Inside522.Poles.nonDihedral
#print axioms Inside522.Poles.strict
#print axioms Inside522.Poles.classify
#print axioms Inside522.Poles.sizeBound
#print axioms Inside522.Poles.oddSquare
#print axioms Inside522.Poles.excess
#print axioms Inside522.Poles.character
#print axioms Inside522.Poles.exclusion
