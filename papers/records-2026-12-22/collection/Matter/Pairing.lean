import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Nat.Choose.Sum

/-!
The physical reduction to adjacent pairing is a hypothesis. On the interior
degrees it gives an alternating integer excess, a parity restriction and an
exact dimension count. The two endpoints are deliberately left unconstrained.
-/

namespace Pairing
open Finset

def Paired (L : ℕ) (z : ℕ → ℤ) : Prop :=
  ∀ i, 1 ≤ i → i ≤ L-2 → z i + z (i+1) = 0

def Mirror (L : ℕ) (z : ℕ → ℤ) : Prop :=
  ∀ i, 1 ≤ i → i < L → z (L-i) = -z i

def excess (L : ℕ) (m : ℕ → ℕ) (i : ℕ) : ℤ :=
  (m i : ℤ) - (m (L-i) : ℤ)

variable {L : ℕ} {z : ℕ → ℤ} {m : ℕ → ℕ} {g : ℕ}

/-- Pairing is equivalent to a single alternating sequence on 1,…,L−1. -/
theorem alternating_iff : Paired L z ↔
    ∀ i, 1 ≤ i → i < L → z i = (-1:ℤ)^(i-1) * z 1 := by
  constructor
  · intro h i hi
    induction i, hi using Nat.le_induction with
    | base => intro _; simp
    | succ i hi ih =>
      intro hL
      have step := h i hi (by omega)
      have prev := ih (by omega)
      rw [show i+1-1 = i-1+1 by omega, pow_succ]
      linarith only [step, prev]
  · intro h i hi he
    rw [h i hi (by omega), h (i+1) (by omega) (by omega),
      show i+1-1 = i-1+1 by omega, pow_succ]
    ring

/-- An even length would force the first and last excess to be equal and opposite. -/
theorem odd_of_nonzero (hL : 4 ≤ L) (hr : Mirror L z) (hp : Paired L z)
    (hne : z 1 ≠ 0) : Odd L := by
  rcases Nat.even_or_odd L with h|h
  · have he : Even (L-1-1) := by
      rw [Nat.even_iff] at h ⊢
      omega
    have last := alternating_iff.mp hp (L-1) (by omega) (by omega)
    rw [he.neg_one_pow, one_mul, hr 1 le_rfl (by omega)] at last
    omega
  · exact h

theorem excess_mirror (L : ℕ) (m : ℕ → ℕ) : Mirror L (excess L m) := by
  intro i _ hi
  unfold excess
  rw [Nat.sub_sub_self hi.le]
  ring

/-- The second excess sets the sign on all even degrees. -/
theorem from_second (hL : 4 ≤ L) (hp : Paired L z)
    (i : ℕ) (hi : 1 ≤ i) (hiL : i < L) :
    z i = (-1:ℤ)^i * z 2 := by
  have e := hp 1 le_rfl (by omega)
  have e' : z 2 = -z 1 := by norm_num at e; omega
  rw [alternating_iff.mp hp i hi hiL, e']
  conv_rhs => rw [show i = i-1+1 by omega, pow_succ]
  ring

/-- A nonzero number of excess copies at degree two forces odd L. -/
theorem odd_of_excess (hL : 4 ≤ L) (hp : Paired L (excess L m))
    (hg : 0 < g) (h₂ : excess L m 2 = (g : ℤ)) : Odd L := by
  apply odd_of_nonzero hL (excess_mirror L m) hp
  have e := hp 1 le_rfl (by omega)
  norm_num at e
  omega

/-- Every mandatory even-degree copy is in addition to its reflected partner. -/
theorem even_copies (hL : 4 ≤ L) (hp : Paired L (excess L m))
    (h₂ : excess L m 2 = (g : ℤ))
    {i : ℕ} (hi : 2 ≤ i) (hiL : i ≤ L-1) (he : Even i) :
    m i = m (L-i) + g ∧ g ≤ m i := by
  have h := from_second hL hp i (by omega) (by omega)
  rw [h₂, he.neg_one_pow, one_mul, excess] at h
  omega

/-- All remaining copies can be grouped in reflected pairs. -/
theorem decompose (hL : 4 ≤ L) (hp : Paired L (excess L m))
    (h₂ : excess L m 2 = (g : ℤ))
    {i : ℕ} (hi : 1 ≤ i) (hiL : i < L) :
    m i + m (L-i) = g + 2 * min (m i) (m (L-i)) := by
  have h := from_second hL hp i hi hiL
  rw [h₂, excess] at h
  rcases Nat.even_or_odd i with e|e
  · rw [e.neg_one_pow, one_mul] at h
    omega
  · rw [e.neg_one_pow, neg_one_mul] at h
    omega

/-- Interior dimension with the exterior-power weights. -/
def count (L : ℕ) (m : ℕ → ℕ) : ℕ :=
  ∑ i ∈ Ico 1 L, L.choose i * m i

/-- The minimum interior dimension and the exact cost of additional pairs. -/
theorem dimension (hL : 4 ≤ L) (hp : Paired L (excess L m))
    (h₂ : excess L m 2 = (g : ℤ)) :
    count L m = (2^(L-1)-1)*g + count L (fun i => min (m i) (m (L-i))) := by
  have symm : (∑ i ∈ Ico 1 L, L.choose i * m (L-i)) = count L m := by
    calc
      _ = ∑ i ∈ Ico 1 L, L.choose (L-i) * m (L-i) := by
        apply sum_congr rfl
        intro i hi
        rw [Nat.choose_symm (mem_Ico.mp hi).2.le]
      _ = count L m := by
        simpa [count] using sum_Ico_reflect (fun i => L.choose i * m i) 1
          (show L ≤ L+1 by omega)
  have total : (∑ i ∈ Ico 1 L, L.choose i) = 2*(2^(L-1)-1) := by
    have t := Nat.sum_range_choose L
    rw [sum_range_succ, ← sum_range_add_sum_Ico (Nat.choose L) (show 1 ≤ L by omega),
      sum_range_one, Nat.choose_zero_right, Nat.choose_self] at t
    have p : (2:ℕ)^L = 2^(L-1)*2 := by rw [← pow_succ, Nat.sub_add_cancel (by omega)]
    omega
  have dbl : count L m + count L m =
      (2*(2^(L-1)-1))*g + 2 * count L (fun i => min (m i) (m (L-i))) := by
    conv_lhs => rhs; rw [← symm]
    rw [← total]
    unfold count
    rw [← sum_add_distrib, sum_mul, mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro i hi
    rw [← Nat.mul_add, decompose hL hp h₂ (mem_Ico.mp hi).1 (mem_Ico.mp hi).2]
    ring
  rw [mul_assoc] at dbl
  omega

/-- A witness with the mandatory even degrees and no extra pairs. -/
def family (g i : ℕ) : ℕ := if Even i then g else 0

theorem sharp (hL : 4 ≤ L) (ho : Odd L) (g : ℕ) :
    Paired L (excess L (family g)) ∧ excess L (family g) 2 = (g : ℤ) ∧
      count L (family g) = (2^(L-1)-1)*g := by
  rw [Nat.odd_iff] at ho
  have hp : Paired L (excess L (family g)) := by
    intro i hi hiL
    simp only [excess, family, Nat.even_iff]
    split_ifs <;> omega
  have h₂ : excess L (family g) 2 = (g : ℤ) := by
    simp only [excess, family, Nat.even_iff]
    split_ifs <;> omega
  refine ⟨hp, h₂, ?_⟩
  rw [dimension hL hp h₂]
  have zero : count L (fun i => min (family g i) (family g (L-i))) = 0 := by
    apply sum_eq_zero
    intro i hi
    have h := mem_Ico.mp hi
    have hz : min (family g i) (family g (L-i)) = 0 := by
      simp only [family, Nat.even_iff]
      split_ifs <;> omega
    simp only [hz, mul_zero]
  rw [zero, add_zero]

end Pairing

#print axioms Pairing.alternating_iff
#print axioms Pairing.odd_of_nonzero
#print axioms Pairing.excess_mirror
#print axioms Pairing.from_second
#print axioms Pairing.odd_of_excess
#print axioms Pairing.even_copies
#print axioms Pairing.decompose
#print axioms Pairing.dimension
#print axioms Pairing.sharp

