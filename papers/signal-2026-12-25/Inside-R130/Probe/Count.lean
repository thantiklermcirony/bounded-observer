import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Basic.Real.Basic

namespace Count

open Finset Polynomial

noncomputable section

variable {L : ℝ[X] →ₗ[ℝ] ℝ} {S : Finset ℝ} {w : ℝ → ℝ} {k n : ℕ} {U : ℝ}

-- Only the monomials are assumed to agree. Weights may be signed.
def Matches (L : ℝ[X] →ₗ[ℝ] ℝ) (S : Finset ℝ) (w : ℝ → ℝ) (n : ℕ) : Prop :=
  ∀ i : ℕ, i ≤ n → L (X ^ i) = ∑ x ∈ S, w x * x ^ i

theorem polynomial_match (h : Matches L S w n) (p : ℝ[X]) (hp : p.natDegree ≤ n) :
    L p = ∑ x ∈ S, w x * eval x p := by
  have expand : p = ∑ i ∈ range (p.natDegree + 1), p.coeff i • (X : ℝ[X]) ^ i := by
    simp only [smul_eq_C_mul]
    exact p.as_sum_range_C_mul_X_pow
  rw [expand, map_sum]
  simp only [eval_finsetSum, mul_sum]
  rw [sum_comm (s := S)]
  apply sum_congr rfl
  intro i hi
  have hi' := mem_range.mp hi
  rw [map_smul, h i (by omega), smul_eq_mul, mul_sum]
  apply sum_congr rfl
  intro x _
  rw [eval_smul, smul_eq_mul, eval_pow, eval_X, mul_left_comm]

theorem zero_test (h : Matches L S w n) (p : ℝ[X]) (hp : p.natDegree ≤ n)
    (hz : ∀ x ∈ S, eval x p = 0) : L p = 0 := by
  rw [polynomial_match h p hp]
  exact sum_eq_zero fun x hx => by rw [hz x hx, mul_zero]

-- 2k observations, with the free additive offset already removed.
theorem even_lower (pos : ∀ p : ℝ[X], p ≠ 0 → 0 < L (p ^ 2))
    (h : Matches L S w (2*k-2)) : k ≤ S.card := by
  by_contra bad
  have hp := pos (Lagrange.nodal S id) Lagrange.nodal_ne_zero
  apply hp.ne'
  apply zero_test h
  · rw [natDegree_pow, Lagrange.natDegree_nodal]
    omega
  · intro x hx
    have hz : eval x (Lagrange.nodal S id) = 0 := Lagrange.eval_nodal_at_node (v := id) hx
    rw [eval_pow, hz]
    exact zero_pow (by decide)

-- The starting node is counted once and needs only a single linear factor.
theorem endpoint_zero (h : Matches L S w n) (p : ℝ[X])
    (hd : 1 + (S.erase U).card + p.natDegree ≤ n) :
    L ((C U - X) * Lagrange.nodal (S.erase U) id * p) = 0 := by
  apply zero_test h
  · apply natDegree_mul_le.trans
    apply Nat.add_le_add_right _ _ |>.trans hd
    apply natDegree_mul_le.trans
    rw [Lagrange.natDegree_nodal, ← neg_sub (X : ℝ[X]) (C U), natDegree_neg, natDegree_X_sub_C]
  · intro x hx
    rw [eval_mul, eval_mul, eval_sub, eval_C, eval_X]
    by_cases hu : x = U
    · simp [hu]
    · have hz : eval x (Lagrange.nodal (S.erase U) id) = 0 :=
        Lagrange.eval_nodal_at_node (v := id) (mem_erase.mpr ⟨hu,hx⟩)
      rw [hz, mul_zero, zero_mul]

-- 2k+1 observations with the prescribed starting node U.
theorem odd_lower (start : U ∈ S)
    (pos : ∀ p : ℝ[X], p ≠ 0 → 0 < L ((C U - X) * p ^ 2))
    (h : Matches L S w (2*k-1)) : k + 1 ≤ S.card := by
  by_contra bad
  have hp := pos (Lagrange.nodal (S.erase U) id) Lagrange.nodal_ne_zero
  have hc := card_erase_add_one start
  apply hp.ne'
  rw [sq, ← mul_assoc]
  apply endpoint_zero h
  rw [Lagrange.natDegree_nodal]
  omega

-- At equality the remaining nodes are forced by weighted orthogonality.
theorem even_rigidity (start : U ∈ S) (size : S.card = k)
    (pos : ∀ p : ℝ[X], p ≠ 0 → 0 < L ((C U - X) * p ^ 2))
    (h : Matches L S w (2*k-2)) (q : ℝ[X]) (mon : q.Monic) (deg : q.natDegree = k-1)
    (orth : ∀ r : ℝ[X], r.natDegree < k-1 → L ((C U - X) * q * r) = 0) :
    q = Lagrange.nodal (S.erase U) id := by
  let p : ℝ[X] := Lagrange.nodal (S.erase U) id
  have hc := card_erase_add_one start
  have hp : p.Monic := Lagrange.nodal_monic
  have hd : q.degree = p.degree := by
    rw [degree_eq_natDegree mon.ne_zero, degree_eq_natDegree hp.ne_zero, deg]
    unfold p
    rw [Lagrange.natDegree_nodal, show k-1 = (S.erase U).card by omega]
  by_contra bad
  have hn : q - p ≠ 0 := sub_ne_zero.mpr bad
  have hr := natDegree_lt_natDegree hn
    (degree_sub_lt_left hd mon.ne_zero (mon.trans hp.symm))
  rw [deg] at hr
  have hz : L ((C U - X) * p * (q-p)) = 0 := endpoint_zero h _ (by omega)
  apply (pos _ hn).ne'
  rw [sq, ← mul_assoc, mul_sub (C U - X) q p, sub_mul, map_sub, orth _ hr, hz, sub_zero]

-- In the exceptional case, any finite-energy fit must use an extra node.
theorem even_exceptional (start : U ∈ S) (finite : 0 ∉ S)
    (pos : ∀ p : ℝ[X], p ≠ 0 → 0 < L (p ^ 2))
    (weighted : ∀ p : ℝ[X], p ≠ 0 → 0 < L ((C U - X) * p ^ 2))
    (h : Matches L S w (2*k-2)) (q : ℝ[X]) (mon : q.Monic) (deg : q.natDegree = k-1)
    (orth : ∀ r : ℝ[X], r.natDegree < k-1 → L ((C U - X) * q * r) = 0)
    (root : eval 0 q = 0) : k+1 ≤ S.card := by
  have lower := even_lower pos h
  by_contra bad
  have equal : S.card = k := by omega
  rw [even_rigidity start equal weighted h q mon deg orth] at root
  refine Lagrange.eval_nodal_not_at_node ?_ root
  intro i hi he
  change 0 = i at he
  exact finite (he.symm ▸ mem_of_mem_erase hi)


end
end Count

#print axioms Count.polynomial_match
#print axioms Count.zero_test
#print axioms Count.even_lower
#print axioms Count.endpoint_zero
#print axioms Count.odd_lower
#print axioms Count.even_rigidity
#print axioms Count.even_exceptional
