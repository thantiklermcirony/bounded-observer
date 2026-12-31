import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Ring

namespace Moment490

theorem shift {R I : Type} [CommRing R] (s : Finset I) (z E : I → R)
    (k : ℕ) (zero : ∀ j < k, (∑ i ∈ s, z i * E i ^ j) = 0) (x : R) :
    (∑ i ∈ s, z i * (E i + x)^k) = ∑ i ∈ s, z i * E i ^ k := by
  simp_rw [add_pow, Finset.mul_sum]
  rw [Finset.sum_comm, Finset.sum_range_succ]
  have h : (∑ j ∈ Finset.range k, ∑ i ∈ s,
      z i * (E i ^ j * x ^ (k-j) * (k.choose j : R))) = 0 := by
    apply Finset.sum_eq_zero
    intro j hj
    calc
      _ = (∑ i ∈ s, z i * E i ^ j) * (x ^ (k-j) * (k.choose j : R)) := by
        rw [Finset.sum_mul]
        apply Finset.sum_congr rfl
        intro i _
        ring
      _ = 0 := by rw [zero j (Finset.mem_range.mp hj), zero_mul]
  simp [h]

theorem convolution {R I J : Type} [CommRing R] (s : Finset I) (t : Finset J)
    (z E : I → R) (b G : J → R) (k : ℕ)
    (zero : ∀ j < k, (∑ i ∈ s, z i * E i ^ j) = 0)
    (unit : (∑ j ∈ t, b j) = 1) :
    (∑ j ∈ t, b j * (∑ i ∈ s, z i * (E i + G j)^k)) =
       ∑ i ∈ s, z i * E i ^ k := by
  simp_rw [shift s z E k zero]
  rw [← Finset.sum_mul, unit, one_mul]

theorem first {R : Type} [CommRing R] (a b c d : R) :
    (a + b + c + d)^3 - (a+b+c)^3 - (a+b+d)^3 - (a+c+d)^3
      + (a+b)^3 + (a+c)^3 + (a+d)^3 - a^3 = 6*b*c*d := by
  ring

end Moment490

#print axioms Moment490.shift
#print axioms Moment490.convolution
#print axioms Moment490.first
