import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Degree496

theorem transfer {ι : Type} [Fintype ι] (r : ι → ℕ) (k : ℕ)
    (cap : ∀ i, r i ≤ k) (mass : ∑ i, r i = 2*k) :
    ∑ i, (r i)^2 ≤ 2*k^2 := by
  calc
    _ ≤ ∑ i, r i*k := Finset.sum_le_sum (fun i _ => by
      rw [pow_two]
      exact Nat.mul_le_mul_left _ (cap i))
    _ = _ := by rw [← Finset.sum_mul, mass]; ring

theorem count (d m n : ℕ) (block : n ≤ 2*((d*m)*m)^2) :
    (d*m)^2+n ≤ (d*m)^2*(1+2*m^2) := by
  calc
    _ ≤ (d*m)^2+2*((d*m)*m)^2 := Nat.add_le_add_left block _
    _ = _ := by ring

theorem reduce (a b k t j B : ℕ) (term : b+4*j ≤ 7)
    (budget : a+9+2*k+4*t ≤ B) :
    a+b+2*(k+1)+4*(t+j) ≤ B := by omega

theorem telescope {ι : Type} [Fintype ι] (σ : Equiv.Perm ι)
    (w u v y : ι → ℕ)
    (bound : ∀ i, 2*u i+4*v i+8*y i+w (σ i) ≤ 8+w i) :
    2*(∑ i, u i)+4*(∑ i, v i)+8*(∑ i, y i) ≤ 8*Fintype.card ι := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => bound i)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_add_distrib,
    Equiv.sum_comp σ w, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul, Nat.cast_id, mul_comm (Fintype.card ι)] at h
  exact Nat.le_of_add_le_add_right h

theorem degrees (u v y n : ℕ)
    (budget : 2*u+4*v+8*y ≤ 8*n) : u ≤ 4*n ∧ v ≤ 2*n := by omega

end Degree496

#print axioms Degree496.transfer
#print axioms Degree496.count
#print axioms Degree496.reduce
#print axioms Degree496.telescope
#print axioms Degree496.degrees
