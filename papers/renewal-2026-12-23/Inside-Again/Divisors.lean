import Mathlib
import Packing
namespace Divisors
open Packing
open scoped Classical

variable (n : ℕ) [NeZero n]
noncomputable def weight (a : ZMod n → ℤ) (p : ZMod n × ZMod n) : ℕ :=
    ∑ t ∈ Finset.range n,
      if Good a (AddSubgroup.zmultiples (t : ZMod n)) p.1 p.2 then 1 else 0

def total := ∑ t ∈ Finset.range n, Nat.gcd n t

theorem order (t : ℕ) : Fintype.card (AddSubgroup.zmultiples (t : ZMod n)) * Nat.gcd n t = n := by
  rw [Fintype.card_zmultiples, ZMod.addOrderOf_coe t (NeZero.ne n)]
  exact Nat.div_mul_cancel (Nat.gcd_dvd_left n t)

theorem oneShift (a : ZMod n → ℤ) (inj : Function.Injective a) (t : ℕ) :
    (choices a (AddSubgroup.zmultiples (t : ZMod n))).card ≤ n * Nat.gcd n t := by
  have q := pack a inj (AddSubgroup.zmultiples (t : ZMod n))
  rw [ZMod.card] at q
  apply le_of_mul_le_mul_left _ (Fintype.card_pos (α := ↥(AddSubgroup.zmultiples (t : ZMod n))))
  rw [mul_comm, mul_left_comm,order]
  simpa [sq] using q

theorem exchange (a : ZMod n → ℤ) :
    (∑ p, weight n a p) =
    ∑ t ∈ Finset.range n, (choices a (AddSubgroup.zmultiples (t : ZMod n))).card := by
  unfold weight
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro t _
  rw [Finset.sum_boole]
  simp [choices]

theorem ceiling (a : ZMod n → ℤ) (inj : Function.Injective a) :
    ∑ p, weight n a p ≤ n * total n := by
  rw [exchange, total, Finset.mul_sum]
  exact Finset.sum_le_sum (fun t _ => oneShift n a inj t)

theorem bound (a : ZMod n → ℤ) (inj : Function.Injective a) (p : ℝ)
    (operational : p*(n:ℝ)^3 ≤ ((∑ x, weight n a x : ℕ) : ℝ)) :
    p ≤ (total n:ℝ)/(n:ℝ)^2 := by
  have h : ((∑ x, weight n a x : ℕ) : ℝ) ≤ n*(total n:ℝ) := by
    exact_mod_cast ceiling n a inj
  have hn : 0 < n := Nat.pos_of_ne_zero (NeZero.ne n)
  rw [le_div_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ)<n)
  linarith

theorem eight : (total 8:ℝ)/(8:ℝ)^2 = 5/16 := by
  rw [show total 8 = 20 by decide +kernel]
  norm_num

end Divisors

#print axioms Divisors.order
#print axioms Divisors.oneShift
#print axioms Divisors.exchange
#print axioms Divisors.ceiling
#print axioms Divisors.bound
#print axioms Divisors.eight
